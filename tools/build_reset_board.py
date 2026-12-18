#!/usr/bin/env python3
"""额度重置看板（quota-reset.html）：Codex / Claude / Gemini 反重力 / Grok Bot 四家，
每家一行紧凑卡——上次官方重置（类型+日期+天数）与下次预计。数据源
data-research/quota-resets.json（人工核验口径，含来源链接），构建期计算「N 天前」
与「今天 N 家有重置」，纯静态零 JS。纯标准库。"""
import json
import re
import html
import sys
from datetime import date, datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data-research" / "quota-resets.json"
OUT = ROOT / "quota-reset.html"
BJ = timezone(timedelta(hours=8))

TPL = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://tokenmost.com/quota-reset.html">
<meta property="og:title" content="{title}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://tokenmost.com/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<style>
:root{{--bg:#0d1117;--card:#161b22;--border:#30363d;--text:#e6edf3;--muted:#8b949e;--accent:#00e5a0;--amber:#d29922}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--text);font:15px/1.7 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:720px;margin:0 auto;padding:28px 18px 60px}}
a{{color:#58a6ff}}
h1{{font-size:1.35rem;color:var(--accent);margin-bottom:2px}}
.today{{color:var(--muted);font-size:.86rem;margin-bottom:18px}}
.today b{{color:var(--text);font-size:1.05rem}}
.today .zero{{color:var(--accent)}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
@media (max-width:620px){{.grid{{grid-template-columns:1fr}}}}
.card{{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:14px 16px}}
.head{{display:flex;align-items:center;gap:10px;margin-bottom:8px}}
.chip{{width:30px;height:30px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:.95rem;color:#0d1117;flex:none}}
.name{{font-weight:700;font-size:1.02rem}}
.vendor{{color:var(--muted);font-size:.78rem}}
.badge{{margin-left:auto;font-size:.72rem;border:1px solid var(--border);color:var(--muted);border-radius:99px;padding:2px 9px;white-space:nowrap}}
.badge.reset{{border-color:var(--accent);color:var(--accent)}}
.line{{font-size:.88rem;margin:3px 0}}
.line .k{{color:var(--muted)}}
.days{{font-size:.78rem;color:var(--amber)}}
.next{{font-size:.82rem;color:var(--muted);margin-top:6px;border-top:1px dashed var(--border);padding-top:6px}}
.foot{{color:var(--muted);font-size:.78rem;margin-top:20px;border-top:1px solid var(--border);padding-top:12px}}
.foot p{{margin:4px 0}}
.back{{color:var(--muted);font-size:.85rem;display:inline-block;margin-bottom:14px}}
.src{{color:var(--muted);font-size:.75rem}}
</style></head><body>
<a class="back" href="/">← 回 tokenmost 情报流</a>
<h1>额度重置看板</h1>
<p class="today">{today_line}</p>
<div class="grid">
{cards}
</div>
<div class="foot">
<p><b>口径</b>：{caliber}</p>
<p><b>时区</b>：日期一律北京时间（UTC+8）；「N 天前」按页面生成日计算。</p>
<p><b>下次预计</b>：社区统计中位数或固定周期，均{not_official}官方承诺；不定期型无时刻表。</p>
<p class="src">来源：{sources}</p>
<p class="src">数据截至 {updated} · 核对与维护流程见 <a href="https://tokenmost.com/platform/">平台目录</a></p>
</div>
</body></html>"""


def inline_strip(data, today, zh=True):
    """首页 hero 内联迷你看板（深蓝底同款风格）；构建期算天数。"""
    L = {
        "zh": {"last": "上次", "next": "下次预计", "board": "看板", "title": "额度重置",
               "today_none": "四家均无今日重置记录", "irregular": "不定期"},
        "en": {"last": "Last reset", "next": "Next", "board": "Board", "title": "Quota resets",
               "today_none": "no resets recorded today", "irregular": "irregular"},
    }[("zh" if zh else "en")]
    cells = []
    for p in data["platforms"]:
        ev = p["last_reset"]
        d = date.fromisoformat(ev["date"])
        days = (today - d).days
        days_text = "today" if zh is False and days == 0 else ("今天" if days == 0 else "%d 天前" % days)
        if zh is False and days == 0:
            days_text = "today"
        elif days == 0:
            days_text = "今天"
        else:
            days_text = "%d 天前" % days if zh else "%dd ago" % days
        nh = p["next_hint"]["text"]
        nh_short = nh if len(nh) <= 26 else nh[:24] + "…"
        date_short = ev["date"][5:].replace("-", "/")
        cells.append(
            '<div class="rscell"><div class="rstop"><span class="chip" style="background:%s">%s</span>'
            '<b>%s</b><span class="rsdays">%s</span></div>'
            '<div class="rsmid">%s · %s</div>'
            '<div class="rsnext">%s：%s</div></div>'
            % (html.escape(p["color"]), html.escape(p["chip"]), html.escape(p["name"]),
               html.escape(days_text), html.escape(ev["type"]), date_short,
               html.escape(L["next"]), html.escape(nh_short)))
    link = '<a class="rsboard" href="quota-reset.html">%s →</a>' % L["board"]
    title = '<div class="rstitle">%s</div>' % L["title"]
    return ('<div class="reset-strip">%s<div class="rscell rscell-cta">%s%s</div></div>'
            % (title + "".join(cells), link, L["today_none"] if False else ""))


def inject_inline(path, block):
    """标记间回填（同 geo_facts 模式）；无标记则 SKIP。"""
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    if "<!--RESET-BOARD-->" not in s:
        return "SKIP（无标记）"
    new = re.sub(r"<!--RESET-BOARD-->[\s\S]*?<!--/RESET-BOARD-->",
                 lambda m: "<!--RESET-BOARD-->" + block + "<!--/RESET-BOARD-->", s, count=1)
    if new == s:
        return "unchanged"
    if ".." in str(path).replace("\\", "/").split("/"):
        raise ValueError("路径包含 .. 已拦截: %s" % path)
    p.write_text(new, encoding="utf-8")
    return "updated"


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    today = datetime.now(BJ).date()
    cards, today_count, all_sources = [], 0, []
    for p in data["platforms"]:
        ev = p["last_reset"]
        d = date.fromisoformat(ev["date"])
        days = (today - d).days
        if days == 0:
            today_count += 1
        badge = '无重置' if days else '今日重置'
        badge_cls = '' if days else ' reset'
        days_text = "今天" if days == 0 else ("%d 天前" % days)
        chip = html.escape(p["chip"])
        name = html.escape(p["name"])
        typ = html.escape(ev["type"])
        srcs = "、".join('<a href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (html.escape(u), html.escape(re.sub(r"^https?://", "", u)[:38])) for u in ev.get("sources", []))
        if srcs:
            all_sources.append(srcs)
        scope = html.escape(ev.get("scope", ""))
        note = html.escape(p.get("note_short") or "")
        note_line = ('<div class="line"><span class="k">机制：</span>%s</div>' % note) if note else ""
        cards.append(
            '<div class="card"><div class="head">'
            '<span class="chip" style="background:%s">%s</span>'
            '<span><span class="name">%s</span><br><span class="vendor">%s</span></span>'
            '<span class="badge%s">%s</span></div>'
            '<div class="line"><span class="k">上次：</span>%s（%s）</div>'
            '<div class="line days">%s · %s</div>'
            '%s'
            '<div class="next"><span class="k">下次预计：</span>%s</div>'
            '</div>'
            % (html.escape(p["color"]), chip, name, html.escape(p["vendor"]),
               badge_cls, html.escape(badge), typ, d.isoformat(),
               days_text, scope, note_line, html.escape(p["next_hint"]["text"])))
    today_line = ('今天是 %s（北京时间）。<b>%d 家</b>有官方重置记录落在今天；四家最新一次重置如下。'
                  % (today.isoformat(), today_count))
    caliber = html.escape(data.get("caliber_note", ""))
    sources_html = "；".join(all_sources) if all_sources else "—"
    title = "AI 额度重置看板：Codex / Claude / Gemini / Grok 最新重置与下次预计"
    desc = ("Codex、Claude、Gemini 反重力、Grok Bot 四家最新官方额度重置时间、类型与下次预计，"
            "北京时间口径，构建期自动计算天数。")
    out = TPL.format(title=html.escape(title), desc=html.escape(desc), today_line=today_line,
                     cards="\n".join(cards), caliber=caliber,
                     not_official="不是", sources=sources_html, updated=html.escape(data.get("updated", "")))
    OUT.write_text(out, encoding="utf-8")
    today = datetime.now(BJ).date()
    print("额度重置看板: quota-reset.html（今天 %d 家有重置，%d 卡）" % (today_count, len(cards)))
    print("index.html:", inject_inline(ROOT / "index.html", inline_strip(data, today, zh=True)))
    print("en.html:", inject_inline(ROOT / "en.html", inline_strip(data, today, zh=False)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
