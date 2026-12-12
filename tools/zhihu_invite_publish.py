#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zhihu_invite_publish.py — 知乎邀答批量发布器（11-30/12-01 两天实战定型版）

用法:
  python3 tools/zhihu_invite_publish.py --answers answers.json --tab <tabId> [--gap 480] [--out results.json]
  answers.json: {"<question_id>": "<正文>", ...}，按文件顺序逐题发布。
  依赖 Kimi WebBridge（127.0.0.1:10086）与老板 Chrome 里已登录的知乎标签页。
  --tab 只是借道：默认拿它开一个独立新标签页再换绑，全程不导航它；加 --same-tab 才直接在它上面操作。

每题流程:
  前置查重 → 点「写回答 / 编辑回答」→ 清掉残留草稿 → 逐行重聚焦打字 → 闸门 → 创作声明 → 发布 → 回读验证
定型原因（每条都踩过）:
  - 「写回答」用合成 click：真点会被题头的统计面板遮挡吞掉。
  - 逐行打字前重新聚焦编辑器：创作助手面板会抢焦点，insertText 打到一半断流。
  - 查重看按钮三态：「写回答」=未答 ·「查看我的回答」=已答 ·「编辑回答」=只有草稿、尚未发布。
  - 页面假死时 evaluate 返回 None：退避后重试，连续导航太快会触发连接层拦截。
  - 声明下拉是受控组件，必须真点选项；只改显示层提交后会丢。
  - 独立新标签页（12-03）：attach_tab 是会话级单标签绑定，和别的执行者共用标签页时，
    对方会在「闸门 → 声明」之间把页面导航走，声明点击落到别页控件上，表现为下拉 no-opt。
  - 声明点击前先认控件文本：页面有 4 个 button.InputLike（无声明 / 允许规范转载 / 任何人都可以评论 / 默认排序），盲点首个会点错。
  - 清残留草稿必须真键删除（12-03）：execCommand 只清 DOM 不清 Draft.js store，store 会把旧内容渲染回来和新打的叠在一起。
停机: 出现验证码 / 安全验证 / 异常流程提示即整批停止（退出码 3），写台账后交人处理，不硬闯。
"""
import argparse, json, re, sys, time, urllib.request

BRIDGE = "http://127.0.0.1:10086/command"
RISK = ("安全验证", "异常流量", "请完成验证", "拖动滑块")        # 页面出现即整批停止
STOP = ("禁言状态", "账号异常提醒", "帐号异常提醒", "被限制使用", "解封账号")   # 12-04：禁言期首屏横幅「暂时被限制使用」
RESTRICTED = ("被限制使用", "解封账号")        # 发布前账号预检用（首页首屏）

FOCUS_ED = """(() => {
  const eds = [...document.querySelectorAll('.public-DraftEditor-content')].filter(e => e.getBoundingClientRect().width > 400);
  if (!eds.length) return 'no-editor';
  eds[0].focus();
  return 'focused';
})()"""
ED_LEN = """(() => {
  const eds = [...document.querySelectorAll('.public-DraftEditor-content')].filter(e => e.getBoundingClientRect().width > 400);
  return eds.length ? eds[0].innerText.length : -1;
})()"""
ED_TEXT = """(() => {
  const eds = [...document.querySelectorAll('.public-DraftEditor-content')].filter(e => e.getBoundingClientRect().width > 400);
  return eds.length ? eds[0].innerText : '';
})()"""
ED_EMPTY = """(() => {
  const eds = [...document.querySelectorAll('.public-DraftEditor-content')].filter(e => e.getBoundingClientRect().width > 400);
  return eds.length ? !eds[0].innerText.replace(/[\\u200b\\s]/g, '') : null;   // 空块自带一枚换行，不能拿长度 ≤1 当空
})()"""
FEEDBACK = """(() => {
  const norm = s => (s||'').replace(/\\u200b/g,'').replace(/\\s+/g,' ').trim();
  const out = [], seen = new Set();
  for (const s of ['.Modal-content', '[role=dialog]', '.Toast-content', '.Toast', '.Message-content', '.Notification-content']) {
    for (const e of document.querySelectorAll(s)) {
      if (!(e.offsetWidth > 0 && e.offsetHeight > 0)) continue;
      const t = norm(e.innerText).slice(0, 160);
      if (t && !seen.has(t)) { seen.add(t); out.push(t); }
    }
  }
  const pub = [...document.querySelectorAll('button')].find(x => x.offsetWidth > 0 && norm(x.textContent) === '发布回答');
  return JSON.stringify({dialogs: out.slice(0, 4), pubBtn: pub ? (pub.disabled ? 'disabled' : 'present') : 'gone', url: location.href});
})()"""
PROBE_BTN = """(() => {
  const norm = s => (s||'').replace(/\\u200b/g,'').trim();
  const btns = [...document.querySelectorAll('a.Button, button')].filter(e => e.offsetWidth > 0).map(e => norm(e.textContent));
  if (btns.includes('查看我的回答')) return 'already';
  const w = [...document.querySelectorAll('a.Button, button')].filter(e => e.offsetWidth > 0 && (norm(e.textContent) === '编辑回答' || norm(e.textContent) === '写回答' || norm(e.textContent) === '继续回答')).pop();
  if (!w) return 'no-write';
  w.setAttribute('data-tmp', 'wr');
  return 'ready';
})()"""
MINE = """(() => {
  const norm = s => (s||'').replace(/\\u200b/g,'').trim();
  const m = [...document.querySelectorAll('a.Button')].find(e => e.offsetWidth > 0 && norm(e.textContent) === '查看我的回答');
  return m ? (m.href.match(/answer\\/(\\d+)/) ? m.href.match(/answer\\/(\\d+)/)[1] : 'draft') : 'none';
})()"""


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def norm(text):
    """归一化比较用：去掉空白与零宽字符；编辑器会把 tokenmost.com 自动转成带 http:// 的链接"""
    return re.sub(r"[\s\u200b]+", "", text or "").replace("http://", "")


class Runner:
    def __init__(self, session, tab):
        self.s, self.tab = session, tab

    def wb(self, req):
        if not BRIDGE.lower().startswith(("http://", "https://")):  # SSRF 加固：桥地址只放行 http(s)
            raise ValueError("非 http(s) 桥地址已拦截: %s" % BRIDGE[:80])
        r = urllib.request.Request(BRIDGE, data=json.dumps(req, ensure_ascii=False).encode("utf-8"),
                                   headers={"Content-Type": "application/json"}, method="POST")
        return json.loads(urllib.request.urlopen(r, timeout=40).read())

    def data(self, req):
        r = self.wb(req)
        return r.get("data", {}) if r.get("ok") else {}

    def ev(self, code, tries=3):
        for _ in range(tries):
            v = self.data({"action": "evaluate", "args": {"code": code}, "session": self.s}).get("value")
            if v is not None:
                return v
            time.sleep(30)                      # 页面假死 / 断连：退避后重试
        return None

    def cdp(self, method, **params):
        return self.data({"action": "cdp", "args": {"method": method, "params": params}, "session": self.s})

    def key(self, k, vk):
        for t in ("keyDown", "keyUp"):
            self.cdp("Input.dispatchKeyEvent", type=t, windowsVirtualKeyCode=vk, code=k, key=k)

    def bind_launch_tab(self):
        """把本会话绑到一个现成的活标签页借道。桥接的 cdp / evaluate 只对「已绑定活标签页」的会话生效，
        绑定的页被关掉后会对一切指令回 502——所以不借共享会话（12-05 实锤），自己绑"""
        tabs = self.data({"action": "list_browser_tabs", "args": {}, "session": self.s}).get("tabs", [])
        if not tabs:
            raise RuntimeError("浏览器没有任何标签页（Chrome 未开或 Kimi 扩展掉线）")
        idle = [t for t in tabs if not t.get("active")]
        pick = (next((t for t in idle if t["url"].startswith(("file://", "about:", "chrome://"))), None)
                or (idle[0] if idle else tabs[0]))
        if not self.data({"action": "attach_tab", "args": {"tabId": pick["tabId"]}, "session": self.s}).get("success"):
            raise RuntimeError("借道标签页 attach_tab 失败")
        self.tab = pick["tabId"]

    def open_own_tab(self):
        """开一个独立新标签页并把会话换绑过去；借道的那页只是用来发 CDP，不导航它"""
        if not self.tab:
            self.bind_launch_tab()
        tabs = lambda: self.data({"action": "list_browser_tabs", "args": {}, "session": self.s}).get("tabs", [])
        before = {t["tabId"] for t in tabs()}
        self.wb({"action": "cdp", "args": {"method": "Target.createTarget",
                                           "params": {"url": "https://www.zhihu.com/"}}, "session": self.s})
        new = set()
        for _ in range(10):                          # 按「建前 / 建后差集」认领，不按 URL 猜
            time.sleep(1)
            new = {t["tabId"] for t in tabs()} - before
            if len(new) == 1:
                break
        if len(new) != 1:
            raise RuntimeError("没能唯一认领新标签页")
        tid = new.pop()
        if not self.data({"action": "attach_tab", "args": {"tabId": tid}, "session": self.s}).get("success"):
            raise RuntimeError("新标签页 attach_tab 失败")
        self.tab = tid
        return tid

    def on_page(self, qid):
        return qid in str(self.ev("location.href") or "")

    def nav(self, url, expect=None):
        for t in range(4):
            self.data({"action": "navigate", "args": {"url": url}, "session": self.s})
            time.sleep(8)
            if self.risk():
                log("⚠️ 风控/验证信号，整批停止"); sys.exit(3)
            u = self.ev("location.href")
            if u and "chrome-error" not in str(u) and (not expect or expect in str(u)):
                return True
            log("页面未就绪，重试", t + 1); time.sleep(60)
        return False

    def risk(self):
        t = str(self.ev("(document.body.innerText||'').slice(0, 4000)") or "")
        return any(w in t for w in RISK) or any(w in t for w in STOP)

    def published(self, qid):
        if not self.nav("https://www.zhihu.com/question/" + qid, expect=qid):
            return None
        time.sleep(2)
        v = self.ev(MINE)
        return v if v and v not in ("none", "draft", None) else None

    DECLARED = """(() => { const b = document.querySelector('button.InputLike'); return !!b && (b.textContent||'').includes('包含 AI 辅助创作'); })()"""

    def declare(self):
        """创作声明：知乎选「包含 AI 辅助创作」。"""
        for dtry in range(3):
            self.cdp("Page.bringToFront")
            time.sleep(1)
            # 先认控件：首个 InputLike 必须是声明下拉，否则说明页面已被导航走
            v = self.ev("""(() => {
              const norm = s => (s||'').replace(/\\u200b/g, '').trim();
              const b = document.querySelector('button.InputLike');
              const t = b ? norm(b.textContent) : '';
              if (!b || !(b.offsetWidth > 0)) return 'no-decl-btn';
              if (!(t.includes('无声明') || t.includes('AI') || t.includes('声明'))) return 'wrong-page:' + t.slice(0, 8);
              b.setAttribute('data-tmp', 'decl');
              return 'ok';
            })()""")
            if v != "ok":
                log("  声明控件认不出，重试", dtry + 1, v); time.sleep(1.5); continue
            self.data({"action": "mouse_click", "args": {"selector": "[data-tmp=decl]"}, "session": self.s})
            time.sleep(1.8)
            v = self.ev("""(() => {
              const norm = s => (s||'').replace(/\\u200b/g,'').replace(/\\s+/g,'').trim();
              const tgt = [...document.querySelectorAll('[role=option]')].filter(e => e.offsetWidth > 0).find(e => norm(e.textContent).includes('包含AI辅助创作'));
              if (!tgt) return 'no-opt';
              tgt.setAttribute('data-tmp', 'dopt');
              return 'marked';
            })()""")
            if v != "marked":
                log("  声明下拉未开，重试", dtry + 1, v); time.sleep(1.5); continue
            self.data({"action": "mouse_click", "args": {"selector": "[data-tmp=dopt]"}, "session": self.s})
            time.sleep(1.5)
            if self.ev(self.DECLARED) is True:
                return True
        return False

    def clear_editor(self):
        """清空残留草稿。真实落点才有光标：JS focus() 后按键一次只删一个字，⌘A / Ctrl+A 也不触发全选"""
        for _ in range(60):
            if self.ev(ED_EMPTY) is True:
                return True
            n = self.ev(ED_LEN)
            if not isinstance(n, int):
                return False
            box = self.ev("""(() => {
              const ed = [...document.querySelectorAll('.public-DraftEditor-content')].filter(e => e.getBoundingClientRect().width > 400)[0];
              if (!ed) return null;
              ed.scrollIntoView({block: 'center'});
              const r = ed.getBoundingClientRect();
              return JSON.stringify({x: Math.round(r.left + r.width / 2), y: Math.round(r.top + Math.min(r.height * 0.6, r.height - 8))});
            })()""")
            if not box:
                return False
            p = json.loads(box)
            self.cdp("Input.dispatchMouseEvent", type="mouseMoved", x=p["x"], y=p["y"])
            for t in ("mousePressed", "mouseReleased"):
                self.cdp("Input.dispatchMouseEvent", type=t, x=p["x"], y=p["y"], button="left", clickCount=1)
            time.sleep(0.4)
            for _ in range(min(60, n)):               # 每轮最多删 60 字，光标出界会停，所以每轮重新落点
                self.key("Backspace", 8)
            time.sleep(0.5)
        return self.ev(ED_EMPTY) is True

    def type_lines(self, lines):
        for i, ln in enumerate(lines):
            if i > 0:
                self.key("Enter", 13); time.sleep(0.3)
            if not ln.strip():
                continue
            landed = False
            for _ in range(3):
                self.ev(FOCUS_ED)                    # 每行前重聚焦：防创作助手面板抢焦点
                time.sleep(0.2)
                self.cdp("Input.insertText", text=ln.strip())
                time.sleep(0.35)
                if isinstance(self.ev(ED_LEN), int):
                    landed = True
                    break
            if not landed:
                return False
        return True

    def publish_one(self, qid, body):
        lines = body.strip().split("\n")
        for attempt in (1, 2):
            if not self.nav("https://www.zhihu.com/question/" + qid, expect=qid):
                continue
            v = self.ev(PROBE_BTN)
            if v == "already":
                return "already", None
            if v != "ready":
                log(qid, "无写回答入口:", v); continue
            self.data({"action": "click", "args": {"selector": "[data-tmp=wr]"}, "session": self.s})
            time.sleep(6)
            if self.ev(FOCUS_ED) != "focused":
                log(qid, "编辑器未开"); continue
            if self.ev(ED_EMPTY) is False and not self.clear_editor():   # 剩 1–5 个字也要清，否则重打后比原稿多字
                log(qid, "残留草稿清不空"); continue
            if not self.type_lines(lines):
                log(qid, "打字断流，重试"); continue
            time.sleep(1)
            if not self.on_page(qid):
                log(qid, "页面被导航走，重试"); continue   # 别的执行者或残留脚本改了地址
            g = self.ev(ED_TEXT)
            want = norm("".join(lines))
            got = norm(g)
            if not (len(want) > 320 and got == want):  # 闸门不过严禁点发布
                log(qid, "闸门未过: 原稿 %d 字 / 编辑器 %d 字%s" % (
                    len(want), len(got), "" if got == want else "，内容与原稿不一致")); continue
            decl = self.declare()
            if not decl:
                log(qid, "声明未勾上，本题不发（避免无声明发布）"); continue
            if not self.on_page(qid) or self.ev(self.DECLARED) is not True:
                log(qid, "发布前声明已不在，本题不发"); continue
            v = self.ev("""(() => {
              const norm = s => (s||'').replace(/\\u200b/g,'').trim();
              const b = [...document.querySelectorAll('button')].find(x => x.offsetWidth > 0 && norm(x.textContent) === '发布回答');
              if (!b) return 'no-pub';
              b.setAttribute('data-tmp', 'pub');
              return 'marked';
            })()""")
            if v != "marked":
                log(qid, "无发布按钮"); continue
            self.data({"action": "mouse_click", "args": {"selector": "[data-tmp=pub]"}, "session": self.s})
            done = None
            for _ in range(6):                          # 服务端可能已完成而界面悬挂：轮询 URL
                time.sleep(15)
                m = re.search(r"/answer/(\d+)", str(self.ev("location.href") or ""))
                if m:
                    done = m.group(1); break
            if not done:
                done = self.published(qid)
            if done:
                return "ok", done
            log(qid, "发布后未能验证")
            # 点了发布没生效：把页面上的弹窗/提示记下来，台账才能分清「点击没生效」和「账号被拦」
            log(qid, "发布后页面反馈:", str(self.ev(FEEDBACK))[:300])
            if self.risk():
                log("⚠️ 发布后出现限制/风控提示，整批停止"); sys.exit(3)
            time.sleep(20)
        return "fail", None


def main():
    ap = argparse.ArgumentParser(description="知乎邀答批量发布器")
    ap.add_argument("--answers", required=True, help="{question_id: 正文} 的 JSON")
    ap.add_argument("--tab", type=int, default=None, help="已登录知乎的标签页 tabId；不给也行（默认只借共享会话开新标签页）")
    ap.add_argument("--same-tab", action="store_true", help="直接在 --tab 那页上操作（没有别的执行者并发时才用）")
    ap.add_argument("--session", default="tokenmost-ops-1128", help="本工具的会话名；无人值守跑批请用独占的名字，如 autoclaw-zhihu")
    ap.add_argument("--gap", type=int, default=7200, help="两题之间的间隔秒数（默认 2 小时）")
    ap.add_argument("--max", type=int, default=2, help="单次最多发布题数（默认 2；12-04 账号因每天 7 题被判「广告营销」禁言后定的硬上限）")
    ap.add_argument("--out", default="", help="结果 JSON 输出路径")
    a = ap.parse_args()
    answers = json.load(open(a.answers, encoding="utf-8"))
    # 爆款内容闸门（viral-content-spec-v1）：逐题跑 content_lint，FAIL 题剔除并记日志；全部 FAIL 则中止
    try:
        sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
        from content_lint import lint as content_lint
        dropped = {}
        for qid in list(answers):
            fails, warns = content_lint(answers[qid], "zhihu")
            for w in warns:
                log("lint WARN %s: %s" % (qid, w))
            if fails:
                dropped[qid] = fails
                log("lint FAIL 剔除 %s: %s" % (qid, "; ".join(fails)))
                answers.pop(qid)
        if dropped:
            log("闸门剔除 %d 题（未发布）；修稿后重跑" % len(dropped))
        if not answers:
            sys.exit("全部稿件未过 content_lint，中止发布")
    except ImportError:
        log("content_lint 不可用，跳过闸门（请确认 tools/content_lint.py 在位）")
    # 单次硬上限：超出 --max 的题直接不发并记日志（防提示词把量拉回去）
    if len(answers) > a.max:
        extra = list(answers)[a.max:]
        for qid in extra:
            answers.pop(qid)
        log(f"超过单次上限 {a.max} 题，以下 {len(extra)} 题本次不发：" + " ".join(extra))
    r = Runner(a.session, a.tab)
    if a.tab and not r.data({"action": "attach_tab", "args": {"tabId": a.tab}, "session": a.session}).get("success"):
        sys.exit("attach_tab 失败：WebBridge 不可达或标签页不存在")
    if a.same_tab and not a.tab:
        sys.exit("--same-tab 需要同时给 --tab")
    own = None
    if not a.same_tab:
        try:
            own = r.open_own_tab()
        except RuntimeError as e:
            sys.exit("开独立标签页失败：%s（确认没有别的执行者在跑，再用 --tab <tabId> --same-tab）" % e)
        log("已换绑到独立新标签页", own)
    # 发布前账号预检（12-04 实锤：禁言期首屏有「暂时被限制使用」横幅，硬发只会加重处罚）
    time.sleep(5)
    home = str(r.ev("(document.body.innerText||'').slice(0, 3000)") or "")
    hit = [w for w in RESTRICTED if w in home]
    if hit or r.risk():
        log("⚠️ 账号页出现限制/风控提示（" + "、".join(hit) + "），本次不发布")
        if own:
            r.data({"action": "close_tab", "args": {"tabId": own}, "session": a.session})
        sys.exit(3)
    results, fails = {}, 0
    for n, (qid, body) in enumerate(answers.items()):
        if n:
            time.sleep(a.gap)
        if r.published(qid):
            results[qid] = "already"; log(qid, "已答过，跳过"); continue
        state, aid = r.publish_one(qid, body)
        results[qid] = aid if aid else state
        log(qid, "→", state, aid or "")
        fails += state == "fail"
        if fails >= 1:
            # 12-04 实锤：发布后仍是草稿态 = 账号已被禁言的信号，不是频控；首发失败即停，不再试下一题
            log("发布失败 1 题（多为账号受限/风控信号），整批停止"); break
    if own:
        try:
            r.data({"action": "close_tab", "args": {"tabId": own}, "session": a.session})
        except Exception as e:                      # 收尾超时不能吞掉结果（12-05：close_tab 40s 超时崩在落盘前）
            log("关闭自开标签页失败", own, str(e)[:60])
    if a.out:
        if ".." in a.out.replace("\\", "/").split("/"):   # 写路径收口：拒绝 .. 穿越（合法传绝对路径或仓内名字，行为不变）
            raise ValueError("输出路径包含 .. 已拦截: %s" % a.out)
        json.dump(results, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("=== SUMMARY ===")
    for k, v in results.items():
        print(k, "->", v)


if __name__ == "__main__":
    main()
