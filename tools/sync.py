#!/usr/bin/env python3
"""tokenmost 自动数据流水线 —— 零 token：纯规则抓取，无任何 LLM 参与。

用法：
    python3 tools/sync.py            # 实跑，直接更新数据文件
    python3 tools/sync.py --dry-run  # 只打印将要发生的变化，不写文件

流程：
  1. 按 tools/sources.json 逐源抓取（json API / watch 页面 / rss）
     - json  : 结构化 API → 按 action 更新模型目录 / 比价行，显式允许时才续核验戳（verify_by=auto）
     - watch : 官方页面哈希监控。页面变了不再直接降级——留痕后交给下面的每日核验按原文判定
     - rss   : linux.do 等社区源 → 关键词白/黑名单过滤 → 只生成 published:false 草稿
  2. 每日核验（一天一次，规则在 tools/verify_rules.py）：每条已核验的已发布记录拿官方页原文对证据——
     有 evidence 原文句的看句子还在不在；没有的退而用数字锚点。通过 → 当天续一次核验戳；
     不通过 → 连续两次（两天）才降级「待复核」；判不了（壳页 / 403 / 超时）→ 不动状态，进复核队列提醒人工复看。
     当天第二轮运行只补抓上一轮判不了的和没排上的，判出结果的不重复抓。
  3. 规则引擎：deadline 已过 → 自动标「已失效」；verified_at 超 stale_days 没被核验过 → 自动降级待复核
  4. 写回 deals.json / prices.json / .sync-state.json / review-queue.md
  5. 调 tools/check.py 校验并重生成 rss.xml（失败则以非零码退出，CI 不提交坏数据）

设计约束：GitHub Actions 公共仓免费额度内运行；对目标站点礼貌抓取（每日 2 次、单线程、带 UA）。
机器只维持「已核验」，不把「待复核」恢复成「已核验」——恢复必须人工核实并留下 evidence 原文句。
"""
import json
import sys
import re
import time
import hashlib
import html as htmlmod
import datetime
import subprocess
import urllib.request
import urllib.error
from http.client import HTTPException
from urllib.parse import urljoin
from pathlib import Path
from source_audit import evidence_snapshot, lost_evidence, link_key
from verify_rules import check_deal, page_text

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (compatible; tokenmost-sync/1.0; +https://tokenmost.com)"}
NOW = datetime.datetime.now(datetime.timezone.utc)
NOW_ISO = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = NOW.date()
BJ = datetime.timezone(datetime.timedelta(hours=8))
TODAY_BJ = NOW.astimezone(BJ).date()
DRY = "--dry-run" in sys.argv


def open_url(url: str, timeout: int, ua=None):
    for _ in range(5):  # 手动跟随重定向（urllib 不处理 308）
        if not url.lower().startswith(("http://", "https://")):  # SSRF 加固：只放行网络 scheme（入口与每跳重定向都查）
            raise ValueError("非 http(s) 地址已拦截: %s" % str(url)[:80])
        req = urllib.request.Request(url, headers={"User-Agent": ua or UA["User-Agent"]})
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location") if e.headers else None
            if e.code in (301, 302, 303, 307, 308) and loc:
                url = urljoin(url, loc)
                e.close()
                if not link_key(url):
                    raise ValueError("无效的重定向目标")
                continue
            raise
    raise RuntimeError(f"重定向超过 5 跳: {url}")


def fetch(url: str, timeout: int = 25, ua=None) -> str:
    with open_url(url, timeout, ua) as response:
        return response.read().decode("utf-8", errors="replace")


def content_hash(text: str) -> str:
    """归一化后哈希：剥离 script/style/注释/nonce/CSRF/长随机串，只对可见内容变化敏感。
    （React 态、CSRF token、资源哈希等每次请求都不同，直接哈希原始 HTML 会永远误报「有变」。）"""
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", text)
    t = re.sub(r"(?s)<!--.*?-->", " ", t)
    t = re.sub(r'(?i)\s(?:nonce|csrf[\w-]*|integrity|data-[\w-]*hash)="[^"]*"', " ", t)
    t = re.sub(r"[A-Za-z0-9_\-/+=]{24,}", " ", t)  # 残留的长随机串/资产指纹/内联 token
    t = re.sub(r"\s+", " ", t)
    return hashlib.sha256(t.encode("utf-8", errors="replace")).hexdigest()[:16]


def dump_lines(path: Path, arr: list):
    """一行一条的 JSON 数组，git diff 友好。"""
    path.write_text("[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in arr) + "\n]\n", encoding="utf-8")


def deadline_passed(value, now):
    if not isinstance(value, str):
        return False
    china_time = datetime.timezone(datetime.timedelta(hours=8))
    try:
        if len(value) == 10:
            return datetime.date.fromisoformat(value) < now.astimezone(china_time).date()
        end = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
        if end.tzinfo is None:
            end = end.replace(tzinfo=china_time)
        return now >= end
    except ValueError:
        return False


def parse_stamp(value):
    """ISO 时间戳 → aware datetime；解析不了返回 None。"""
    try:
        return datetime.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def verified_on(deal, day, tz=BJ):
    """核验戳是否落在指定日期（默认北京时间）——「一天核验一次」靠它去重，同一天第二次运行不重复写。"""
    stamp = parse_stamp(deal.get("verified_at"))
    return bool(stamp) and stamp.astimezone(tz).date() == day


def check_basis(deal, evidence):
    """按原文和复核批次区分两次观测。自动刷新戳不改变证据，顺序也不影响。"""
    if evidence:
        terms = sorted({(e["url"], e["quote"].strip(), e.get("via") == "browser") for e in evidence})
    else:
        terms = [deal.get("url"), deal.get("value"), deal.get("token_quota")]
    manual = deal.get("verified_at") if deal.get("verify_by") == "manual" else None
    return hashlib.sha256(json.dumps([terms, manual], sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def next_failure_count(check, deal, basis):
    """已降级后经人工复核重新上架，旧失败不能直接触发再次降级。"""
    prior = check.get("fail_streak", 0)
    previous_basis = check.get("fail_basis")
    if previous_basis:
        return prior + 1 if previous_basis == basis else 1
    # 无指纹的旧记录只在有明确的人工复核、且旧轮已经达到降级线时起新轮。
    if prior >= 2 and deal.get("verify_by") == "manual":
        at, verified = parse_stamp(check.get("at")), parse_stamp(deal.get("verified_at"))
        if at and verified and at.tzinfo and verified.tzinfo and verified > at:
            return 1
    return prior + 1


def judged_today(check, day, tz=BJ):
    """这一条今天（默认北京时间）是否已经判出「通过 / 不通过」。判出的当天不再重复抓；
    判不了的、没排上的不算，留给当天下一轮补抓。"""
    check = check or {}
    at = parse_stamp(check.get("at"))
    return bool(at) and at.astimezone(tz).date() == day and check.get("verdict") in ("pass", "fail")


def days_since(value, now=NOW):
    stamp = parse_stamp(value)
    if not stamp:
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=BJ)
    return (now - stamp).days


def free_model_rows(catalog):
    return [{"id": m["id"], "ctx": str(m.get("context_length") or ""), "note": ""}
            for m in catalog if m["id"].endswith(":free")]


def probe_entry(url):
    with open_url(url, 10) as response:
        response.read(1024)
        return response.status


def check_entry_links(deals, sources, state, now, probe=probe_entry):
    """Check the public claim entry weekly for records without a rule monitor."""
    watched = {did for src in sources for did in src.get("deals", [])}
    watched.update(action["deal"] for src in sources for action in src.get("actions", []) if "deal" in action)
    targets = {}
    originals = {}
    for d in deals:
        if (not d.get("published") or d.get("verify_status") == "expired" or d["id"] in watched
                or d.get("category") == "intel_source" or d.get("type") == "warning"):
            continue
        key = link_key(d.get("url"))
        if key:
            targets.setdefault(key, []).append(d["id"])
            originals.setdefault(key, d["url"])

    previous = state.get("entry_links", {})
    current = {}
    for url, ids in sorted(targets.items()):
        key = hashlib.sha256(url.encode()).hexdigest()[:16]
        record = dict(previous.get(key, {}), deals=sorted(ids))
        current[key] = record
        last = record.get("checked_at")
        retry_days = 1 if record.get("fail_streak") else 7
        if last and now - datetime.datetime.fromisoformat(last.replace("Z", "+00:00")) < datetime.timedelta(days=retry_days):
            continue
        record["checked_at"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            # Probe the original link; link_key() only normalizes identity for deduplication.
            code = probe(originals[url])
            record.update(status="reachable", http=code, fail_streak=0)
        except urllib.error.HTTPError as exc:
            status = "access_limited" if exc.code in (401,403,429) else "http_error"
            record.update(status=status, http=exc.code, fail_streak=record.get("fail_streak", 0)+1)
        except (OSError, ValueError, HTTPException):
            record.update(status="unreachable", fail_streak=record.get("fail_streak", 0)+1)
            record.pop("http", None)
    state["entry_links"] = current
    return current


def review_items(deals, src_state, entry_links=None, checks=None, stale_days=14, relook_days=90):
    """复核队列分节：待复核 / 即将超期 / 证据不足 / 到期人工复看 / RSS 草稿 / 源失联 / 领取入口。"""
    checks = checks or {}
    queue, aging, thin, relook = [], [], [], []
    for d in deals:
        if not d.get("published", True):
            if str(d.get("notes", "")).startswith("🤖"):
                queue.append(f"- **RSS 草稿** `{d['id']}`：{d.get('value', '')[:60]} <{d.get('url', '')}> → 核实官方来源后改 `published:true` 并补 category/provider；不实就删条目")
            continue
        if d.get("verify_status") == "stale":
            queue.append(f"- **待复核** `{d['id']}`（{d['provider']}）：{d.get('stale_reason', '原因见 sync 运行摘要')} → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:\"verified\"`")
            continue
        if d.get("verify_status") != "verified":
            continue
        check = checks.get(d["id"]) or {}
        age = days_since(d.get("verified_at"))
        if age is not None and age >= stale_days - 3 and not check.get("last_pass", "").startswith(NOW_ISO[:10]):
            aging.append(f"- **即将超期** `{d['id']}`：{age} 天没被核验通过（{check.get('detail', '本次没查到')}）→ 用浏览器复看官方页，把原文句写进 `evidence`")
        if check.get("verdict") == "fail" and check.get("fail_streak", 0) >= 1:
            queue.append(f"- **疑似已变** `{d['id']}`：{str(check.get('detail', ''))[:150]} → 复看官方页；下次核验仍对不上会自动降为待复核")
        if not d.get("evidence") and d.get("type") != "warning":
            detail = str(check.get("detail", ""))
            if check.get("verdict") == "unknown" and ("锚点对不上" in detail or "没有可用数字锚点" in detail or "抓不到" in detail):
                thin.append(f"- **待补证据** `{d['id']}`：{detail[:150]} → 打开官方页核对，把原文句写进 `evidence: [{{\"url\",\"quote\"}}]`；不实就改值或归档")
        reviewed = days_since(d.get("reviewed_at"))
        if reviewed is not None and reviewed >= relook_days:
            relook.append(f"- **到期人工复看** `{d['id']}`：人工复核已 {reviewed} 天（{str(d.get('reviewed_at'))[:10]}），机器续期不等于人看过")
    for sid, st in sorted(src_state.items()):
        if st.get("fail_streak", 0) >= 3:
            queue.append(f"- **源失联** `{sid}`：连续 {st['fail_streak']} 次失败（{st.get('last_error', '')}）→ 检查 URL 是否失效，或从 tools/sources.json 移除")

    for entry in (entry_links or {}).values():
        if entry.get("fail_streak", 0) >= 3:
            queue.append(f"- **领取入口需检查** {', '.join(entry['deals'])}：连续 {entry['fail_streak']} 次未确认可达（{entry['status']}）；权益保持原核验状态")
    return queue + aging + thin + relook


def main() -> int:
    cfg = json.loads((ROOT / "tools" / "sources.json").read_text())
    state_path = ROOT / ".sync-state.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {"sources": {}}
    src_state = state.setdefault("sources", {})

    deals = json.loads((ROOT / "deals.json").read_text())
    original_evidence = evidence_snapshot(deals)
    prices = json.loads((ROOT / "prices.json").read_text())
    by_id = {d["id"]: d for d in deals}
    summary = []        # 运行摘要
    deals_dirty = False
    prices_dirty = False
    pages = {}          # url → 可见正文（抓不到为 None）；本次运行每个 URL 只抓一次
    fetch_errors = {}
    passed = []         # 本次核验通过的条目

    def bump(deal_ids, src_id=None):
        """一天核验一次：已发布且仍为 verified 的条目，当天（北京时间）还没续过才写核验戳。
        被降级（stale）的条目必须人工核实后才能恢复，页面恢复稳定不算数。"""
        nonlocal deals_dirty
        for did in deal_ids:
            d = by_id.get(did)
            if not d:
                summary.append(f"WARN 源 {src_id} 引用的 deal {did} 不存在")
                continue
            if not d.get("published", True) or d.get("verify_status") != "verified" or verified_on(d, TODAY_BJ):
                continue
            d["verified_at"] = NOW_ISO
            d["verify_by"] = "auto"
            deals_dirty = True

    for src in cfg["sources"]:
        sid, url, styp = src["id"], src["url"], src["type"]
        st = src_state.setdefault(sid, {})
        try:
            text = fetch(url, ua=src.get("ua"))
            if len(text) < src.get("min_len", 200):
                raise ValueError(f"响应过短（{len(text)} 字符），保留原基线")
            if styp == "json":
                data = json.loads(text)
                catalog = data.get("data") if isinstance(data, dict) else None
                if not isinstance(catalog, list) or not catalog or not all(
                    isinstance(m, dict) and isinstance(m.get("id"), str) and m["id"] for m in catalog
                ):
                    raise ValueError("模型列表为空或格式异常，保留原数据")
        except Exception as e:
            st["fail_streak"] = st.get("fail_streak", 0) + 1
            st["last_error"] = f"{type(e).__name__}: {e}"[:200]
            summary.append(f"FAIL {sid}: {st['last_error']}")
            continue
        st["fail_streak"] = 0
        st.pop("last_error", None)
        st["last_ok"] = NOW_ISO
        h = content_hash(text)

        if styp == "json":
            models = [m["id"] for m in catalog]
            free = [m["id"] for m in data.get("data", []) if str(m.get("id", "")).endswith(":free")]
            ctx = {
                "n_models": len(models), "n_free": len(free),
                "top_models": "、".join(models[:3]), "free_top": "、".join(free[:3]),
            }
            for act in src.get("actions", []):
                if act["do"] == "update_deal":
                    d = by_id.get(act["deal"])
                    if not d:
                        summary.append(f"WARN {sid}: deal {act['deal']} 不存在")
                        continue
                    new_val = act["template"].format(**ctx)
                    if d.get("value") != new_val:
                        summary.append(f"UPDATE {sid} → {act['deal']}: 文案已随 API 更新")
                    deals_dirty |= d.get("value") != new_val
                    d["value"] = new_val
                    if act.get("template_en"):
                        new_en = act["template_en"].format(**ctx)
                        deals_dirty |= d.get("value_en") != new_en
                        d["value_en"] = new_en
                    if act.get("sync_free_models"):
                        rows = free_model_rows(catalog)
                        deals_dirty |= d.get("free_models") != rows
                        d["free_models"] = rows
                    if act.get("auto_verify", False):
                        bump([act["deal"]], sid)
                elif act["do"] == "sync_prices":
                    tag = f"auto:{sid}"
                    keep = [p for p in prices if p.get("source") != tag]
                    for m in free[: act.get("free_top", 3)]:
                        keep.append({"model": m, "provider": act["provider"], "layer": act["layer"],
                                     "currency": act["currency"], "input": 0, "output": 0, "free": True,
                                     "note": ":free 自动同步", "verified_at": str(TODAY), "source": tag})
                    if keep != prices:
                        prices = keep
                        prices_dirty = True
                        summary.append(f"UPDATE {sid} → prices.json: 免费模型行已同步（{min(act.get('free_top',3), len(free))} 行）")
            st["hash"], st["len"] = h, len(text)
            continue

        # ---- 哈希监控源：两次观测确认制（只留痕，不直接降级）----
        # 页面「每次请求都在变」（计数器/轮换 banner/时间戳）会永远误报；只有同一新哈希
        # 连续出现 confirm_runs 次才认定为真实变更。变更本身不动条目：页面改版、加一行公告、换个 banner
        # 都会变哈希，12-12 之前「一变就降级」三天误伤 100 条。条目的去留交给下面的每日核验按原文判定。
        if styp == "watch":
            pages.setdefault(url, page_text(text))
            prev = st.get("hash")
            st["len"] = len(text)
            confirm_runs = src.get("confirm_runs", 2)
            if prev is None:
                st["hash"] = h
                summary.append(f"BASE  {sid}: 首次抓取，建立基线")
                continue
            if h == prev:
                st.pop("pending", None)
                continue
            pend = st.get("pending") or {}
            if pend.get("hash") == h:
                pend["seen"] = pend.get("seen", 1) + 1
                if pend["seen"] >= confirm_runs:
                    st["hash"] = h
                    st.pop("pending", None)
                    st["changed_at"] = NOW_ISO
                    summary.append(f"CHANGED {sid}: 连续 {pend['seen']} 次观测到新内容，关联的 {len(src.get('deals', []))} 条交每日核验判定")
                else:
                    st["pending"] = pend
            else:
                st["pending"] = {"hash": h, "seen": 1}
            continue

        # ---- RSS 源：关键词过滤 → 只进草稿 ----
        if styp == "rss":
            inc, exc = src.get("include", []), src.get("exclude", [])
            items = re.findall(r"<item>(.*?)</item>", text, re.S)
            added = 0
            for it in items:
                title_m = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", it, re.S)
                link_m = re.search(r"<link>(.*?)</link>", it, re.S)
                if not (title_m and link_m):
                    continue
                title = htmlmod.unescape(title_m.group(1).strip())
                link = link_m.group(1).strip()
                tid_m = re.search(r"/t/[^/]+/(\d+)", link)
                if not tid_m:
                    continue
                did = f"ld-{tid_m.group(1)}"
                if any(x in title for x in exc) or not any(x in title.lower() for x in inc):
                    continue
                if did in by_id:
                    continue
                deals.append({
                    "id": did, "provider": "Linux.do 线索", "category": "reseller", "type": "limited_promo",
                    "value": title[:90], "region": "cn", "url": link,
                    "verify_status": "stale", "verified_at": NOW_ISO, "difficulty": 2, "published": False,
                    "notes": "🤖 RSS 自动抓取草稿：人工核实官方来源后再发布；命中黑名单的多号/合租类已过滤",
                })
                by_id[did] = deals[-1]
                added += 1
            if added:
                deals_dirty = True
                summary.append(f"DRAFT {sid}: 新增 {added} 条草稿（黑名单已过滤 {len(exc)} 类风险词）")
            st["hash"], st["len"] = h, len(text)
            continue

    # ---- 每日核验（一天一次）：逐条拿官方页原文对证据 ----
    # 通过 → 当天续一次核验戳；不通过 → 连续两次才降级（防单次渲染不全误伤）；判不了 → 不动状态。
    # 有 evidence 原文句的条目一律可自动续（人核过这句，机器只确认它还在）；
    # 只有数字锚点的条目，要源（或条目）显式开了 auto_verify 才续——锚点比原文句粗，默认不放开。
    checks = state.setdefault("deal_checks", {})
    watch_of = {}
    for s in cfg["sources"]:
        for did in s.get("deals") or []:
            watch_of.setdefault(did, []).append(s)
    extra = set()
    # 没挂监控源的条目要另抓它自己的官方页；给这部分一个总时限，免得几个死链把 45 分钟的作业拖垮。
    # 超时限没抓到的不算一次观测（状态原样留着），当天下一轮接着抓。
    extra_deadline = time.monotonic() + cfg.get("extra_fetch_seconds", 240)
    extra_timeouts = {}

    def page_for(url, ua=None):
        if url in pages:
            return pages[url]
        if url not in extra:
            extra.add(url)
            if time.monotonic() > extra_deadline:
                extra_timeouts[url] = "本轮超出抓取时限，没查"
                return None
            time.sleep(0.5)
            try:
                pages[url] = page_text(fetch(url, timeout=12, ua=ua))
            except Exception as e:                     # 403 / 超时 / DNS：记原因，不动条目
                fetch_errors[url] = f"{type(e).__name__}: {e}"[:120]
        return pages.get(url)

    def last_check(d):
        return parse_stamp((checks.get(d["id"]) or {}).get("at"))

    # 一天核验一次：今天已经判出通过 / 不通过的条目不再抓；判不了的和没排上的留给当天下一轮。
    # 最久没核验的排前面，超时限时不会总是同一批落在后面。
    # warning 是历史事实/避雷备注，没有「额度在不在」可核，不进来，靠到期人工复看。
    todo = [d for d in deals
            if d.get("published", True) and d.get("verify_status") == "verified" and d.get("type") != "warning"]
    todo.sort(key=lambda d: last_check(d) or datetime.datetime.min.replace(tzinfo=datetime.timezone.utc))
    tally = {"pass": 0, "fail": 0, "unknown": 0}
    deferred = 0
    for d in todo:
        c = checks.setdefault(d["id"], {})
        if judged_today(c, TODAY_BJ):
            tally[c["verdict"]] += 1
            continue
        evidence = [e for e in (d.get("evidence") or []) if isinstance(e, dict) and e.get("quote") and e.get("url")]
        urls = list(dict.fromkeys(e["url"] for e in evidence)) if evidence else []
        if not evidence:
            for s in watch_of.get(d["id"], []):
                if s["url"] not in urls:
                    urls.append(s["url"])
            for s in d.get("sources") or []:
                if isinstance(s, dict) and s.get("kind") == "official" and s.get("url") and s["url"] not in urls:
                    urls.append(s["url"])
            if d.get("url") and d["url"] not in urls:
                urls.append(d["url"])
        texts = [(u, page_for(u, ua=next((s.get("ua") for s in watch_of.get(d["id"], []) if s["url"] == u), None))) for u in urls]
        r = check_deal(d, texts)
        if r["url"] in extra_timeouts:                 # 本轮没排上：不算观测，不动状态也不记时间
            tally["unknown"] += 1
            deferred += 1
            continue
        if r["verdict"] == "unknown" and r["url"] in fetch_errors:
            r["detail"] = f"{r['detail']}（{fetch_errors[r['url']]}）"
        # 数字锚点比原文句粗（派生合计、1M/100万 写法、状态记录里的日期都会对不上）：
        # 没开 auto_verify 的条目锚点对不上只提醒，不降级——降级与否留给人。
        opted_in = bool(d.get("auto_verify", False) or any(s["url"] == r["url"] and s.get("auto_verify") for s in watch_of.get(d["id"], [])))
        if r["verdict"] == "pass" and not evidence and not opted_in:
            r["verdict"], r["detail"] = "unknown", f"{r['detail']}；只有数字锚点且未开 auto_verify，不自动续期"
        if r["verdict"] == "fail" and not evidence and not opted_in:
            r["verdict"], r["detail"] = "unknown", f"锚点对不上（未开 auto_verify，不降级）：{r['detail']}"
        if r["verdict"] == "fail":
            basis = check_basis(d, evidence)
            c["fail_streak"] = next_failure_count(c, d, basis)
            c["fail_basis"] = basis
        else:
            c.pop("fail_basis", None)
        c.update(at=NOW_ISO, verdict=r["verdict"], how=r["how"], url=r["url"], detail=r["detail"][:200])
        tally[r["verdict"]] += 1
        if r["verdict"] == "pass":
            c["fail_streak"], c["last_pass"] = 0, NOW_ISO
            if not verified_on(d, TODAY_BJ):
                bump([d["id"]])
                passed.append(d["id"])
        elif r["verdict"] == "fail":
            if c["fail_streak"] >= 2:
                d["verify_status"] = "stale"
                d["stale_reason"] = f"每日核验未通过（连续 {c['fail_streak']} 次）：{r['detail']}"
                deals_dirty = True
                summary.append(f"STALE {d['id']}: {d['stale_reason']}")
            else:
                summary.append(f"WARN  {d['id']}: 核验未通过 1/2（{r['detail']}）")
        else:
            c["fail_streak"] = 0
    state["deal_checks"] = {k: v for k, v in checks.items() if k in by_id}
    summary.insert(0, f"VERIFY 通过 {tally['pass']} / 未通过 {tally['fail']} / 判不了 {tally['unknown']}"
                      f"（已发布已核验 {sum(tally.values())} 条，续期 {len(passed)} 条，本轮没排上 {deferred} 条）")

    # ---- 规则引擎 1：截止日自动失效 ----
    for d in deals:
        dl = d.get("deadline")
        if d.get("verify_status") != "expired" and deadline_passed(dl, NOW):
            d["verify_status"] = "expired"
            d["stale_reason"] = f"截止 {dl} 已过（自动标失效）"
            deals_dirty = True
            summary.append(f"EXPIRE {d['id']}: deadline {dl} 已过")

    # ---- 规则引擎 2：超期没被核验过 → 自动降级（兜底：壳页 / 403 / 没证据的条目不能永远挂着「已核验」）----
    stale_days = cfg.get("stale_days", 14)
    for d in deals:
        if d.get("verify_status") != "verified" or not d.get("published", True) or d.get("type") == "warning":
            continue
        age = days_since(d.get("verified_at"))
        if age is None:
            continue
        if age > stale_days:
            d["verify_status"] = "stale"
            last = (state.get("deal_checks", {}).get(d["id"]) or {}).get("detail", "")
            d["stale_reason"] = f"超过 {stale_days} 天没有被核验通过（{last or '没有可抓的源页'}）"
            deals_dirty = True
            summary.append(f"STALE {d['id']}: {age} 天未被核验")

    # ---- 复核队列 = 当前状态的实时视图（从 deals + 源健康推导，人工修复即自动出队）----
    entry_links = check_entry_links(deals, cfg["sources"], state, NOW)
    queue = review_items(deals, src_state, entry_links, state.get("deal_checks", {}), stale_days)

    dropped = lost_evidence(original_evidence, evidence_snapshot(deals))
    if dropped:
        for did, links in dropped.items():
            print(f"ERROR 信源回归 {did}: {' / '.join(links)}")
        return 1

    # ---- 写回 ----
    if DRY:
        print("== DRY RUN，不写文件 ==")
    else:
        if deals_dirty:
            dump_lines(ROOT / "deals.json", deals)
        if prices_dirty:
            dump_lines(ROOT / "prices.json", prices)
        state["generated_at"] = NOW_ISO
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (ROOT / "review-queue.md").write_text(
            "# 人工复核队列（sync.py 每次运行自动重算；人工修复对应条目后自动消失）\n\n"
            "机器每天按官方页原文核验一次（有 `evidence` 原文句看句子在不在，没有的看数字锚点）。"
            "机器判断不了或判断为「已变」的都在这里：待复核、即将超期、证据不足、到期人工复看、来源失联、RSS 草稿。\n"
            "处理方式：打开官方页核对 → 改 deals.json 对应条目（更新 value → 把原文句写进 `evidence: [{\"url\",\"quote\"}]` → `verify_status:\"verified\"`；不实 → 归档并保留证据）。\n\n"
            + ("\n".join(queue) if queue else "✅ 当前为空 —— 没有待人工处理的事项") + "\n",
            encoding="utf-8")
        rc = subprocess.run([sys.executable, str(ROOT / "tools" / "check.py")]).returncode
        if rc != 0:
            print("!! check.py 校验失败，数据未提交（回滚请看 git diff）")
            return rc

    print(f"== sync {NOW_ISO} ==")
    pub = sum(1 for d in deals if d.get("published", True))
    ver = sum(1 for d in deals if d.get("published", True) and d.get("verify_status") == "verified")
    auto = sum(1 for d in deals if d.get("verify_by") == "auto")
    print(f"deals {len(deals)}（发布 {pub} / 验证 {ver} / 自动核验 {auto}）| prices {len(prices)} | 源 {len(cfg['sources'])} | 待复核事项 {len(queue)}")
    for s in summary:
        print(" ", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
