#!/usr/bin/env python3
"""证据图卡生成器（爆款规范 v1 第五节）：从 deals.json 真实已核验额度渲染 HTML → 无头 Chrome 截图。

不造假截图：卡片内容=站内已核验条目原值（额度/周期/核验日期/截止），底部水印标来源与生成日期。
用法：
  python3 tools/evidence_card.py --ids teleai-xing41-preview-1b,xfyun-spark-x26-nov17 --title "10 亿级一次性活动（核到 12-03）" --out assets/covers/evidence/
  python3 tools/evidence_card.py --list-keyword zhipu        # 查可用 deal id
输出：1280×720 PNG（横版，知乎/头条/百家正文内嵌）；--portrait 出 1080×1350
"""
import argparse
import html
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEALS = ROOT / "deals.json"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def load():
    return json.load(open(DEALS, encoding="utf-8"))


def fmt_amount(q):
    a = q.get("amount", 0)
    u = q.get("unit", "")
    if u == "tokens":
        if a >= 1e8:
            v = a / 1e8
            return f"{v:.2f}".rstrip("0").rstrip(".") + " 亿 Token"
        return f"{a/1e4:,.0f} 万 Token"
    if u in ("CNY", "USD"):
        return ("¥" if u == "CNY" else "$") + f"{a:,.0f}"
    return f"{a:,} " + {"requests": "次", "credits": "积分", "points": "算力", "hours": "小时"}.get(u, u)
PERIOD = {"once": "一次性", "daily": "每天", "weekly": "每周", "monthly": "每月"}


def card_html(title, rows, source, date, portrait=False):
    w, h = (1080, 1350) if portrait else (1280, 720)
    items = "".join(
        f'<div class="row"><div class="rk">{i+1}</div><div class="main"><div class="nm">{html.escape(r["name"])}</div>'
        f'<div class="rule">{html.escape(r["rule"])}</div></div>'
        f'<div class="val"><b>{html.escape(r["quota"])}</b><span>{html.escape(r["period"])} · 核验 {html.escape(r["date"])}</span></div></div>'
        for i, r in enumerate(rows[:5]))
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{w}px;height:{h}px;font-family:"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
background:linear-gradient(135deg,#0f172a 0%,#1e293b 100%);color:#e2e8f0;padding:56px 64px;position:relative;overflow:hidden}}
body::after{{content:"";position:absolute;right:-120px;top:-120px;width:420px;height:420px;border-radius:50%;
background:radial-gradient(circle,rgba(0,229,160,.18),transparent 70%)}}
.kicker{{font-size:22px;color:#00e5a0;letter-spacing:4px;font-weight:600;margin-bottom:14px}}
h1{{font-size:{46 if portrait else 52}px;line-height:1.25;font-weight:700;margin-bottom:34px;max-width:{w-200}px}}
.row{{display:flex;align-items:center;gap:22px;padding:20px 0;border-bottom:1px solid rgba(148,163,184,.18)}}
.rk{{width:44px;height:44px;border-radius:12px;background:rgba(0,229,160,.14);color:#00e5a0;font-weight:700;font-size:22px;
display:flex;align-items:center;justify-content:center;flex:none}}
.main{{flex:1;min-width:0}} .nm{{font-size:28px;font-weight:600;color:#fff;margin-bottom:4px}}
.rule{{font-size:19px;color:#94a3b8;line-height:1.4;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}}
.val{{text-align:right;flex:none;width:{330 if portrait else 290}px}} .val b{{display:block;font-size:30px;color:#00e5a0;white-space:nowrap}}
.val span{{display:block;font-size:16px;color:#64748b;white-space:nowrap}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;font-size:17px;color:#64748b;display:flex;justify-content:space-between}}
.foot b{{color:#94a3b8}}
</style></head><body>
<div class="kicker">额度证据卡 · 已核验</div><h1>{html.escape(title)}</h1>{items}
<div class="foot"><span>来源：<b>{html.escape(source)}</b> · 每条带核验日期，过期自动下架</span><span>生成 {html.escape(date)}</span></div>
</body></html>"""


def shoot(html_text, out_png, portrait):
    w, h = (1080, 1350) if portrait else (1280, 720)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html_text)
        tmp = f.name
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                        "--force-device-scale-factor=1", "--default-background-color=00000000",
                        f"--screenshot={out_png}", "file://" + tmp], check=True, capture_output=True, timeout=40)
    finally:
        os.unlink(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", help="逗号分隔的 deal id")
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", default=str(ROOT / "assets/covers/evidence"))
    ap.add_argument("--name", default="")
    ap.add_argument("--portrait", action="store_true")
    ap.add_argument("--list-keyword", help="按关键词列可用 deal（provider/id/free_models）")
    a = ap.parse_args()
    deals = load()
    if a.list_keyword:
        kw = a.list_keyword.lower()
        for d in deals:
            if kw in d["id"].lower() or kw in (d.get("provider") or "").lower():
                q = (d.get("token_quota") or [{}])[0]
                print(f"{d['id']:44} {d.get('verify_status','?'):9} {fmt_amount(q) if q else '-':16} {PERIOD.get(q.get('period',''),'')}  {(d.get('value') or '')[:40]}")
        return
    rows = []
    for did in [x.strip() for x in a.ids.split(",") if x.strip()]:
        d = next((x for x in deals if x["id"] == did), None)
        if not d:
            sys.exit(f"未找到 deal: {did}")
        qs = [q for q in d.get("token_quota") or [] if q.get("amount")]
        if not qs:
            sys.exit(f"{did} 无结构化额度，不适合做证据卡")
        q = qs[0]
        rows.append({"name": d.get("provider") or did, "quota": fmt_amount(q),
                     "period": PERIOD.get(q.get("period", ""), ""), "date": (d.get("verified_at") or "")[:10],
                     "rule": (d.get("rule") or d.get("value") or "")[:60]})
    outdir = Path(a.out); outdir.mkdir(parents=True, exist_ok=True)
    name = a.name or ("card-" + time.strftime("%Y%m%d-%H%M%S"))
    out = outdir / f"{name}.png"
    shoot(card_html(a.title, rows, "tokenmost.com 已核验库", time.strftime("%Y-%m-%d"), a.portrait), str(out), a.portrait)
    print(f"生成 {out}（{out.stat().st_size} B）· {len(rows)} 条")


if __name__ == "__main__":
    main()
