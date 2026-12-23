#!/usr/bin/env python3
"""每日核验规则（纯函数，零 token）：一条记录 + 官方页正文 → 通过 / 不通过 / 判不了。

两种证据，按精度从高到低：
  quote   人工复核时写进 deals.json 的 evidence[].quote（官方页原文句）。这句还在页面上就算通过；
          句子消失、或句子旁边出现「已结束 / 已下线」类字样才算不通过（降级前要连续两次观测，见 sync.py）。
          带 via:"browser" 的句子是浏览器渲染后才看得到的，静态抓取对不上只算判不了。
  anchors 没有原文句时退而求其次：value 里的数字 + token_quota 的额度当锚点。结构化额度必须全部命中、
          总覆盖率 ≥ 阈值、且锚点附近没有结束类字样才算通过。一位数到处都是，不当锚点。
正文短于 MIN_TEXT 视为 JS 壳页 → 判不了（壳页哈希再稳也证明不了规则还在）。

判不了 ≠ 不通过：壳页、403、超时都不动条目状态，只在复核队列里提醒人工 / 浏览器复看。"""
import html as htmlmod
import re

MIN_TEXT = 300
THRESHOLD = 0.8
WINDOW = 60
# 只收「活动/权益本身结束了」的明确字样；「停止新购」「报名截止 + 未来日期」这类针对某一档或尚未发生的表述不收，
# 否则相邻行的字样会把好条目误判成不通过。
END_PATTERNS = [
    r"已结束", r"已下线", r"已停止", r"已失效", r"已过期", r"暂停发放", r"不再发放", r"已售罄", r"名额已满",
    r"\bhas ended\b", r"\bhave ended\b", r"\bhas expired\b", r"\bhave expired\b", r"\bno longer (?:available|offered|offering)\b",
    r"\bdiscontinued\b", r"\bretired on\b", r"\bsold out\b", r"\bended on\b",
]
END_RE = re.compile("|".join(END_PATTERNS), re.I)


def norm(s: str) -> str:
    """比对用归一化：千分位、弯引号、全角货币符、空白。
    先压空白再并数字组：整页文本里相邻两个数之间往往是多个空白（表格单元格），引句里是单个空格，
    顺序反了会出现「引句并掉了、页面没并」的不一致（12-12 讯飞、Copilot 两页因此误判不通过）。"""
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("＄", "$"), ("￥", "¥")):
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"(?<=\d)[,\s](?=\d{3}(?!\d))", "", s)


def page_text(raw: str) -> str:
    """HTML → 可见正文（剥 script/style/注释/标签，解实体，压空白）。"""
    s = re.sub(r"(?is)<(script|style|noscript|template)\b.*?</\1>", " ", raw)
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = htmlmod.unescape(s)
    return norm(re.sub(r"[\u00a0\u200b\u3000]", " ", s))


def amount_variants(amount):
    """结构化额度的多种页面写法：100000000 → 100000000 / 100,000,000 / 1亿 / 1 亿"""
    out = set()
    try:
        a = float(amount)
    except (TypeError, ValueError):
        return out
    if a == int(a):
        a = int(a)
        out.add(str(a))
        out.add("{:,}".format(a))
        if a >= 10000 and a % 10000 == 0:
            out.update(("%d万" % (a // 10000), "%d 万" % (a // 10000)))
        if a >= 100000000 and a % 100000000 == 0:
            out.update(("%d亿" % (a // 100000000), "%d 亿" % (a // 100000000)))
    else:
        out.add(str(a))
    return {x for x in out if len(x.replace(".", "").replace(",", "")) >= 2 or "." in x}


def anchors_of(deal):
    """[(锚点原文, 变体集合, 是否结构化额度)]"""
    out = []
    value = re.sub(r"[*`]", "", str(deal.get("value") or ""))
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)*", value):
        raw = m.group(0)
        digits = raw.replace(",", "")
        if len(digits) < 2 and "." not in digits:
            continue
        variants = {raw, digits}
        if digits.isdigit() and len(digits) >= 4:
            variants.add("{:,}".format(int(digits)))
        out.append((raw, variants, False))
    for q in deal.get("token_quota") or []:
        if isinstance(q, dict) and q.get("amount") is not None:
            v = amount_variants(q["amount"])
            if v:
                out.append(("%s %s" % (q["amount"], q.get("unit") or ""), v, True))
    return out


def ended_nearby(text: str, pos: int, length: int) -> str:
    m = END_RE.search(text, max(0, pos - WINDOW), min(len(text), pos + length + WINDOW))
    return m.group(0) if m else ""


def check_quote(evidence, text: str):
    """同一页面上的原文证据句。evidence：[{quote, via?}]。返回 (pass / fail / unknown, 说明)。
    via="browser" 的句子是浏览器渲染后才看得到的：静态抓取对不上只算判不了，不能据此降级。"""
    items = [e for e in evidence if e.get("quote")]
    if not items:
        return "unknown", "没有原文证据句"
    if len(text) < MIN_TEXT:
        return "unknown", "正文仅 %d 字（JS 壳页）" % len(text)
    missing = [e for e in items if norm(e["quote"]) not in text]
    static_missing = [e for e in missing if e.get("via") != "browser"]
    if static_missing:
        return "fail", "原文证据句未在源页出现：「%s」" % static_missing[0]["quote"][:60]
    if missing:
        return "unknown", "证据句要浏览器渲染才看得到（静态抓取对不上）"
    for e in items:
        q = norm(e["quote"])
        word = ended_nearby(text, text.find(q), len(q))
        if word:
            return "fail", "证据句旁出现结束类字样「%s」" % word
    return "pass", "原文证据句 %d 句均在" % len(items)


def check_anchors(deal, text: str, threshold: float = THRESHOLD):
    """返回 (pass / fail / unknown, 说明)。没有可用锚点或正文太短 → unknown。"""
    if len(text) < MIN_TEXT:
        return "unknown", "正文仅 %d 字（JS 壳页）" % len(text)
    anchors = anchors_of(deal)
    if not anchors:
        return "unknown", "条目没有可用数字锚点"
    hit = [(raw, v) for raw, v, _ in anchors if any(x in text for x in v)]
    lost_fixed = [raw for raw, v, fixed in anchors if fixed and not any(x in text for x in v)]
    coverage = len(hit) / len(anchors)
    if lost_fixed or coverage < threshold:
        miss = [raw for raw, v, _ in anchors if not any(x in text for x in v)]
        return "fail", "锚点未命中 %d/%d（%s）" % (len(anchors) - len(hit), len(anchors), "、".join(miss[:5]))
    for raw, v in hit:
        pos = min(text.find(x) for x in v if x in text)
        word = ended_nearby(text, pos, len(raw))
        if word:
            return "fail", "锚点「%s」旁出现结束类字样「%s」" % (raw, word)
    return "pass", "锚点 %d/%d 命中" % (len(hit), len(anchors))


def check_deal(deal, texts):
    """texts：[(url, 正文或 None)]，按优先级排好。返回 {verdict, how, url, detail}。
    有原文证据句时只认证据句所在的页；没有才逐页试锚点。"""
    pages = dict(texts)
    evidence = [e for e in (deal.get("evidence") or []) if isinstance(e, dict) and e.get("quote") and e.get("url")]
    if evidence:
        failed, reasons = None, []
        for url in dict.fromkeys(e["url"] for e in evidence):
            text = pages.get(url)
            if text is None:
                reasons.append("证据页抓不到")
                continue
            verdict, detail = check_quote([e for e in evidence if e["url"] == url], text)
            if verdict == "pass":
                return {"verdict": "pass", "how": "quote", "url": url, "detail": detail}
            if verdict == "fail" and not failed:
                failed = (url, detail)
            if verdict == "unknown":
                reasons.append("证据页%s" % detail if "壳页" in detail else detail)
        if failed:
            return {"verdict": "fail", "how": "quote", "url": failed[0], "detail": failed[1]}
        return {"verdict": "unknown", "how": "quote", "url": evidence[0]["url"], "detail": reasons[0] if reasons else "没有原文证据句"}
    reasons, fetched = [], 0
    for url, text in texts:
        if text is None:
            continue
        fetched += 1
        verdict, detail = check_anchors(deal, text)
        if verdict == "pass":
            return {"verdict": "pass", "how": "anchors", "url": url, "detail": detail}
        reasons.append("%s：%s" % (url, detail))
    if not fetched:
        return {"verdict": "unknown", "how": "anchors", "url": texts[0][0] if texts else "", "detail": "源页都抓不到"}
    # 有壳页也有实页时，壳页的「判不了」不该盖过实页的「不通过」
    solid = [r for r in reasons if "JS 壳页" not in r and "没有可用数字锚点" not in r]
    if solid:
        return {"verdict": "fail", "how": "anchors", "url": texts[0][0], "detail": solid[0]}
    return {"verdict": "unknown", "how": "anchors", "url": texts[0][0], "detail": reasons[0]}
