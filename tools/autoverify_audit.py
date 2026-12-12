#!/usr/bin/env python3
"""自动续证资格审计（只读、零 token）：哪些 watch 源的页面静态文本里仍然带着关联条目的关键数字。

背景：sync.py 只给 auto_verify=true 的源续核验戳，而 sources.json 里目前没有一个源开了自动续证，
于是已发布条目每 14 天必然掉成「待复核」。开自动续证的前提是「页面稳定 ⇒ 规则没变」，
这只对静态 HTML 里真的写着规则数字的页面成立；JS 空壳页哈希不变说明不了任何事。

判定：把每条关联条目 value / token_quota 里的数字当锚点，看它们是否出现在抓到的页面正文里。
  eligible   锚点覆盖率 ≥ 阈值且正文够长（页面是静态的、规则还在）
  shell      正文太短（JS 空壳，静态 HTML 不含规则）
  changed    页面可达但锚点大多不在（规则可能已变，需人工复核）
  fetch-fail  抓不到

用法：python3 tools/autoverify_audit.py [--threshold 0.6] [--only-stale] [--out <目录>]
只读 deals.json / sources.json，不改任何数据；抓取结果缓存到 /tmp/autoverify-audit-cache/ 以便复跑不重抓。"""
import argparse
import html as htmlmod
import json
import re
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "Mozilla/5.0 (compatible; tokenmost-sync/1.0; +https://tokenmost.com)"}
CACHE = Path("/tmp/autoverify-audit-cache")
UNIT_CN = {"tokens": ("tokens", "Token", "tokens"), "credits": ("credits", "积分"), "CNY": ("元", "¥"), "USD": ("美元", "$"),
           "hours": ("小时", "h"), "requests": ("次", "requests"), "days": ("天",), "GB": ("GB", "GiB"), "months": ("个月", "月")}


def _http_guard(u: str) -> str:
    """SSRF 加固（CWE-918）：urlparse 校验 scheme 只放行 http/https（输入来自仓内配置/常量，行为不变）。"""
    from urllib.parse import urlparse
    if urlparse(str(u)).scheme not in ("http", "https"):
        raise ValueError("非 http(s) 地址已拦截: %s" % str(u)[:80])
    return u


def fetch(url, timeout=20):
    """与 sync.py 同款抓取：手动跟随重定向（含 308），失败返回 (None, 原因)"""
    _http_guard(url)
    for _ in range(5):
        req = urllib.request.Request(url, headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                raw = r.read(3_000_000)
                return raw, None
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location") if e.headers else None
            if e.code in (301, 302, 303, 307, 308) and loc:
                url = urljoin(url, loc)
                continue
            return None, "HTTP %s" % e.code
        except Exception as e:                      # 超时 / DNS / TLS / 编码
            return None, type(e).__name__
    return None, "too many redirects"


def page_text(raw):
    s = raw.decode("utf-8", "ignore")
    s = re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1>", " ", s)
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = htmlmod.unescape(s)
    s = re.sub(r"[\u00a0\u200b\u3000]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_digits(s):
    # 1,000 / 1 000 这类千分位在两边写法不同，统一掉
    return re.sub(r"(?<=\d)[,\s](?=\d{3}(?!\d))", "", s)


def amount_variants(amount):
    """结构化额度的多种页面写法：100000000 → 1亿 / 1 亿 / 100000000 / 100,000,000"""
    out = set()
    try:
        a = float(amount)
    except Exception:
        return out
    if a == int(a):
        a = int(a)
        out.add(str(a))
        out.add("{:,}".format(a))
        if a >= 10000 and a % 10000 == 0:
            out.add("%d万" % (a // 10000))
            out.add("%d 万" % (a // 10000))
        if a >= 100000000 and a % 100000000 == 0:
            out.add("%d亿" % (a // 100000000))
            out.add("%d 亿" % (a // 100000000))
    else:
        out.add(str(a))
    return {x for x in out if len(x.replace(".", "").replace(",", "")) >= 2 or "." in x}   # 一位数太泛，不要


def anchors_of(deal):
    """条目的关键数字锚点：value 里的数字 + token_quota 的结构化额度。返回 [(锚点原文, 变体集合, 是否结构化)]"""
    out = []
    value = re.sub(r"[*`]", "", str(deal.get("value") or ""))
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)*", value):
        raw = m.group(0)
        digits = raw.replace(",", "")
        if len(digits) < 2 and "." not in digits:
            continue                                # 一位数到处都是，没有区分度
        variants = {raw, digits, "{:,}".format(int(digits)) if digits.isdigit() and len(digits) >= 4 else digits}
        out.append((raw, variants, False))
    for q in deal.get("token_quota") or []:
        if isinstance(q, dict) and q.get("amount") is not None:
            v = amount_variants(q["amount"])
            if v:
                out.append(("%s %s" % (q["amount"], q.get("unit") or ""), v, True))
    return out


def verdict(text, deals, threshold):
    if len(text) < 300:
        return "shell", "正文仅 %d 字（JS 空壳，规则不在静态 HTML 里）" % len(text), []
    rows = []
    for d in deals:
        anc = anchors_of(d)
        if not anc:
            rows.append((d["id"], None, 0, 0, []))
            continue
        hit = [(raw, list(v)) for raw, v, _ in anc if any(x in text for x in v)]
        cov = len(hit) / len(anc)
        rows.append((d["id"], cov, len(hit), len(anc), [h[0] for h in hit]))
    scored = [r for r in rows if r[1] is not None]
    if not scored:
        return "changed", "关联条目没有可用锚点", rows
    cov = sum(r[1] for r in scored) / len(scored)
    if cov >= threshold:
        return "eligible", "锚点平均覆盖率 %.0f%%（%d 条）" % (cov * 100, len(scored)), rows
    return "changed", "锚点平均覆盖率仅 %.0f%%（规则可能已变）" % (cov * 100), rows


def main():
    ap = argparse.ArgumentParser(description="自动续证资格审计（只读）")
    ap.add_argument("--threshold", type=float, default=0.6)
    ap.add_argument("--only-stale", action="store_true", help="只审关联了「待复核」条目的源")
    ap.add_argument("--out", default=str(ROOT / "data-research" / "audits"))
    a = ap.parse_args()
    deals = json.load(open(ROOT / "deals.json", encoding="utf-8"))
    by_id = {d["id"]: d for d in deals}
    sources = json.load(open(ROOT / "tools" / "sources.json", encoding="utf-8"))["sources"]
    CACHE.mkdir(exist_ok=True)
    now = datetime.now(timezone(timedelta(hours=8)))
    results, fetched = [], 0
    for src in sources:
        if src.get("type", "watch") != "watch":
            continue
        linked = [by_id[i] for i in src.get("deals") or [] if i in by_id and by_id[i].get("published")]
        if not linked:
            continue
        if a.only_stale and not any(d.get("verify_status") == "stale" for d in linked):
            continue
        url = src["url"]
        key = re.sub(r"[^A-Za-z0-9]+", "_", url)[-120:]
        cache = CACHE / (key + ".bin")
        raw = cache.read_bytes() if cache.exists() else None
        if raw is None:
            raw, err = fetch(url)
            fetched += 1
            time.sleep(0.6)
            if raw is None:
                results.append({"id": src["id"], "url": url, "verdict": "fetch-fail", "reason": err,
                                "deals": [{"id": d["id"], "status": d.get("verify_status")} for d in linked],
                                "auto_verify": src.get("auto_verify")})
                continue
            cache.write_bytes(raw)
        text = norm_digits(page_text(raw))
        v, reason, rows = verdict(text, linked, a.threshold)
        results.append({"id": src["id"], "url": url, "verdict": v, "reason": reason, "text_len": len(text),
                        "auto_verify": src.get("auto_verify"),
                        "deals": [{"id": r[0], "status": by_id[r[0]].get("verify_status"), "coverage": r[1],
                                   "hits": r[3] and "%d/%d" % (r[2], r[3]), "anchors": r[4]} for r in rows]})
    c = Counter(r["verdict"] for r in results)
    deal_sets = {k: {d["id"] for r in results if r["verdict"] == k for d in r["deals"]} for k in c}
    stale_total = sum(1 for d in deals if d.get("published") and d.get("verify_status") == "stale")
    stale_covered = {d["id"] for r in results for d in r["deals"] if d["status"] == "stale"}

    def strength(row):                         # 强证据 = 锚点 ≥3 且覆盖 ≥80%；其余算弱证据
        if not row.get("hits"):
            return "weak"
        hit, total = map(int, row["hits"].split("/"))
        return "strong" if total >= 3 and hit / total >= 0.8 else "weak"
    el_rows = [d for r in results if r["verdict"] == "eligible" for d in r["deals"]]
    n_keep = sum(1 for d in el_rows if d["status"] == "verified")
    n_strong = sum(1 for d in el_rows if d["status"] == "stale" and strength(d) == "strong")
    n_weak = sum(1 for d in el_rows if d["status"] == "stale" and strength(d) == "weak")
    lines = ["# 自动续证资格审计（%s 生成，只读）" % now.strftime("%Y-%m-%d %H:%M"), "",
             "问题：sources.json 的 watch 源没有一个开 `auto_verify`，sync.py 因此从不续核验戳；已发布条目超过 14 天即降「待复核」。",
             "本次审计 %d 个源（关联已发布条目），新抓 %d 页，判定锚点阈值 %.0f%%。判定只说明「页面静态文本是否仍含条目关键数字」，不代表权益已实领。" % (len(results), fetched, a.threshold * 100),
             "",
             "## 结论",
             "",
             "- 全库待复核 %d 条；本次审计覆盖到其中 %d 条（其余 %d 条没有挂任何监控源）" % (stale_total, len(stale_covered), stale_total - len(stale_covered)),
             "- **eligible（可开自动续证）**：%d 个源 / %d 条条目，其中待复核 %d 条" % (
                 c.get("eligible", 0), len(deal_sets.get("eligible", ())), sum(1 for r in results if r["verdict"] == "eligible" for d in r["deals"] if d["status"] == "stale")),
             "    - 其上当前**已核验**的 %d 条：开了自动续证就不会再掉成待复核" % n_keep,
             "    - 待复核里**强证据**（锚点 ≥3 且覆盖 ≥80%%）%d 条：人工复核一遍即可恢复；**弱证据**（锚点 ≤2 或覆盖 <80%%）%d 条：必须逐条读页面原文" % (n_strong, n_weak),
             "- changed（页面在但数字对不上，需人工复核）：%d 个源 / %d 条" % (c.get("changed", 0), len(deal_sets.get("changed", ()))),
             "- shell（JS 空壳，静态页不含规则）：%d 个源 / %d 条" % (c.get("shell", 0), len(deal_sets.get("shell", ()))),
             "- fetch-fail（抓不到）：%d 个源 / %d 条" % (c.get("fetch-fail", 0), len(deal_sets.get("fetch-fail", ()))),
             "",
             "处置建议：`eligible` 的源把 `auto_verify` 改 true（sync 在页面哈希不变时续证、连续两次观测到变化仍会降级待复核）。"
             "注意 sync 的续证只作用于「仍是 verified」的条目——已经待复核的要人工核实恢复之后，自动续证才接得上。"
             "`shell` 的源需要换成静态可读的规则页或走人工 / 接口核验；`changed` 的进复核队列。改不改由主会话与老板定，本脚本不动数据。",
             ""]
    names = {"eligible": "可开自动续证", "changed": "需人工复核", "shell": "JS 空壳页", "fetch-fail": "抓取失败"}
    for k in ("eligible", "changed", "shell", "fetch-fail"):
        part = [r for r in results if r["verdict"] == k]
        if not part:
            continue
        lines += ["## %s（%d 个源）" % (names[k], len(part)), "", "| 源 | 页面 | 关联条目（状态 / 命中锚点） | 说明 |", "| --- | --- | --- | --- |"]
        for r in part:
            ds = "；".join("%s（%s%s%s）" % (
                d["id"], {"verified": "已核验", "stale": "待复核", "expired": "已失效"}.get(d["status"], d["status"]),
                "" if d.get("coverage") is None else " / 覆盖率 %.0f%%" % (d["coverage"] * 100),
                "" if not d.get("hits") else " / 命中 " + ", ".join(d.get("anchors") or [])) for d in r["deals"])
            lines.append("| %s | %s | %s | %s |" % (r["id"], r["url"], ds, r.get("reason", "")))
        lines.append("")
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    day = now.strftime("%Y%m%d")
    (out_dir / ("autoverify-audit-%s.md" % day)).write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out_dir / ("autoverify-audit-%s.json" % day)).write_text(
        json.dumps({"generated_at": now.isoformat(), "threshold": a.threshold, "results": results}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(lines[:18]))
    print("written:", out_dir / ("autoverify-audit-%s.md" % day))


if __name__ == "__main__":
    main()
