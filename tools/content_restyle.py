#!/usr/bin/env python3
"""按 viral-content-spec-v1 重排存量稿件（安全版）：
①植入条中置：只在「编号清单块结束」的分隔点插入，并重排序号保持连续
②加粗收敛 ≤3（逐段保留首处，再按总数裁）
③>5 行长段按句号拆分
**不动**：无植入且加粗 ≤3 且无长段的稿（不产生无意义 diff）。
用法：python3 tools/content_restyle.py <目录或文件> [--dry]
"""
import re
import sys
from pathlib import Path

BRAND = re.compile(r"tokenmost", re.I)
NUM = re.compile(r"^(\d+)[、.]\s*")
META = ("#", ">", "<!--", "-->", "素材", "写作", "结构", "核实", "---", "目标")


def split(md):
    lines = md.split("\n")
    i = 0
    in_c = False
    while i < len(lines):
        s = lines[i].strip()
        if in_c:
            if "-->" in s:
                in_c = False
            i += 1
            continue
        if s.startswith("<!--"):
            in_c = True
            i += 1
            continue
        if s.startswith(META) or not s:
            i += 1
            continue
        break
    head = lines[:i]
    body = "\n".join(lines[i:])
    # 保护代码块/表格：各自整体成段，不参与拆分与重排
    blocks = []
    def _keep(m):
        blocks.append(m.group(0))
        return f"\x00BLOCK{len(blocks)-1}\x00"
    body = re.sub(r"```.*?```", _keep, body, flags=re.S)
    body = re.sub(r"(?:^\|.*\|\s*$\n?)+", _keep, body, flags=re.M)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    return head, paras, blocks


def join(head, paras):
    return "\n".join(head) + "\n" + "\n\n".join(paras) + "\n"


def renumber(paras):
    """全篇编号重排为 1..n（只动 'N、' 开头的段）。"""
    k = 0
    out = []
    for p in paras:
        if "\x00BLOCK" in p:
            out.append(p)
            continue
        if NUM.match(p):
            k += 1
            p = NUM.sub(f"{k}、", p, count=1)
        out.append(p)
    return out


def move_implant(paras):
    idx = [i for i, p in enumerate(paras) if BRAND.search(p)]
    if not idx:
        return paras, False
    n = len(paras)
    bi = idx[0]
    # 已在 40–60% 且非末段 → 不动
    pos = (bi + 1) / n
    if 0.40 <= pos <= 0.60 and bi < n - 1:
        return paras, False
    bpara = paras.pop(bi)
    # 找植入条原属的编号（它自己编号是多少），目标是「清单块结束」的分隔点：
    # 从头扫描，遇到「非编号段」且此前至少出现过 ≥2 个编号段 → 分隔点
    target, seen = None, 0
    for i, p in enumerate(paras):
        if NUM.match(p):
            seen += 1
        elif seen >= 2 and not BRAND.search(p):
            target = i
            break
    # 分隔点进度须落在 35–65%，否则退化为「第 2 个编号段之后」（早中置）
    if target is None or not (0.35 <= target / len(paras) <= 0.65):
        cnt, target = 0, None
        for i, p in enumerate(paras):
            if NUM.match(p):
                cnt += 1
                if cnt == 2:
                    target = i + 1
                    break
    if target is None:
        target = min(2, len(paras))
    paras.insert(target, bpara)
    return renumber(paras), True


def slim(paras):
    out = []
    for p in paras:
        if "\x00BLOCK" in p:
            out.append(p)
            continue
        ms = list(re.finditer(r"\*\*([^*]+)\*\*", p))
        for m in ms[1:]:
            p = p.replace(m.group(0), m.group(1), 1)
        out.append(p)
    total = sum(len(re.findall(r"\*\*[^*]+\*\*", p)) for p in out)
    for i in range(len(out)):
        while total > 3 and "**" in out[i]:
            m = re.search(r"\*\*([^*]+)\*\*", out[i])
            out[i] = out[i].replace(m.group(0), m.group(1), 1)
            total -= 1
    return out


def split_long(paras):
    final = []
    for p in paras:
        if "\x00BLOCK" in p:
            final.append(p)
            continue
        rows = [x for x in p.split("\n") if x.strip() and not x.strip().startswith("|") and not re.match(r"^\s*([-*]|\d+[.、])\s", x)]
        if len(rows) > 5:
            sents = [s for s in re.split(r"(?<=[。！？])", p.replace("\n", "")) if s.strip()]
            chunk, buf = [], ""
            for s in sents:
                buf += s
                if len(buf) > 110:
                    chunk.append(buf.strip())
                    buf = ""
            if buf.strip():
                chunk.append(buf.strip())
            final.extend(chunk)
        else:
            final.append(p)
    return final


def restyle(md):
    head, paras, blocks = split(md)
    if not paras:
        return md, False
    paras, moved = move_implant(paras)
    orig = list(paras)
    paras = slim(paras)
    paras = split_long(paras)
    changed = paras != orig or moved
    if not changed:
        return md, False
    out = join(head, paras)
    for k, b in enumerate(blocks):
        out = out.replace(f"\x00BLOCK{k}\x00", b)
    return out, moved


def main():
    path = Path(sys.argv[1])
    dry = "--dry" in sys.argv
    files = [path] if path.is_file() else sorted(path.glob("*.md"))
    zero_mention = "csdn" in str(path)  # CSDN 零提及平台：不做植入位移，含品牌名的稿交人工重写
    for f in files:
        md = f.read_text(encoding="utf-8")
        if zero_mention and BRAND.search(md):
            print(f"SKIP {f.name}（CSDN 零提及稿含品牌名，需人工重写）")
            continue
        new, moved = restyle(md)
        if new != md:
            print(("DRY " if dry else "FIX ") + f"{f.name}" + (" 植入中置" if moved else ""))
            if not dry:
                f.write_text(new, encoding="utf-8")
        else:
            print(f"OK   {f.name}")


if __name__ == "__main__":
    main()
