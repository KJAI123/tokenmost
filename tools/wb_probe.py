#!/usr/bin/env python3
"""WebBridge 只读探查：自开一个后台标签页 → 执行一段 JS → 只关自己开的那个页。
给管线 agent 做页面核查用，别再手写脚本——12-05 TM01 的探查脚本把借道的看板页直接导航到了知乎。

  python3 tools/wb_probe.py --session tm01-probe --url <网址> [--wait 9] [--chars 800]
  python3 tools/wb_probe.py --session tm01-probe --url <网址> --js '<表达式>'      # 表达式须返回字符串
  python3 tools/wb_probe.py --session tm01-probe --url <网址> --js-file <路径>
只输出 JSON。本工具不做任何点击 / 输入；要发布走各自的发布器。"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import platform_data_sweep as base     # open_own_tab 已含：借道 attach → 后台开页 → 差集认领 → 关页只认自己开的

SNAPSHOT = r"""(() => {
  const vis = e => e.offsetWidth > 0 && e.offsetHeight > 0;
  const norm = s => (s||'').replace(/\u200b/g,'').replace(/\s+/g,' ').trim();
  const t = document.body ? document.body.innerText : '';
  const btns = [...new Set([...document.querySelectorAll('button, a.Button')].filter(vis).map(e => norm(e.textContent)).filter(Boolean))];
  return JSON.stringify({title: document.title, url: location.href, len: t.length, head: t.slice(0, %d), btns: btns.slice(0, 40)});
})()"""


def main():
    ap = argparse.ArgumentParser(description="WebBridge 只读探查（自开自关标签页）")
    ap.add_argument("--session", required=True, help="私有会话名，别和别的执行者共用")
    ap.add_argument("--url", required=True)
    ap.add_argument("--wait", type=int, default=9, help="开页后等几秒再读（默认 9）")
    ap.add_argument("--chars", type=int, default=800, help="默认快照取正文前多少字（默认 800）")
    ap.add_argument("--js", default="", help="自定义 JS 表达式，须返回字符串；不给则输出通用快照")
    ap.add_argument("--js-file", default="", help="同 --js，从文件读")
    a = ap.parse_args()
    code = Path(a.js_file).read_text(encoding="utf-8") if a.js_file else (a.js or SNAPSHOT % a.chars)
    base.OWN_SESSION = a.session
    tid = base.open_own_tab(a.url)
    try:
        time.sleep(a.wait)
        # 直接看桥的 ok：表达式返回 null 时 value 也是 None，不能当成脚本出错
        r = base.wb({"action": "evaluate", "args": {"code": code}, "session": a.session})
        if not r.get("ok"):
            print(json.dumps({"ok": False, "error": str(r.get("error"))[:200]}, ensure_ascii=False))
            sys.exit(2)
        v = r.get("data", {}).get("value")
        if v is None:
            print(json.dumps({"ok": True, "data": None}, ensure_ascii=False))
            return
        try:
            out = json.loads(v)
        except Exception:
            out = v
        print(json.dumps({"ok": True, "data": out}, ensure_ascii=False, indent=1))
    finally:
        base.close_own_tab(tid)


if __name__ == "__main__":
    main()
