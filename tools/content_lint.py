#!/usr/bin/env python3
"""爆款内容闸门 content_lint：发布前检查稿件结构（钩子/段落/加粗/植入位置/结尾/配图）。

依据 data-research/seo/viral-content-spec-v1.md。纯标准库。
用法：
  python3 tools/content_lint.py <稿件.md> [--platform zhihu|csdn|article] [--no-image-exempt]
退出码：0 通过（可带 WARN）/ 1 FAIL。CSDN 零提及为 FAIL。
"""
import argparse
import re
import sys

BRAND = re.compile(r"tokenmost", re.I)
SUMMARY_TAIL = re.compile(r"综上|总结一下|以上就是|以上就是我|总而言之|希望对你有帮助|以上就是全部")
HOOK_HINT = re.compile(r"[\d$¥€%]|我(是|自己|亲|实测|踩|用)|作为|不吹不黑|反常识|别再|其实|真相|白拿|免费送")


def visible_lines(md: str):
    """去掉 HTML 注释与 frontmatter 说明块后的正文行。"""
    out, in_comment = [], False
    for ln in md.split("\n"):
        s = ln.strip()
        if s.startswith("<!--"):
            in_comment = True
        if in_comment:
            if "-->" in s:
                in_comment = False
            continue
        if s.startswith("> 目标") or s.startswith("> 发射") or s.startswith("> 结构") or s.startswith("> 核实") or s.startswith("> 素材") or s.startswith("> 写作"):
            continue
        if s in ("---", "***", "___"):
            continue
        out.append(ln)
    return out


def lint(md: str, platform: str = "zhihu", image_exempt: bool = False):
    fails, warns = [], []
    lines = visible_lines(md)
    body = [l for l in lines if not l.startswith("# ")]  # 去标题行
    # 代码块整体占位：长脚本内部的空行不应把代码切成多段「散文墙」
    code_blocks = []
    def _keep(m):
        code_blocks.append(m.group(0))
        return f"\x00CODE{len(code_blocks) - 1}\x00"
    body_text = re.sub(r"```.*?```", _keep, "\n".join(body), flags=re.S)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body_text) if p.strip()]
    if not paras:
        return ["FAIL 空稿件"], []

    def prose_lines(p):
        """段落里算「墙」的行：代码块/表格/列表项不计（技术教程体的合法长段）。"""
        if "\x00CODE" in p:
            return 0
        n, in_code = 0, False
        for ln in p.split("\n"):
            s = ln.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code or not s or s.startswith("|") or re.match(r"^([-*]|\d+[.、])\s", s):
                continue
            n += 1
        return n

    # 1 钩子
    first = paras[0]
    first_lines = len([x for x in first.split("\n") if x.strip()])
    if first_lines > 2:
        warns.append(f"WARN 钩子弱：首段 {first_lines} 行（应 ≤2 行）")
    if not HOOK_HINT.search(first):
        warns.append("WARN 钩子弱：首句无数字/人设/反常识信号")

    # 2 段落墙
    long_p = [i for i, p in enumerate(paras) if prose_lines(p) > 5]
    if long_p:
        fails.append(f"FAIL 墙 of text：段落 {long_p[:5]} 超 5 行（应 ≤5 行+段间空行）")

    # 3 加粗
    bold = len(re.findall(r"\*\*[^*]+\*\*", md))
    if bold > 3:
        warns.append(f"WARN 加粗过密：{bold} 处（应 ≤3）")

    # 4 植入位置
    # 植入位置按「散文段」进度算（代码块占位段不计入分母，避免技术稿被代码块稀释）
    prose = [p for p in paras if "\x00CODE" not in p]
    brand_idx = [i for i, p in enumerate(prose) if BRAND.search(p)]
    if brand_idx and platform != "csdn":
        pos = (brand_idx[0] + 1) / len(prose)
        # 短稿（≤6 段）物理空间不足，放宽到 35–70%；长稿仍 40–60%
        lo, hi = (0.35, 0.70) if len(prose) <= 6 else (0.40, 0.60)
        if not (lo <= pos <= hi):
            fails.append(f"FAIL 植入位置：TokenMost 在第 {brand_idx[0]+1}/{len(prose)} 段（{pos:.0%}），应在中置区间（短稿 35–70% / 长稿 40–60%）")
        if brand_idx[-1] >= len(prose) - 1:
            fails.append("FAIL 植入位置：TokenMost 出现在末段（禁止结尾植入）")
    if platform == "csdn" and BRAND.search(md):
        fails.append("FAIL CSDN 零提及：稿件含 TokenMost/tokenmost")

    # 5 结尾陈词
    if SUMMARY_TAIL.search(paras[-1]):
        warns.append("WARN 结尾陈词：末段含「综上/总结/以上就是」——改提问或留活口")

    # 6 配图
    imgs = len(re.findall(r"!\[|<img ", md))
    if not image_exempt and imgs == 0:
        warns.append("WARN 缺证据图：0 张（每篇 2–4 张实拍截图；纯观点文加 --no-image-exempt 豁免）")
    elif imgs > 4:
        warns.append(f"WARN 图过多：{imgs} 张（应 2–4）")

    return fails, warns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--platform", default="zhihu", choices=["zhihu", "csdn", "article"])
    ap.add_argument("--no-image-exempt", action="store_true")
    a = ap.parse_args()
    md = open(a.path, encoding="utf-8").read()
    fails, warns = lint(md, a.platform, a.no_image_exempt)
    for w in warns:
        print(w)
    for f in fails:
        print(f)
    if not fails and not warns:
        print("PASS 全部通过")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
