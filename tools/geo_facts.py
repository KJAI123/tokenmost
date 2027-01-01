#!/usr/bin/env python3
"""GEO：给首页/英文页注入「AI 爬虫可读的已核验额度事实块」。

问题：首页额度列表由 JS 渲染，GPTBot/ClaudeBot/PerplexityBot 不执行 JS，读到的是空壳
（实测 2026-12-04：静态 HTML 里「七牛/天翼/亿 Token」命中 0）。
方案：从 deals.json 取已核验、当前有效、可折算的权益，生成静态 <section id="geo-facts">，
替换 index.html / en.html 里 <!--GEO-FACTS-->…<!--/GEO-FACTS--> 标记之间的内容。
每条=「平台 + 官方原值 + 前置条件/截止 + 一句规则 + 核验日期」，全部可独立引用；
折算值不进清单，只用于排序并在脚注说明口径。首页 FAQ「免费额度最大的平台」的答案与
FAQPage 结构化数据按同一份数据同步生成。
数据每天变 → 由 tools/check.py 末尾调用（每次构建自动刷新），不手改。

用法：python3 tools/geo_facts.py            # 注入/刷新
      python3 tools/geo_facts.py --dry      # 只打印
"""
import html
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from token_math import entries, free, quota, _active_days, RATES, estimates, estimate_many  # noqa: E402
from build_seo import native_value, slugify as platform_slug  # noqa: E402  与平台页同一套 slug/原值格式

N = 15
COND_LIMIT = 72
GATE_ZH = {"verify": "需实名认证", "card": "需绑定银行卡"}
GATE_KEY = {"verify": "实名", "card": "卡"}
GATE_EN = {"verify": "identity verification required", "card": "bank card required"}
PERIOD_EN = {"once": "", "daily": "/day", "weekly": "/week", "monthly": "/month"}
# 英文页平台名映射（中文组名 → 英文名；未收录的组名原样保留，如 OpenAI/Vercel 等本就是英文）
NAME_EN = {
    "七牛云": "Qiniu", "讯飞": "iFlytek Spark", "阿里云": "Alibaba Cloud", "百度": "Baidu AI Cloud",
    "国家超算互联网": "National Supercomputing Center", "硅基流动": "SiliconFlow", "智谱": "Zhipu GLM",
    "月之暗面": "Moonshot Kimi", "深度求索": "DeepSeek", "火山引擎": "Volcano Engine",
    "腾讯混元": "Tencent Hunyuan", "商汤": "SenseTime", "面壁智能": "ModelBest",
    "中国电信天翼云": "China Telecom TeleCloud", "移动云": "China Mobile Cloud",
    "华为 DevEco Code": "Huawei DevEco Code",
}
HOST = "https://tokenmost.com"
FAQ_QUESTION_ZH = "目前免费额度最大的平台有哪些？"
BOX = 'style="max-width:920px;margin:28px auto 8px;padding:0 16px"'
CARD = 'style="border:1px solid var(--border);border-radius:10px;background:var(--card);padding:12px 16px;line-height:1.75"'
NOTE = 'style="margin-top:8px;color:var(--muted);font-size:.85rem"'


def today():
    return datetime.now(timezone(timedelta(hours=8))).date()


def fmt_wan(w):
    return f"{w/10000:.2f} 亿".replace(".00 亿", " 亿") if w >= 10000 else f"{round(w)} 万"


def fmt_en(q):
    a, u = q.get("amount", 0), q.get("unit", "")
    if u == "tokens":
        n = f"{a/1e9:g}B tokens" if a >= 1e9 else f"{a/1e6:g}M tokens" if a >= 1e6 else f"{a:,} tokens"
        return n + PERIOD_EN.get(q.get("period"), "")
    if u == "CNY":
        return f"¥{a:,.0f}"
    if u == "USD":
        return f"${a:,.0f}"
    return f"{a:,} {u}"


def en_name(name):
    return NAME_EN.get(name, name)


def native_en(d):
    """英文原值串：相同 (金额/单位/周期) 的条目折叠成 N × X，避免逐条连加噪音。"""
    seen, parts = {}, []
    for q in entries(d):
        if not q.get("amount"):
            continue
        key = (q.get("amount"), q.get("unit"), q.get("period"))
        if key in seen:
            seen[key][1] += 1
        else:
            seen[key] = [fmt_en(q), 1]
            parts.append(seen[key])
    out = []
    for text, n in parts:
        out.append(f"{n} × {text}" if n > 1 else text)
    return " + ".join(out)


def brief(text, limit=COND_LIMIT):
    """取规则首句（中英文断句），过长按字数截断。"""
    s = re.sub(r"\*\*|\[|\]\(.*?\)", "", text or "").strip()
    first = re.split(r"[。；;]|\.\s", s)[0].strip().rstrip(".")
    return first if len(first) <= limit else first[:limit].rstrip("，,、 ") + "…"


def evidence(d):
    m = re.match(r"\d{4}-\d{2}-\d{2}", str(d.get("verified_at") or ""))
    return m.group(0) if m else ""


def row_of(d):
    """把一条 deals.json 记录整理成事实行；不符合「已核验免费额度」口径时返回 None。"""
    t = today()
    if d.get("verify_status") != "verified" or not free(d):
        return None
    if d.get("type") in ("info", "paid_discount") or d.get("via") == "paid":
        return None
    if not _active_days(d, t):
        return None
    total = quota(d, t)["total"]
    if not total:
        return None
    name = d.get("group") or d["provider"]
    cond, cond_en = brief(d.get("rule") or d.get("value")), brief(d.get("rule_en") or d.get("value_en"), 110)
    # 规则首句若只是重复前置标签（如「完成实名认证后…」），只保留标签
    key = GATE_KEY.get(d.get("gate"))
    if key and key in cond:
        cond, cond_en = "", ""
    return {
        "id": d["id"], "provider": name, "native": native_value(d), "native_en": native_en(d),
        "gate": d.get("gate"), "date": evidence(d), "deadline": (d.get("deadline") or "")[:10],
        "slug": platform_slug(name), "total": total, "entries": entries(d),
        "cond": cond, "cond_en": cond_en,
    }


def collect():
    deals = json.load(open(ROOT / "deals.json", encoding="utf-8"))
    rows = [r for r in (row_of(d) for d in deals) if r]
    rows.sort(key=lambda r: (-r["total"], r["id"]))
    return rows[:N]


def claimable_totals(t=None):
    """收录总量：已发布、当前有效、非云服务器/情报源类权益的 30 天窗口合计，单位 Token。

    口径（与「已核验首月参考」不同，这是全量口径）：官方标明 Token 的按原值（含 convert=False 的产品内额度）；
    CNY/USD 金额按 DS Flash 空闲价（token_math.RATES）折算为购买力参考；积分/次数类只计 token_math
    估算的免费权益高位情景（estimate_many 的 high 档，2027-01-01 老板令总量口径从保守 typical 上调）。
    free = 其中符合 free() 口径（无需付费即可领取）的部分。
    """
    t = t or today()
    deals = json.load(open(ROOT / "deals.json", encoding="utf-8"))
    est = estimate_many(deals, t)["month"]["high"] * 1e4
    total = {"all": 0.0, "free": 0.0}
    count = {"all": 0, "free": 0}
    for d in deals:
        if (d.get("published") is False or d.get("verify_status") == "expired"
                or d.get("category") in ("freecloud", "intel_source") or d.get("type") in ("info", "warning", "status")):
            continue
        days = _active_days(d, t)
        if not days:
            continue
        amount = 0.0
        for q in entries(d):
            period = q.get("period", "once")
            units = days if period == "daily" else days / 7 if period == "weekly" else 1
            if q.get("unit") == "tokens":
                amount += q["amount"] * (q.get("equivalent_factor") or 1) * units
            elif q.get("unit") in RATES:
                amount += q["amount"] / RATES[q["unit"]] * 1e6 * units
        is_free = free(d)
        if not amount and not (is_free and estimates(d, t)):
            continue
        total["all"] += amount
        count["all"] += 1
        if is_free:
            total["free"] += amount
            count["free"] += 1
    total["all"] += est
    total["free"] += est
    return {"all": total["all"], "free": total["free"], "n_all": count["all"], "n_free": count["free"]}


def fmt_total(tokens):
    return f"{tokens / 1e8:.0f} 亿 Token" if tokens >= 1e8 else fmt_wan(tokens / 1e4) + " Token"


def fmt_total_en(tokens):
    return f"{tokens / 1e9:.1f}B tokens" if tokens >= 1e9 else f"{tokens / 1e6:,.0f}M tokens"


def leaders(rows, period):
    """某周期里 token 官方原值最大的记录（并列全列）。"""
    best, hits = 0, []
    for r in rows:
        for q in r["entries"]:
            if q.get("period") == period and q.get("unit") == "tokens" and q.get("amount"):
                if q["amount"] > best:
                    best, hits = q["amount"], [r]
                elif q["amount"] == best:
                    hits.append(r)
    return best, hits


def lead(rows, t, zh):
    """先给结论的首句：日额度最大 / 一次性最大，全部由数据算出，不写死平台名。"""
    best_daily, daily = leaders(rows, "daily")
    best_once, once = leaders(rows, "once")
    if zh:
        def seg(best, hits, unit):
            gated = [r["provider"] for r in hits if r["gate"] in GATE_ZH]
            return (f"各 {fmt_wan(best/1e4)} tokens{unit}" + (f"，其中{'、'.join(gated)}需实名认证" if gated else ""))
        parts = []
        if best_daily:
            parts.append(f"按天发放的最高是{'与'.join(r['provider'] for r in daily)}（{seg(best_daily, daily, '/天')}）")
        if best_once:
            parts.append(f"一次性发放的最高是{'与'.join(r['provider'] for r in once)}（{seg(best_once, once, '')}）")
        return cjk_spacing(f"截至 {t}，本站已核验且当前有效的记录里，" + "，".join(parts) + "。")
    def seg(best, hits, unit):
        gated = [en_name(r["provider"]) for r in hits if r["gate"] in GATE_EN]
        return (f"{fmt_en({'amount': best, 'unit': 'tokens'})}{unit} each" + (f"; {gated[0]} requires identity verification" if len(gated) == 1 else f"; {' and '.join(gated)} require identity verification" if gated else ""))
    parts = []
    if best_daily:
        parts.append(f"the largest daily allowance is {' and '.join(en_name(r['provider']) for r in daily)} ({seg(best_daily, daily, '/day')})")
    if best_once:
        parts.append(f"the largest one-time grant is {' and '.join(en_name(r['provider']) for r in once)} ({seg(best_once, once, '')})")
    return f"As of {t}, among the offers TokenMost has verified as active, " + " and ".join(parts) + "."


def cjk_spacing(text):
    """中英混排：拉丁字母/数字与汉字之间补一个空格。"""
    return re.sub(r"(?<=[\u4e00-\u9fff])(?=[A-Za-z0-9¥$])|(?<=[A-Za-z0-9¥$])(?=[\u4e00-\u9fff])", " ", text)


def render(rows, zh=True):
    t = today().isoformat()
    items, lst = [], []
    for r in rows:
        url = f'./platform/{quote(r["slug"])}.html#deal-{r["id"]}'
        name = html.escape(r["provider"] if zh else en_name(r["provider"]))
        native = html.escape(r["native"] if zh else r["native_en"])
        gate = r["gate"]
        cond = html.escape(r["cond"] if zh else r["cond_en"])
        dl = f'<time datetime="{r["deadline"]}">{r["deadline"]}</time>' if r["deadline"] else ""
        ver = f'<time datetime="{r["date"]}">{r["date"]}</time>' if r["date"] else ("未知" if zh else "unknown")
        if zh:
            items.append(f'<li><a href="{url}">{name}</a>：<b>{native}</b>'
                         + (f'（{GATE_ZH[gate]}）' if gate in GATE_ZH else "")
                         + (f'，活动至 {dl}' if dl else "") + (f"。{cond}" if cond else "")
                         + f"。核验 {ver}。</li>")
        else:
            items.append(f'<li><a href="{url}">{name}</a>: <b>{native}</b>'
                         + (f' ({GATE_EN[gate]})' if gate in GATE_EN else "")
                         + (f', until {dl}' if dl else "") + (f". {cond}" if cond else "")
                         + f". Verified {ver}.</li>")
        lst.append({"@type": "ListItem", "position": len(items), "name": f'{r["provider"] if zh else en_name(r["provider"])} {r["native"] if zh else r["native_en"]}',
                    "url": f'{HOST}/platform/{quote(r["slug"])}.html#deal-{r["id"]}'})
    head = lead(rows, t, zh)
    # 收录总量（全量口径，见 claimable_totals）：单独一段，不进 FAQ 答案
    tot = claimable_totals()
    total_zh = cjk_spacing(
        f"收录总量：截至 {t}，本站收录且当前有效的 {tot['n_all']} 项权益按 30 天窗口合计约 <b>{fmt_total(tot['all'])}</b>"
        "（官方标明 Token 的按原值，含产品内额度；金额类按 DS Flash 空闲价折算为购买力参考；积分/次数类按站内估算的高位情景），"
        f"其中无需付费即可领取的约 <b>{fmt_total(tot['free'])}</b>，"
        "其余为需付费订阅的赠送额度、签到/上限类条件额度、申请制权益或付费计划自带的月度用量。")
    total_en = (
        f"Catalog total: as of {t}, the {tot['n_all']} offers listed as active add up to about <b>{fmt_total_en(tot['all'])}</b> "
        "over a 30-day window (token amounts at face value, in-product quotas included; cash amounts converted at DS Flash idle prices "
        "as a purchasing-power reference; credits and request counts at the high scenario of TokenMost's own estimates). "
        f"About <b>{fmt_total_en(tot['free'])}</b> of that can be claimed without paying; "
        "the rest is subscription-linked bonuses, conditional or capped allowances, application-based programs or usage bundled with paid plans.")
    TOTAL_P = 'style="margin-top:10px"'
    ol = f'<ol style="padding-left:1.4em">{" ".join(items)}</ol>'
    fold_css = ('<style>#geo-facts summary{cursor:pointer;list-style:none}#geo-facts summary::-webkit-details-marker{display:none}'
                '#geo-facts details[open] [data-fold="closed"]{display:none}#geo-facts details:not([open]) [data-fold="open"]{display:none}</style>')
    if zh:
        block = (f'<section id="geo-facts" aria-label="已核验免费额度摘要" {BOX}><div {CARD}>{fold_css}'
                 '<details><summary style="font-weight:800">'
                 '<h2 style="font-size:1.15rem;font-weight:800;display:inline;margin:0">现在哪些 AI 平台在送免费 token，各送多少？</h2>'
                 '<span data-fold="closed" style="font-size:.85rem;font-weight:600;color:var(--muted)">（点击展开）</span>'
                 '<span data-fold="open" style="font-size:.85rem;font-weight:600;color:var(--muted)">（点击收起）</span>'
                 '</summary>'
                 f'<p style="margin-top:10px">{head}下面按首月可领参考总量从高到低列出全部 {len(rows)} 项，数值均为平台官方原值：</p>{ol}'
                 f'<p {TOTAL_P}>{total_zh}</p>'
                 f'<p {NOTE}>口径：以上为官方原值，每条附核验日期，带截止日的活动权益已注明。TokenMost 另按统一口径计算「首月参考」'
                 '（一次性 + 有效期内日额度×天数 + 月额度，金额折 DS Flash 购买力），该值仅用于排序，不是平台公布的额度。'
                 '领取条件与适用模型见 <a href="./free-llm-api-summary.html">月度额度汇总</a>、<a href="./free-ai-api.html">免费 API 额度对比</a>、'
                 '<a href="./platform/">平台目录</a> 与 <a href="./guides/">领取攻略</a>。</p></details></div></section>')
        faq = head + f"逐项数值、领取条件与核验日期见上方清单（{t} 更新）。"
    else:
        try:
            all_deals = json.load(open(ROOT / "deals.json", encoding="utf-8"))
            listed = [d for d in all_deals
                      if d.get("published", True) and d.get("verify_status") != "expired"
                      and d.get("category") != "intel_source" and d.get("type") != "warning"]
            n_ok = sum(d.get("verify_status") == "verified" for d in listed)
            dataset = (f" The public catalog lists {len(listed)} offers as of {t}. "
                       f"Of these, {n_ok} are marked verified. See each offer for its terms and review date.")
        except Exception:
            dataset = ""
        block = (f'<section id="geo-facts" aria-label="Verified free quota summary" {BOX}><div {CARD}>{fold_css}'
                 '<details><summary style="font-weight:800">'
                 '<h2 style="font-size:1.15rem;font-weight:800;display:inline;margin:0">Which AI platforms give free tokens right now, and how much?</h2>'
                 '<span data-fold="closed" style="font-size:.85rem;font-weight:600;color:var(--muted)"> (tap to expand)</span>'
                 '<span data-fold="open" style="font-size:.85rem;font-weight:600;color:var(--muted)"> (tap to collapse)</span>'
                 '</summary>'
                 f"<p style=\"margin-top:10px\">{head} The {len(rows)} verified offers below are sorted by first-month reference volume; "
                 "every amount is the provider's own published value:</p>" + ol +
                 f'<p {TOTAL_P}>{total_en}</p>' +
                 f'<p {NOTE}>Amounts above are native provider values, each with its verification date.{dataset} TokenMost separately '
                 'computes a first-month reference (one-time + daily x active days + monthly) used only for ordering; '
                 'it is not a provider-published quota. See the <a href="./free-ai-api.html">free API comparison</a> '
                 'and <a href="./platform/">platform directory</a>, or the <a href="./free-llm-api-summary-en.html">monthly summary (English)</a>.</p></details></div></section>')
        faq = head + f" Full list with conditions and verification dates above (updated {t})."
    # ItemList 只复述可见清单（名称+链接），不新增可见内容之外的事实
    jd = json.dumps({"@context": "https://schema.org", "@type": "ItemList",
                     "name": "已核验免费额度摘要" if zh else "Verified free quota summary",
                     "itemListElement": lst}, ensure_ascii=False)
    return {"block": block + '\n<script type="application/ld+json">' + jd + "</script>", "faq": faq}


def patch_faq_json(s, question, answer):
    m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?\})</script>', s)
    if not m:
        return s
    try:
        obj = json.loads(m.group(1))
    except ValueError:
        return s
    hit = False
    for e in obj.get("mainEntity", []):
        if e.get("name") == question:
            e["acceptedAnswer"]["text"] = answer
            hit = True
    return s[:m.start(1)] + json.dumps(obj, ensure_ascii=False) + s[m.end(1):] if hit else s


def inject(path, data, zh=True):
    s = open(path, encoding="utf-8").read()
    tag = "<!--GEO-FACTS-->"
    if tag not in s:
        return "SKIP（无标记）"
    new = re.sub(r"<!--GEO-FACTS-->[\s\S]*?<!--/GEO-FACTS-->", lambda m: tag + data["block"] + "<!--/GEO-FACTS-->", s, count=1)
    # 首页 FAQ 那条「额度最大」的可见答案与 FAQPage 结构化数据同步为同一份数据
    new, n_p = re.subn(r'(<summary style="font-weight:700;cursor:pointer">' + re.escape(FAQ_QUESTION_ZH)
                       + r'</summary>\s*<p style="margin-top:8px;color:var\(--muted\);font-size:\.9rem">)[^<]*(</p>)',
                       lambda m: m.group(1) + data["faq"] + m.group(2), new, count=1)
    new = patch_faq_json(new, FAQ_QUESTION_ZH, data["faq"])
    if new == s:
        return "unchanged"
    if ".." in str(path).replace("\\", "/").split("/"):  # 写路径收口：拒绝 .. 穿越
        raise ValueError("路径包含 .. 已拦截: %s" % path)
    open(path, "w", encoding="utf-8").write(new)
    return f"updated（可见 FAQ 答案{'已' if n_p else '未'}同步）"


def main():
    rows = collect()
    if "--dry" in sys.argv:
        zh = render(rows, True)
        print(re.sub(r"<[^>]+>", "", zh["block"]).replace("\n", ""))
        print(); print("FAQ:", zh["faq"]); print(); print(f"{len(rows)} rows")
        tot = claimable_totals()
        print(f"totals: all {tot['all'] / 1e8:.2f} 亿 ({tot['n_all']} 项) | free {tot['free'] / 1e8:.2f} 亿 ({tot['n_free']} 项)"); return
    print("index.html:", inject(ROOT / "index.html", render(rows, True), True))
    print("en.html:", inject(ROOT / "en.html", render(rows, False), False))
    print(f"{len(rows)} 条已核验额度")


if __name__ == "__main__":
    main()
