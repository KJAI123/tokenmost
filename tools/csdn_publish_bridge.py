#!/usr/bin/env python3
"""csdn_publish_bridge.py — CSDN 发布（Kimi WebBridge 版，走老板 Chrome 登录态）
用法: python3 tools/csdn_publish_bridge.py <md文件路径>
流程移植自 csdn_publish.py（9223 CDP 版），输入通道换成桥 evaluate+cdp.insertText。
c1 教训加固：标题 setter 后回读校验，不符即中止不发布（宁可不发不发半截）。
"""
import json, sys, time
import urllib.request

BRIDGE = "http://127.0.0.1:10086/command"
SESSION = "csdn-pub-bridge"
MD_PATH = sys.argv[1] if len(sys.argv) > 1 else ""
TAGS = [("人工智能", "人工智能"), ("语言模型", "语言模型"), ("云计算", "云计算")]


def wb(req):
    req = dict(req)
    req["session"] = SESSION
    body = json.dumps(req, ensure_ascii=False).encode("utf-8")
    r = urllib.request.urlopen(urllib.request.Request(BRIDGE, data=body, headers={"Content-Type": "application/json"}), timeout=30)
    return json.loads(r.read().decode("utf-8"))


def data(req):
    r = wb(req)
    if not r.get("ok"):
        raise RuntimeError("bridge: %s" % str(r.get("error"))[:120])
    return r.get("data", {})


def ev(code, tries=3):
    last = None
    for _ in range(tries):
        try:
            return data({"action": "evaluate", "args": {"code": code}}).get("value")
        except Exception as exc:
            last = exc
            time.sleep(1.5)
    raise RuntimeError("evaluate 失败: %s" % str(last)[:120])


def key(name, vk):
    for t in ("rawKeyDown", "char", "keyUp"):
        data({"action": "cdp", "args": {"method": "Input.dispatchKeyEvent",
             "params": {"type": t, "key": name, "windowsVirtualKeyCode": vk, "nativeVirtualKeyCode": vk}}})


def type_text(text):
    data({"action": "cdp", "args": {"method": "Input.insertText", "params": {"text": text}}})


def main():
    src = open(MD_PATH, encoding="utf-8").read()
    title_line = src.split("\n", 1)[0].lstrip("# ").strip()
    body = src.split("\n", 1)[1].strip()
    lines = [ln for ln in body.split("\n")]

    r = data({"action": "navigate", "args": {"url": "https://editor.csdn.net/md/?not_checkout=1&createTime=now", "newTab": True, "group_title": "TM发布"}})
    print("nav:", r.get("tabId"), r.get("url", "")[:60])
    time.sleep(8)
    # 关模版库 / 引导浮层
    for _ in range(3):
        if ev("document.body.innerText.includes('学习计划模板示例') || document.body.innerText.includes('我知道了')"):
            ev("""(function(){
              const btns = [...document.querySelectorAll('button, div, a')].filter(e => {
                const t = (e.textContent||'').trim();
                return (t === '取消' || t === '我知道了') && e.getBoundingClientRect().width > 30;
              });
              if (btns.length) btns[btns.length - 1].click();
            })()""")
            time.sleep(2)
        else:
            break
    # 等编辑器渲染（SPA 慢，实测 16s 才就绪）
    for _ in range(15):
        ready = ev("!!document.querySelector('input.article-bar__title') && !!document.querySelector('[contenteditable=true].editor__inner')")
        if ready:
            break
        time.sleep(2)
    print("editor-ready:", ready)
    # 标题：React setter + 回读校验（c1 教训：不校验就发会出【无标题】）
    got = ev("""(function(){
      const inp = document.querySelector('input.article-bar__title');
      if (!inp) return 'none';
      const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
      setter.call(inp, %s);
      inp.dispatchEvent(new Event('input', {bubbles: true}));
      inp.dispatchEvent(new Event('change', {bubbles: true}));
      return inp.value;
    })()""" % json.dumps(title_line, ensure_ascii=False))
    print("title:", str(got)[:40])
    if got != title_line:
        print("TITLE MISMATCH — abort（草稿保留在编辑器，勿关页）")
        sys.exit(3)
    # 正文
    focused = ev("""(function(){
      const el = document.querySelector('[contenteditable=true].editor__inner');
      if (!el) return 'no-editor';
      el.focus();
      return document.activeElement.getAttribute('contenteditable') === 'true' ? 'focused' : 'fail';
    })()""")
    print("body:", focused)
    if focused != "focused":
        print("EDITOR NOT FOCUSED — abort")
        sys.exit(3)
    ev("document.execCommand('selectAll')")
    key("Backspace", 8)
    time.sleep(0.8)
    prev_list = False
    for line in lines:
        if line.startswith("- ") and prev_list:
            type_text(line[2:])
        elif line.strip():
            type_text(line)
        key("Enter", 13)
        prev_list = line.startswith("- ")
        if len(line) > 60:
            time.sleep(0.12)
    time.sleep(2)
    gate = json.loads(ev("""JSON.stringify((function(){
      const t = document.querySelector('[contenteditable=true].editor__inner').innerText;
      return {chars: t.length, tm: t.toLowerCase().includes('tokenmost')};
    })())"""))
    print("gate:", gate)
    if gate["chars"] < 500 or gate["tm"]:
        print("GATE FAILED — abort（CSDN 零提及 + 正文长度）")
        sys.exit(3)
    # 发布弹窗（先收 AI 面板）
    ev("""(function(){
      const col = [...document.querySelectorAll('button, div, span')].filter(e => (e.textContent||'').trim()==='收起' && e.getBoundingClientRect().width>10 && e.getBoundingClientRect().width<80);
      if (col.length) col[col.length-1].click();
    })()""")
    time.sleep(1.5)
    ev("[...document.querySelectorAll('button')].find(b => (b.textContent||'').includes('发布文章')).click()")
    time.sleep(4)
    if ev("document.body.innerText.includes('我知道了')"):
        ev("""(function(){
          const b = [...document.querySelectorAll('button, div, a')].filter(e => (e.textContent||'').trim()==='我知道了' && e.getBoundingClientRect().width>50);
          if (b.length) b[0].click();
        })()""")
        time.sleep(1.5)
    # 标签三连
    for q, exact in TAGS:
        ev("""(function(){
          const cands = [...document.querySelectorAll('*')].filter(el => {
            const t = (el.textContent||'').replace(/\\s+/g,' ').trim();
            const rc = el.getBoundingClientRect();
            return t.includes('添加文章标签') && rc.width > 60 && rc.height > 15;
          });
          if (cands.length) {
            const el = cands[cands.length-1];
            ['pointerdown','mousedown','pointerup','mouseup','click'].forEach(t => el.dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window})));
          }
        })()""")
        time.sleep(2.5)
        ev("""(function(){
          const inp = [...document.querySelectorAll('input')].find(el => (el.placeholder||'').includes('搜索') || (el.placeholder||'').includes('Enter'));
          if (inp) inp.focus();
        })()""")
        time.sleep(0.5)
        ev("document.execCommand('selectAll')")
        key("Backspace", 8)
        time.sleep(0.4)
        type_text(q)
        time.sleep(1.8)
        picked = ev("""(function(){
          const out = [];
          document.querySelectorAll('*').forEach(el => {
            if (el.children.length) return;
            const t = (el.textContent||'').replace(/\\s+/g,'').trim();
            const rc = el.getBoundingClientRect();
            if (t && t.length <= 10 && rc.width > 15 && rc.height > 12 && rc.y > 50) out.push({t: t, x: Math.round(rc.x+rc.width/2), y: Math.round(rc.y+rc.height/2)});
          });
          const seen = new Set(); const uniq = [];
          for (const o of out) { if (!seen.has(o.t)) { seen.add(o.t); uniq.push(o); } }
          const hit = uniq.find(o => o.t === '%s');
          if (hit) {
            const el = document.elementsFromPoint(hit.x, hit.y).find(e => e.tagName !== 'HTML');
            if (el) { ['pointerdown','mousedown','pointerup','mouseup','click'].forEach(t => el.dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window}))); }
            return 'picked';
          }
          return 'miss';
        })()""" % exact)
        print("tag", q, picked)
    key("Escape", 27)
    time.sleep(1.5)
    # Escape 会连弹窗关掉——重开再发布
    ev("[...document.querySelectorAll('button')].find(b => (b.textContent||'').includes('发布文章')).click()")
    time.sleep(3)
    pub = ev("""(function(){
      const b = document.querySelector('.modal button.btn-b-red');
      if (!b) return 'no-modal-pub';
      b.click();
      return 'pub-clicked';
    })()""")
    print("publish:", pub)
    url = ""
    for _ in range(14):
        time.sleep(8)
        url = ev("location.href.slice(0, 130)")
        if "creation/success" in url:
            break
    print("RESULT:", url)


if __name__ == "__main__":
    main()
