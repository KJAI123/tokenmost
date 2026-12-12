#!/usr/bin/env python3
"""guides/*.md → guides/<id>.html（站内深色样式攻略页）+ guides/index.json 清单。
被 check.py 末尾调用；pages.yml 需复制 guides/ 目录。纯标准库。"""
import json
import re
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GDIR = ROOT / "guides"
OUT = GDIR
DESC = re.compile(r"^<!--\s*desc:\s*(.+?)\s*-->\s*\n", re.S)
FAQ = re.compile(r"^<!--\s*faq:\s*(.+?)\s*-->\s*\n", re.S)   # 格式：Q1:::A1 ||| Q2:::A2 → FAQPage JSON-LD（可见正文须有同样问答）

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{title} — {suffix}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title} — {suffix}">
<meta property="og:type" content="article">
<meta property="og:image" content="https://tokenmost.com/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://tokenmost.com/og-image.png">
<link rel="canonical" href="https://tokenmost.com/guides/{gid}.html">
<link rel="alternate" type="text/markdown" href="https://tokenmost.com/guides/{gid}.md">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://tokenmost.com/guides/{gid}.html">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Article","headline":"{title}","description":"{desc}","url":"https://tokenmost.com/guides/{gid}.html","inLanguage":"{lang}","publisher":{{"@type":"Organization","name":"tokenmost.com","url":"https://tokenmost.com/"}}}}
</script>{ld_faq}
<style>
:root{{--bg:#0d1117;--card:#161b22;--border:#30363d;--text:#e6edf3;--muted:#8b949e;--accent:#00e5a0;--amber:#d29922;--red:#f85149}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--bg);color:var(--text);font:15px/1.75 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:760px;margin:0 auto;padding:28px 18px 80px}}
a{{color:#58a6ff}}
h1{{font-size:1.5rem;color:var(--accent);margin-bottom:6px}}
.meta{{color:var(--muted);font-size:.8rem;margin-bottom:18px;padding-bottom:12px;border-bottom:1px solid var(--border)}}
h2{{font-size:1.1rem;margin:22px 0 8px;color:var(--accent)}}
h3{{font-size:.98rem;margin:16px 0 6px}}
ol,ul{{padding-left:22px;margin:8px 0}}
li{{margin:5px 0}}
code{{background:#0a0e14;border:1px solid var(--border);border-radius:5px;padding:1px 6px;font-size:.85em;font-family:monospace;color:#c9d1d9;word-break:break-all}}
pre{{background:#0a0e14;border:1px solid var(--border);border-radius:9px;padding:12px;overflow-x:auto;margin:10px 0}}
pre code{{border:none;padding:0}}
.warn{{background:rgba(248,81,73,.08);border:1px solid var(--red);border-radius:9px;padding:10px 14px;margin:12px 0;font-size:.9rem}}
.tip{{background:rgba(0,229,160,.06);border:1px solid var(--accent);border-radius:9px;padding:10px 14px;margin:12px 0;font-size:.9rem}}
table{{border-collapse:collapse;width:100%;margin:10px 0;font-size:.86rem}}
th,td{{border:1px solid var(--border);padding:6px 10px;text-align:left}}
th{{background:var(--card)}}
.back{{display:inline-block;margin-bottom:16px;color:var(--muted);font-size:.85rem}}
.src{{color:var(--muted);font-size:.78rem;margin-top:26px;padding-top:12px;border-top:1px solid var(--border)}}
</style><script defer src="../assets/engagement.js"></script></head><body data-surface="guide">
<a class="back" href="{home_path}">{home_label}</a>
{body}
<footer class="src"><a href="{guides_path}">{guides_label}</a> · <a href="../free-ai-api.html">{compare_label}</a> · <a href="{summary_path}">{summary_label}</a> · <a href="../platform/">{platforms_label}</a> · <a href="../verified.xml">{rss_label}</a> · <button type="button" data-share-page hidden>{share_label}</button> <span role="status" data-share-status></span></footer>
</body></html>"""


NAVIGATION = {
    "en": {
        "home_path": "../en.html",
        "home_label": "← Back to TokenMost",
        "guides_label": "English API guides",
        "guides_path": "../en.html#api-guides",
        "compare_label": "Compare free APIs",
        "summary_path": "../free-llm-api-summary-en.html",
        "summary_label": "Quota tables",
        "platforms_label": "Platform directory",
        "rss_label": "Subscribe to verified offers",
        "share_label": "Share this guide",
    },
    "zh-CN": {
        "home_path": "../",
        "home_label": "← 回 tokenmost 情报流",
        "guides_label": "全部领取攻略",
        "guides_path": "../guides/",
        "compare_label": "免费 API 对比",
        "summary_path": "../free-llm-api-summary.html",
        "summary_label": "月度汇总",
        "platforms_label": "平台目录",
        "rss_label": "订阅已核验权益",
        "share_label": "分享本页",
    },
}


def _cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def _row(cells, tag):
    return "<tr>" + "".join("<%s>%s</%s>" % (tag, c, tag) for c in cells) + "</tr>"


def md2html(md: str) -> str:
    lines = md.split("\n")
    out, in_code, code_buf = [], False, []
    i = 0
    while i < len(lines):
        ln = lines[i]
        i += 1
        if ln.strip().startswith("```"):
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                code_buf = []
            in_code = not in_code
            continue
        if in_code:
            code_buf.append(ln)
            continue
        s = ln.rstrip()
        # 警示/提示块
        if s.startswith("⚠️"):
            out.append('<div class="warn">' + s + "</div>")
            continue
        if s.startswith("💡"):
            out.append('<div class="tip">' + s + "</div>")
            continue
        # 表格：表头行 + 分隔行 + 数据行 → 真 tr/th/td（缺分隔行的竖线文本不当表格）
        if s.startswith("|") and i < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i].strip()):
            rows = [_cells(s)]
            i += 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            out.append("<table><thead>%s</thead><tbody>%s</tbody></table>" % (
                _row(rows[0], "th"), "".join(_row(r, "td") for r in rows[1:])))
            continue
        if s.startswith("### "):
            out.append("<h3>" + s[4:] + "</h3>")
        elif s.startswith("## "):
            out.append("<h2>" + s[3:] + "</h2>")
        elif s.startswith("# "):
            out.append("<h1>" + s[2:] + "</h1>")
        elif re.match(r"^\d+\. ", s):
            n, rest = s.split(". ", 1)
            out.append(f"<ol start='{n}' style='margin:0;padding-left:22px'><li>{rest}</li></ol>")
        elif s.startswith("- "):
            out.append("<ul style='margin:0;padding-left:22px'><li>" + s[2:] + "</li></ul>")
        elif not s:
            out.append("")
        else:
            out.append("<p>" + s + "</p>")
    # 行内 code / 加粗 / 链接
    text = "\n".join(out)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)

    def _link(m):
        # 站内链接要传权重（不加 nofollow）：网页同页打开，文件（证据 JSON 等）仍新开；外链才 nofollow 新开
        if re.match(r"https?://(www\.)?tokenmost\.com/", m.group(2)):
            same_tab = re.search(r"(\.html?|/)(\?|#|$)", m.group(2))
            return '<a href="%s"%s>%s</a>' % (m.group(2), "" if same_tab else ' target="_blank"', m.group(1))
        return '<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (m.group(2), m.group(1))

    text = re.sub(r"\[([^\]]+)\]\((https?[^)]+)\)", _link, text)
    # Directory-relative links keep the GitHub Pages repository prefix.
    text = re.sub(
        r"\[([^\]]+)\]\(((?:\.\./|\./)[^)]+)\)",
        lambda match: '<a href="%s">%s</a>' % (html.escape(match.group(2), quote=True), match.group(1)),
        text,
    )
    return text


def main():
    if not GDIR.exists():
        print("guides/ 不存在，跳过")
        return
    index = []
    for f in sorted(GDIR.glob("*.md")):
        md = f.read_text(encoding="utf-8")
        explicit = DESC.match(md)                 # 首行 HTML 注释里的 desc: 作为页面描述，不进正文
        if explicit:
            md = md[explicit.end():]
        faqm = FAQ.match(md)                      # 首行 faq: 注释 → FAQPage JSON-LD
        ld_faq = ""
        if faqm:
            md = md[faqm.end():]
            qa = []
            for pair in faqm.group(1).split("|||"):
                if ":::" in pair:
                    q, a = pair.split(":::", 1)
                    qa.append({"q": q.strip(), "a": a.strip()})
            if qa:
                ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                                 "mainEntity": [{"@type": "Question", "name": x["q"],
                                                 "acceptedAnswer": {"@type": "Answer", "text": x["a"]}} for x in qa]},
                                ensure_ascii=False).replace("<", r"\u003c")
                ld_faq = '\n<script type="application/ld+json">' + ld + "</script>"
        title = md.split("\n")[0].lstrip("# ").strip() if md.startswith("#") else f.stem
        body = md2html(md)
        desc = explicit.group(1).strip() if explicit else ""
        m = None if explicit else re.search(r"\n(?!#|\n)([^\n]{20,90})", md)
        if m:
            desc = re.sub(r"[⚠️💡#*`>|]", "", m.group(1)).strip()[:80]
        en = len(re.findall(r"[\u4e00-\u9fff]", md)) < 20   # 正文几乎没有汉字 = 英文攻略
        lang = "en" if en else "zh-CN"
        (OUT / (f.stem + ".html")).write_text(
            TEMPLATE.format(title=html.escape(title), body=body,
                            desc=html.escape(desc, quote=True), gid=f.stem, lang=lang,
                            suffix="TokenMost Guides" if en else "tokenmost 攻略",
                            ld_faq=ld_faq,
                            **NAVIGATION[lang]), encoding="utf-8")
        index.append({"id": f.stem, "title": title, "desc": desc})
        print(f"  {f.stem}.html ← {title[:40]}")
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"guides: {len(index)} 篇已构建")


if __name__ == "__main__":
    main()
