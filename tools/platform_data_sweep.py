#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""platform_data_sweep.py — 平台数据巡检器：逐平台只读取证，合入运营看板

用法:
  python3 tools/platform_data_sweep.py                 # 采集全部已实现平台，写 platform-metrics.json
  python3 tools/platform_data_sweep.py --merge         # 采集 + 合入 dashboard-data.json（之后跑 dashboard_check / refresh）
  python3 tools/platform_data_sweep.py --merge csdn    # 只跑某个平台
依赖 Kimi WebBridge（127.0.0.1:10086）与老板 Chrome 里的登录态。

纪律（12-04 定型，每条都有出处）:
  - 自开后台标签页，用完即关；绝不导航老板或其他执行者正在用的标签页。
  - 绑定用私有会话 OWN_SESSION：attach_tab 是会话级单标签绑定，借用共享会话会把别人的绑定抢走（12-03 并发冲突根因）。
    新标签页靠「建前/建后标签页集合求差」认领，不按 URL 猜——同 URL 可能不止一个标签页，猜错就关了别人的。
  - 只读：不点任何发布/保存类按钮，不写平台侧内容。
  - 解析不出有效数据一律 ok:false；--merge 只采用 ok 且完整的结果，绝不把空值写进看板。
    （12-03 首版 ok:true 却带回全 0，就是这条的反面教材。）
  - CSDN 表格不是 <tr>：按「浏览」链接向上找只含一个时间戳的行容器再解析。
  - 知乎档案页 URL 不带后缀（/overview 是 404）；创作分在创作中心页。
"""
import json, os, re, sys, time, urllib.request
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
METRICS = os.path.join(ROOT, "data-research", "seo", "platform-metrics.json")
DASHBOARD = os.path.join(ROOT, "dashboard-data.json")

BRIDGE = "http://127.0.0.1:10086/command"
OWN_SESSION = "tokenmost-metrics"     # 本工具私有会话
OWN_TABS = set()                      # open_own_tab 差集认领到的 tabId，close_own_tab 只认这里面的
ZHIHU_PROFILE = "iiii-34-88-71"


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def wb(req):
    if not BRIDGE.lower().startswith(("http://", "https://")):  # SSRF 加固：桥地址只放行 http(s)
        raise ValueError("非 http(s) 桥地址已拦截: %s" % BRIDGE[:80])
    r = urllib.request.Request(BRIDGE, data=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                               headers={"Content-Type": "application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(r, timeout=40).read())


def ev(sess, code, tries=3):
    for _ in range(tries):
        v = wb({"action": "evaluate", "args": {"code": code}, "session": sess}).get("data", {}).get("value")
        if v is not None:
            return v
        time.sleep(4)
    return None


def browser_tabs():
    """全浏览器标签页清单，不依赖会话绑定"""
    return wb({"action": "list_browser_tabs", "args": {}, "session": OWN_SESSION}).get("data", {}).get("tabs", [])


def open_own_tab(url):
    """后台开一个新标签页并绑定到私有会话，返回 tabId。
       桥接的 cdp 只对「已绑定活标签页」的会话生效，所以先把私有会话绑到一个现成的闲置标签页借道
       （12-05 实锤：共享会话绑定的页被关掉后，借它发 CDP 一律 502）"""
    tabs = browser_tabs()
    if not tabs:
        raise RuntimeError("浏览器没有任何标签页：Chrome 未开或 Kimi 扩展掉线")
    idle = [t for t in tabs if not t.get("active")] or tabs
    # 借道页必须能被扩展附着：Chrome 里那份 v2.0.24 扩展对 chrome:// / about: 页报
    # 「Cannot access a chrome:// URL」（12-06 实锤，窗口里多了一个新标签页就全挂），所以只在 file:// 和 http(s) 里挑
    attachable = [t for t in idle if t["url"].startswith(("file://", "http://", "https://"))]
    launch = (next((t for t in attachable if t["url"].startswith("file://")), None)
              or (attachable[0] if attachable else idle[0]))["tabId"]
    if not wb({"action": "attach_tab", "args": {"tabId": launch}, "session": OWN_SESSION}).get("data", {}).get("success"):
        raise RuntimeError("借道标签页 attach_tab 失败")
    before = {t["tabId"] for t in browser_tabs()}
    r = wb({"action": "cdp", "args": {"method": "Target.createTarget",
                                      "params": {"url": url, "background": True}}, "session": OWN_SESSION})
    if not r.get("ok"):
        raise RuntimeError("createTarget 失败: %s" % str(r.get("error"))[:80])
    diff = set()
    for _ in range(10):
        time.sleep(1)
        diff = {t["tabId"] for t in browser_tabs()} - before
        if len(diff) == 1:
            break
    if len(diff) != 1:
        raise RuntimeError("没能唯一认领新标签页，差集=%s" % sorted(diff))
    tid = diff.pop()
    OWN_TABS.add(tid)          # 只有差集认领到的页才允许关：会话清单里还混着借道绑定的现成页
    try:
        if not wb({"action": "attach_tab", "args": {"tabId": tid}, "session": OWN_SESSION}).get("data", {}).get("success"):
            raise RuntimeError("attach_tab 失败")
    except Exception:
        close_own_tab(tid)
        raise
    if any(t["tabId"] == tid and t.get("active") for t in browser_tabs()):
        log("  ⚠ 新标签页成了前台页（background 参数未生效），会短暂抢一次焦点")
    return tid


def close_own_tab(tid):
    if tid not in OWN_TABS:
        log("  拒绝关闭", tid, "：不是本工具差集认领开的标签页")
        return
    try:
        wb({"action": "close_tab", "args": {"tabId": tid}, "session": OWN_SESSION})
    except Exception as e:
        log("  关闭标签页失败", tid, str(e)[:60])


def wait_json(sess, code, check, timeout=45):
    """后台标签页定时器被节流：轮询到 check(parsed) 为真"""
    t0 = time.time()
    while time.time() - t0 < timeout:
        v = ev(sess, code, tries=1)
        if v is not None:
            try:
                d = json.loads(v)
            except Exception:
                d = None
            if d is not None and check(d):
                return d
        time.sleep(3)
    return None


def sweep_csdn():
    JS = r"""(() => {
  const DT = /\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}/g;
  const out = []; const seen = new Set();
  for (const a of document.querySelectorAll('a[href*="/article/details/"]')) {
    const m = (a.href || '').match(/details\/(\d+)/);
    if (!m || seen.has(m[1])) continue;
    let el = a;
    for (let k = 0; k < 10 && el; k++) {
      el = el.parentElement;
      if (!el || el === document.body) break;
      const t = el.innerText || '';
      const hits = t.match(DT) || [];
      if (!hits.length) continue;
      if (hits.length > 1) break;                       // 容器里不止一行：锚点不在行容器里
      const i = t.indexOf(hits[0]);
      const after = t.slice(i + hits[0].length);
      const nums = after.match(/^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)/);
      if (!nums) continue;
      const before = t.slice(0, i).trim().split('\n').map(s => s.trim()).filter(Boolean);
      out.push({id: m[1], title: (before[0] || '').slice(0, 40), date: hits[0],
                reads: +nums[1], likes: +nums[2], comments: +nums[3], favs: +nums[4],
                published: /^\s*\d+\s+\d+\s+\d+\s+\d+\s+同步多平台\s+数据/m.test(after)});
      seen.add(m[1]);
      break;
    }
  }
  const t = document.body.innerText || '';
  const pub = (t.match(/已发布\((\d+)\)/) || [])[1];
  const rej = (t.match(/未通过\((\d+)\)/) || [])[1];
  return JSON.stringify({pub: pub ? +pub : null, rej: rej ? +rej : null, rows: out});
})()"""
    tid = open_own_tab("https://mp.csdn.net/mp_blog/manage/article")
    try:
        d = wait_json(OWN_SESSION, JS, lambda d: d.get("pub") is not None and d.get("rows"), timeout=60)
    finally:
        close_own_tab(tid)
    base = {"platform": "CSDN", "checked_at": time.strftime("%Y-%m-%d %H:%M")}
    if not d:
        return dict(base, ok=False, err="内容管理页未渲染出文章列表")
    pub_rows = [r for r in d["rows"] if r["published"]]
    complete = d.get("pub") is not None and len(pub_rows) == d["pub"]
    if not pub_rows:
        return dict(base, ok=False, err="没有解析出已发布行", raw_count=len(d["rows"]))
    return dict(base, ok=True, complete=complete, published=d["pub"], rejected=d.get("rej"),
                total_reads=sum(r["reads"] for r in pub_rows), articles=pub_rows,
                unparsed=[r["id"] for r in d["rows"] if not r["published"]])


def sweep_zhihu():
    tid = open_own_tab("https://www.zhihu.com/people/%s" % ZHIHU_PROFILE)
    try:
        TABS = r"""(() => {
  const norm = s => (s||'').replace(/\u200b/g,'').replace(/\s+/g,'').trim();
  const c = {};
  for (const a of document.querySelectorAll('a')) {
    if (!a.offsetWidth) continue;
    const m = norm(a.textContent).match(/^(回答|想法|提问|文章|视频|专栏)([\d,]+)$/);
    if (m) c[m[1]] = +m[2].replace(/,/g, '');
  }
  return JSON.stringify(c);
})()"""
        counts = wait_json(OWN_SESSION, TABS, lambda d: "回答" in d)
        score = None
        if counts is not None:
            wb({"action": "navigate", "args": {"url": "https://www.zhihu.com/creator"}, "session": OWN_SESSION})
            CREATOR = r"""(() => {
  const t = document.body.innerText || '';
  const m = t.match(/创作分\s*([\d,]+)/);
  const lv = (t.match(/Lv\s*(\d+)/) || [])[1] || null;
  return JSON.stringify({score: m ? m[1] : null, lv: lv});
})()"""
            score = wait_json(OWN_SESSION, CREATOR, lambda d: d.get("score"))
    finally:
        close_own_tab(tid)
    base = {"platform": "知乎", "checked_at": time.strftime("%Y-%m-%d %H:%M")}
    if not counts:
        return dict(base, ok=False, err="档案页未渲染出 tab 计数")
    if not score:
        return dict(base, ok=False, err="创作中心页未读到创作分", counts=counts)
    return dict(base, ok=True, complete=True, counts=counts, creation_score=score["score"], level=score.get("lv"),
                live=sum(counts.get(k, 0) for k in ("回答", "想法", "提问", "文章", "视频", "专栏")))


SWEEPERS = {"csdn": sweep_csdn, "zhihu": sweep_zhihu}


def mmdd(iso):
    return iso[5:10]


def kpi(d, label):
    return next((k for k in d["kpis"] if k["label"] == label), None)


def account(d, platform):
    return next((a for a in d["accounts"] if a["platform"] == platform), None)


def to_int(s):
    try:
        return int(str(s).replace(",", ""))
    except Exception:
        return None


def merge_csdn(d, c):
    rows, sweep = d["csdn"]["rows"], c["articles"]
    by_id = {s["id"]: s for s in sweep}
    used, pairs = set(), []
    for r in rows:                                   # 第一遍：已记过文章 id 的按 id 对
        s = by_id.get(r.get("id"))
        if s and s["id"] not in used:
            used.add(s["id"]); pairs.append((r, s)); r["_matched"] = True
        else:
            r["_matched"] = False
    groups = defaultdict(list)                       # 第二遍：同一天发布的按日期对
    for r in rows:
        if not r["_matched"]:
            groups[r["date"]].append(r)
    for date, rs in groups.items():
        cands = sorted((s for s in sweep if s["id"] not in used and mmdd(s["date"]) == date),
                       key=lambda s: s["date"], reverse=True)
        if len(rs) == len(cands) and len(rs) > 1:    # 同日多篇：取阅读数差最小的配对
            cost = lambda cs: sum(abs(x["reads"] - y["reads"]) for x, y in zip(rs, cs))
            if cost(cands[::-1]) < cost(cands):
                cands.reverse()
        for r, s in zip(rs, cands):
            used.add(s["id"]); pairs.append((r, s)); r["_matched"] = True
    if len(pairs) != len(rows) or len(used) != len(sweep):
        return "看板 %d 行与实测 %d 行对不上（配上 %d），本平台不合入" % (len(rows), len(sweep), len(pairs))
    for r, s in pairs:
        r["id"] = s["id"]
        r["delta"] = "%+d" % (s["reads"] - r["reads"])
        r["deltaType"] = "up"
        r["reads"], r["lc"] = s["reads"], "%d/%d" % (s["likes"], s["favs"])
        r.pop("_matched", None)
    d["csdn"]["reads"] = sum(r["reads"] for r in rows)
    k = kpi(d, "CSDN 已发布阅读")
    if k:
        k["value"] = "{:,}".format(d["csdn"]["reads"])
        k["sub"] = "%d 篇在架 · 核于 %s" % (c["published"], c["checked_at"][5:])
    a = account(d, "CSDN")
    if a:
        a["data"] = "已发布 %d 篇（阅读 %s）· 审核未通过 %s 篇 · %s 实测" % (
            c["published"], k["value"] if k else "{:,}".format(d["csdn"]["reads"]), c["rejected"], c["checked_at"][5:])
        a["checked"] = c["checked_at"][5:10]
    return None


def merge_zhihu(d, z):
    c = z["counts"]
    d["zhihu"]["live"] = z["live"]
    d["zhihu"]["breakdown"] = " · ".join("%s %d" % (k, c[k]) for k in ("回答", "想法", "提问", "文章") if c.get(k))
    # 备注开头是数据来源句，跟着本次实测走；「另：」之后的待办原文保留
    tail = d["zhihu"].get("note", "").split("另：", 1)
    d["zhihu"]["note"] = "在架构成取自档案页 tab 计数，%s 实测。" % z["checked_at"][5:] + (
        "另：" + tail[1] if len(tail) > 1 else "")
    k = kpi(d, "知乎创作分")
    delta = ""
    if k:
        prev = to_int(k["value"])
        now = to_int(z["creation_score"])
        if prev is not None and now is not None and now != prev:
            delta = " · 较上次 %s%d" % ("+" if now > prev else "", now - prev)
        k["value"] = z["creation_score"]
        k["sub"] = "%s · 核于 %s%s" % ("Lv " + z["level"] if z.get("level") else "创作中心", z["checked_at"][5:], delta)
    a = account(d, "知乎")
    if a:
        nk = kpi(d, "知乎解禁后新回答")                 # 「解禁后新回答」是台账推算值，这里只原样带过去
        head = "解禁后新回答 %s 篇 · " % nk["value"] if nk else ""
        a["data"] = "%s在架 %d 条（%s）· 创作分 %s%s（%s 实测）" % (
            head, z["live"], "/".join("%s%d" % (x, c.get(x, 0)) for x in ("回答", "想法", "提问", "文章")),
            z["creation_score"], " Lv" + z["level"] if z.get("level") else "", z["checked_at"][5:])
        a["checked"] = z["checked_at"][5:10]
    return None


def dump_json_same_style(path, obj):
    """沿用文件原有缩进写出。这个文件不止一个会话在写，各写各的缩进会把整份文件重排成噪音 diff"""
    indent, tail = 2, ""
    if os.path.exists(path):
        raw = open(path, encoding="utf-8").read()
        m = re.search(r"\n([ \t]+)\"", raw)
        if m:
            indent = m.group(1)
        tail = "\n" if raw.endswith("\n") else ""
    if ".." in str(path).replace("\\", "/").split("/"):  # 写路径收口：拒绝 .. 穿越（合法调用传仓内绝对路径，行为不变）
        raise ValueError("路径包含 .. 已拦截: %s" % path)
    open(path, "w", encoding="utf-8").write(json.dumps(obj, ensure_ascii=False, indent=indent) + tail)


def merge(results):
    d = json.load(open(DASHBOARD, encoding="utf-8"))
    for r in results:
        if not r.get("ok"):
            log("  ✗ %s 采集失败（%s），看板该行不动" % (r["platform"], r.get("err"))); continue
        if not r.get("complete"):
            log("  ✗ %s 结果不完整，看板该行不动" % r["platform"]); continue
        fn = {"CSDN": merge_csdn, "知乎": merge_zhihu}.get(r["platform"])
        if not fn:
            continue
        problem = fn(d, r)
        if problem:
            log("  ✗", problem); continue
        log("  ✓ %s 已合入（核于 %s）" % (r["platform"], r["checked_at"][5:]))
    d["updated"] = time.strftime("%Y-%m-%dT%H:%M+08:00")
    d["updated_label"] = time.strftime("%m-%d %H:%M")
    dump_json_same_style(DASHBOARD, d)
    log("看板数据已写回 → 接着跑 tools/dashboard_check.py 和 tools/dashboard_refresh.py")


def main():
    args = sys.argv[1:]
    do_merge = "--merge" in args
    keys = [a for a in args if not a.startswith("--")] or list(SWEEPERS)
    results = []
    for k in keys:
        if k not in SWEEPERS:
            sys.exit("未知平台: %s（可用: %s）" % (k, " / ".join(SWEEPERS)))
        log("采集", k, "…")
        try:
            r = SWEEPERS[k]()
        except Exception as e:
            r = {"platform": k, "ok": False, "err": str(e)[:100]}
        log("  %s ok=%s%s" % (r["platform"], r.get("ok"),
                              "" if r.get("ok") else " — " + str(r.get("err"))))
        for a in r.get("articles", []):
            log("    %s  阅读 %-4d 赞 %d 藏 %d  %s" % (a["date"][5:16], a["reads"], a["likes"], a["favs"], a["title"][:24]))
        if r.get("platform") == "知乎" and r.get("ok"):
            log("    在架 %d  %s  创作分 %s" % (r["live"], r["counts"], r["creation_score"]))
        results.append(r)
    hist = {}
    if os.path.exists(METRICS):
        try:
            for o in json.load(open(METRICS, encoding="utf-8")).get("platforms", []):
                if o.get("ok"):
                    hist[o["platform"]] = o
        except Exception:
            pass
    for r in results:
        if r.get("ok"):
            hist[r["platform"]] = r
    os.makedirs(os.path.dirname(METRICS), exist_ok=True)
    if ".." in str(METRICS).replace("\\", "/").split("/"):  # 写路径收口：拒绝 .. 穿越
        raise ValueError("路径包含 .. 已拦截: %s" % METRICS)
    json.dump({"updated": time.strftime("%Y-%m-%dT%H:%M+08:00"), "platforms": list(hist.values())},
              open(METRICS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log("已写", os.path.relpath(METRICS, ROOT))
    if do_merge:
        merge(results)


if __name__ == "__main__":
    main()
