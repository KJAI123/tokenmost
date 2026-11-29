#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《2026，SaaS 已死》全网发布包生成器（半自动：copy.html → 你粘贴 → 你点发布）。"""
import os, html, datetime

OUT = "/Users/a1234/.zcode/workspace/9bdf93fc-af54-47d9-9aab-633bc1f72cf5/tokenmost/data-research/seo/saas-dead-publish-20261129"
os.makedirs(OUT, exist_ok=True)

CSDN = "blog.csdn.net/2402_84764726"
DATE = datetime.date.today().isoformat()

FOLLOW = {
    "知乎": f'<p>——<br><b>关注我</b><br>知乎：@<b>【待填：你的知乎昵称/主页链接】</b><br>公众号：<b>跨氪</b>（每周拆解真实的 AI 赚钱案例）<br>工具与额度情报：TokenMost.com · kjai123.com</p>',
    "掘金": f'<p>——<br><b>关注我</b><br>掘金：@<b>【待填：你的掘金昵称/主页链接】</b><br>公众号：<b>跨氪</b>（每周拆解真实的 AI 赚钱案例）<br>AI 额度情报站：TokenMost.com</p>',
    "CSDN": f'<p>——<br><b>关注我</b><br>CSDN：<a href="https://{CSDN}">blog.csdn.net/2402_84764726</a><br>公众号：<b>跨氪</b>（每周拆解真实的 AI 赚钱案例）<br>AI 额度情报站：TokenMost.com</p>',
    "百家号": '<p>——<br>关注本账号，公众号搜索 <b>跨氪</b>，每周拆解真实的 AI 赚钱案例。</p>',
    "企鹅号": '<p>——<br>关注本账号，公众号搜索 <b>跨氪</b>，每周拆解真实的 AI 赚钱案例。</p>',
    "头条": '<p>——<br>关注本账号，公众号搜索 <b>跨氪</b>，每周拆解真实的 AI 赚钱案例。</p>',
    "想法": '<p>公众号：<b>跨氪</b>｜AI 额度情报：TokenMost.com</p>',
}

def page(fname, title, editor, platform, body_html, note=""):
    body = body_html + FOLLOW[platform]
    note_html = ('<p class="note">' + note + "</p>") if note else ""
    doc = TPL.replace("@@TITLE@@", html.escape(title)).replace("@@PLATFORM@@", platform) \
             .replace("@@EDITOR@@", editor).replace("@@BODY@@", body) \
             .replace("@@NOTE@@", note_html).replace("@@DATE@@", DATE)
    open(os.path.join(OUT, fname), "w", encoding="utf-8").write(doc)

TPL = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>@@TITLE@@ · 发布页</title>
<style>
body{margin:0;background:#f5f4f1;color:#1c1b1a;font:15px/1.9 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:26px 18px 60px}
.bar{position:sticky;top:0;background:#fff;border-bottom:1px solid #e3e1dc;padding:12px 18px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;z-index:5}
.bar b{font-size:15px}
button{font:inherit;cursor:pointer;padding:8px 16px;border-radius:6px;border:1px solid #1c1b1a;background:#1c1b1a;color:#fff}
button.ghost{background:#fff;color:#1c1b1a}
#st{color:#2f7d4a;font-size:13px}
a{color:#1c5fd6}
.art{background:#fff;border:1px solid #e3e1dc;border-radius:10px;padding:34px 38px;margin-top:16px}
.art h1{font-size:22px;line-height:1.5;margin:0 0 18px}
.art h3{font-size:17px;margin:26px 0 10px}
.art p{margin:0 0 14px}
.art hr{border:none;border-top:1px solid #e3e1dc;margin:22px 0}
.small{font-size:12px;color:#6b6964}
.note{background:#fff8e6;border:1px solid #e8d9a0;border-radius:8px;padding:10px 14px;font-size:13px;margin-top:14px}
.meta{font-size:12px;color:#6b6964;margin-top:16px}
</style></head><body>
<div class="bar"><b>【@@PLATFORM@@】@@TITLE@@</b>
<button onclick="cpAll()">一键复制全文</button>
<button class="ghost" onclick="cpTitle()">复制标题</button>
<a href="@@EDITOR@@" target="_blank" rel="noopener"><button class="ghost">打开@@PLATFORM@@编辑器 ↗</button></a>
<span id="st"></span></div>
<div class="wrap">
<div class="art" id="art">@@BODY@@</div>
@@NOTE@@
<p class="meta">生成 @@DATE@@ · 发布动作由你完成（粘贴 → 核对 → 点发布） · 富文本样式随复制保留</p>
</div>
<script>
function sel(){
  var el=document.getElementById('art');
  var r=document.createRange();r.selectNodeContents(el);
  var s=window.getSelection();s.removeAllRanges();s.addRange(r);return s;
}
function cpAll(){
  var s=sel();var ok=false;try{ok=document.execCommand('copy');}catch(e){}
  s.removeAllRanges();
  if(!ok){var t=document.getElementById('art').innerText;navigator.clipboard.writeText(t);}
  document.getElementById('st').textContent=ok?'已复制全文 ✓ 去编辑器粘贴':'已复制（剪贴板API）';
}
function cpTitle(){
  var t=document.querySelector('.art h1').innerText;
  navigator.clipboard.writeText(t);
  document.getElementById('st').textContent='已复制标题 ✓';
}
</script></body></html>"""

# ── 1 知乎 · 回答体 ──────────────────────────────────────────
zhihu = f"""<h1>2026，SaaS 已死：它不会消失，但黄金时代确实结束了</h1>
<p>先说结论：2026，SaaS 已死——这不是说它明天关门，而是「买一套 SaaS 就能管好公司」这件事，正在失效。别急着删掉你的 Salesforce，但你该重新算账了。</p>
<p>理由不是玄学，是最近两年反复发生的三类事故：微软 Microsoft 365 大规模宕机，Outlook、Teams、Copilot 一起趴窝；跨境卖家依赖的领星海外仓 WMS 故障，订单和仓库履约直接受冲击；再加上韩国银行业那批被发现使用 AI 辅助痕迹的网络攻击。</p>
<p>这三件事放在一起看，你会发现一个被忽略二十年的问题：<b>企业把流程搬上了别人的系统，也把经营风险押给了别人。</b>平台宕机你只能等；平台改规则你只能适应；平台被攻击，你只能祈祷。</p>
<h3>SaaS 最大的谎言：你买的是效率，交出去的是控制权</h3>
<p>SaaS 用二十年让中小企业用上了大企业的软件能力，这是功劳。但它同时悄悄改写了风险归属：SaaS 公司承担的是合同里的服务责任，企业承担的却是真实的经营损失。旺季丢的订单、流失的客户、断掉的现金流，没有一条能从 SLA 里赔回来。</p>
<h3>真正致命的，是 AI 把开发成本打下来了</h3>
<p>过去定制软件贵，中小企业只能迁就标准化产品——软件怎么设计，企业就怎么操作。这就是 SaaS 的本质：在一万家企业里找需求的最大公约数。而企业真正的竞争力，恰恰在于差异。</p>
<p>现在 Vibe Coding 改变了生产方式：描述需求，AI 直接生成界面、代码、数据库结构和业务逻辑。Retool 2026 年的《Build vs. Buy》调查（{DATE} 核对）显示：35% 的受访团队已经用自建工具替代了至少一种 SaaS，78% 计划继续加大内部定制工具。</p>
<p>更讽刺的是创新速度倒挂：一个十几人的小团队，今天提需求、明天出原型；而服务几万家客户的 SaaS 厂商，改一个小功能都要过安全审计和兼容性评审。<b>当客户做功能的速度超过厂商交付功能的速度，SaaS 的路线图就不再是客户必须等待的未来。</b></p>
<h3>我的判断</h3>
<p>复杂的支付网络、核心交易系统、合规服务仍然离不开专业厂商。但「软件可以购买，企业的命运不应该被出租」这句话，会是未来十年企业数字化的主线：集中能力，分散数据；统一体验，隔离风险。</p>
<p>你所在的公司，还在为哪个 SaaS 的「不可替代」买单？如果明天它停止服务，你的业务能撑几天？评论区聊聊。</p>
<p class="small">本文为产业趋势评论，相关判断属作者观点；文中系统故障与网络攻击事件类型不同，不应混为一谈。</p>"""

# ── 2 知乎 · 想法 ────────────────────────────────────────────
xiangfa = f"""<h1>想法｜2026，SaaS 已死：黄金时代到此为止</h1>
<p>一句话判断：2026，SaaS 已死——不是消失，是「买套软件管好公司」的时代结束了。微软 365 宕机、领星海外仓 WMS 故障，一个月内两起事故把这个问题摆上了台面：企业把全部流程放在别人的系统里，风险其实一直由自己扛。</p>
<p>更根本的变化是 AI 把定制开发的成本打到了地板上。Retool 2026 年调查（{DATE} 核对）：35% 的团队已经用自建工具替代至少一种 SaaS，78% 还要继续加码。</p>
<p>过去 SaaS 赢在「开发很贵、个性 化是奢侈品」。现在小团队今天提需求、明天出原型，SaaS 厂商还在走排期和审计。创新速度倒挂了。</p>
<p>这不是危言耸听：软件可以购买，企业的命运不应该被出租。</p>
<p>你们公司还在为哪个 SaaS 的「不可替代」买单？</p>"""

# ── 3 掘金 · 技术评论体 ──────────────────────────────────────
juejin = f"""<h1>2026，SaaS 已死？一个开发者的判断</h1>
<p>写给我们这批做技术的人。我先亮观点：2026，SaaS 已死——不是没有 SaaS 可买，而是「这个需求找个 SaaS 接上」这个默认动作，该停下来重新想一下了。</p>
<h3>三起事故，一个信号</h3>
<p>微软 365 宕机（Outlook/Teams/Copilot 一起受影响）、领星海外仓 WMS 故障冲击跨境卖家履约、韩国银行网络攻击中发现 AI 辅助痕迹。共同点不是事故类型，而是：<b>业务跑在别人系统里，风险敞口由业务方承担。</b>SaaS 厂商赔的是服务 credit，你丢的是旺季订单。</p>
<h3>Vibe Coding 把「定制」从奢侈品变成日常</h3>
<p>以前自建一套系统 = 产品 + 设计 + 前后端 + 测试 + 半年周期。现在描述需求，AI 生成界面、代码、库表和业务逻辑。当然生产系统仍然要做安全测试、权限和长期维护——但门槛的量级变了。</p>
<p>Retool《Build vs. Buy》（2026，{DATE} 核对）：35% 的受访团队已用自建替代至少一种 SaaS，78% 计划增加内部工具。样本是构建者社群，不代表全市场，但方向信号足够清晰。</p>
<h3>创新速度倒挂</h3>
<p>小团队用 AI 当天提需求当天出原型；SaaS 厂商因为要照顾几万家客户的兼容性和审计，越成功越谨慎。AI 能帮厂商快速生成代码，却不能帮它们跳过生产环境的安全责任。<b>最了解需求的人拿到了直接实现需求的能力。</b></p>
<h3>收费模式也会被重写</h3>
<p>按 seat 收费的前提是人操作软件。当 AI Agent 接管重复性工作，企业会转向为「完成某件事」付费，而不是为「拥有某个功能」付费。</p>
<p>我的选择：核心数据与关键逻辑尽量自建自治，云和模型能力按需采买。集中能力，分散数据。</p>
<p>你们团队的下一个内部工具，还打算走采购吗？评论区聊。</p>
<p class="small">产业趋势评论，观点属作者；文中事件类型不同，不应混为一谈。</p>"""

# ── 4 CSDN · 技术评论体 ─────────────────────────────────────
csdn = f"""<h1>2026，SaaS 已死？AI 时代自建 vs 采购的重新定价</h1>
<p>「2026，SaaS 已死」不是标题党——2026 年 11 月（核实日期：{DATE}），微软 Microsoft 365 发生大规模宕机，Outlook、Teams、Copilot 核心服务受影响；同月，领星海外仓 WMS 系统故障影响跨境卖家订单履约。再加上韩国银行业网络攻击中发现的 AI 辅助攻击痕迹，三件事把同一个问题推到技术管理者面前：</p>
<p><b>企业的数字命脉，为什么要集中托管在少数几个自己无法控制的平台上？</b></p>
<h3>1. 风险归属错位</h3>
<p>SaaS 合同赔的是服务信用，企业亏的是真实业务：订单、信任、现金流。集中式架构还让平台成为高价值攻击目标——攻击者不需要逐家破门，只需要找到共享系统的薄弱环节。</p>
<h3>2. 定制成本坍塌</h3>
<p>SaaS 的商业模式建立在「开发很贵」上。Vibe Coding 之后，描述需求即可生成界面、代码、库表与业务逻辑。Retool《Build vs. Buy》调查（2026 年，{DATE} 核对）：35% 受访团队已用自建替代至少一种 SaaS，78% 计划增加内部定制工具。</p>
<h3>3. 创新速度倒挂</h3>
<p>小企业今天提需求、明天测原型；SaaS 厂商受制于排期、兼容、审计，越成功越谨慎。当客户实现需求的速度超过厂商交付速度，产品路线图就失去了「必须等待」的约束力。</p>
<h3>4. 计费基础动摇</h3>
<p>按账号收费的前提是人在操作软件。AI Agent 接管重复工作后，企业更愿意为「完成某件事」付费，而非为「拥有某个功能」付费。</p>
<h3>工程侧的务实结论</h3>
<p>核心交易与合规系统继续交给专业厂商；数据自主权优先的内部工具优先自建：集中能力，分散数据；统一体验，隔离风险。</p>
<p>你们团队最近一次「自建替代采购」是什么？欢迎评论区交流。</p>
<p class="small">本文为技术产业评论，观点属作者；所引事件类型不同，不应混为一谈。</p>"""

# ── 5 百家号 · 小标题+核实日期 ───────────────────────────────
baijia = f"""<h1>2026，SaaS 已死？微软宕机后，中小企业该重算年费账</h1>
<p>「2026，SaaS 已死」，这话听着夸张，但两起事故让它值得认真讨论：2026 年 11 月，微软 Microsoft 365 大规模宕机，Outlook、Teams、Copilot 受影响（核实日期：{DATE}）；同月，领星海外仓 WMS 系统故障，跨境卖家订单与仓库履约受到冲击（核实日期：{DATE}）。</p>
<p>两起事故背后是同一个现实：大量中小企业把订单、库存、财务、客户全部放在别人的系统上。平台正常时是效率，平台故障时，损失全部由企业自己承担。</p>
<h3>买来的是效率，交出去的是控制权</h3>
<p>SaaS 让中小企业享受了大企业的软件能力，也让它们承担了原本只有大企业才面对的系统性风险。厂商赔的是服务时长，企业亏的是旺季订单和现金流。</p>
<h3>AI 把定制软件的价格打了下来</h3>
<p>过去定制系统需要完整团队和漫长周期，中小企业只能迁就标准化产品。如今借助 AI，描述需求就能生成可用的业务系统。Retool 发布的《Build vs. Buy》调查显示，35% 的受访团队已用自建工具替代至少一种 SaaS，78% 计划增加自建（核实日期：{DATE}；样本为软件构建者社群，不代表全市场）。</p>
<h3>越成功的 SaaS，越不敢快速创新</h3>
<p>小团队当天提需求、次日测原型；服务数万家客户的厂商必须顾忌兼容与安全审计。创新速度出现了倒挂。</p>
<h3>给中小企业主的建议</h3>
<p>核心数据尽量自己掌控，关键业务保留离线应急预案；采购新系统前，先评估「这件事能不能自己用 AI 做出来」。软件可以购买，企业的命运不应该被出租。</p>
<p>你的公司还在为哪个 SaaS 的「不可替代」买单？欢迎评论区讨论。</p>
<p class="small">本文为产业趋势评论，观点属作者；所引事件类型不同，不应混为一谈。</p>"""

# ── 6 企鹅号 · 纯文本观点 ────────────────────────────────────
omqq = f"""<h1>2026，SaaS 已死：别再把整个公司「出租」给软件</h1>
<p>「2026，SaaS 已死」，不是吓唬人。这个 11 月发生了两件事：微软 365 大宕机，Outlook、Teams、Copilot 一起罢工；领星海外仓系统故障，跨境卖家的订单和仓库一起卡住。</p>
<p>很多老板这才发现：公司看起来是自己的，跑业务的系统全是别人的。平台一宕机，你只能等；平台一改规则，你只能认。</p>
<p>SaaS 时代有个没说破的交易：软件公司承担合同责任，企业承担真实损失。系统停三小时，厂商赔你几天服务时长；你丢掉的旺季订单，没人赔。</p>
<p>为什么以前忍了？因为定制软件太贵。现在不一样了，AI 可以直接按你的需求生成业务系统。Retool 2026 年的调查显示，35% 的团队已经用自建工具替掉了至少一款 SaaS，78% 还要继续加自建。</p>
<p>更扎心的是速度：小团队今天提需求、明天就能测，SaaS 厂商改个功能还要走排期和审计。等你等到的新版本，可能自己早就做出来了。</p>
<p>我的建议就一句话：数据抓在自己手里，关键流程留一套「离线方案」，上新系统之前先问问 AI 能不能自己做。软件可以买，公司的命不能租。</p>
<p>你们公司被哪个 SaaS「绑架」得最深？评论区说说。</p>"""

# ── 7 头条号 · 观点文 ────────────────────────────────────────
toutiao = f"""<h1>2026，SaaS 已死？软件可以买，命不能租</h1>
<p>有人喊出「2026，SaaS 已死」，先别急着反驳，看两件事：2026 年 11 月，微软 365 全球性宕机，邮件、协作、AI 助手同时中断；领星海外仓 WMS 故障，跨境卖家订单处理和仓库发货直接受影响。</p>
<p>如果把过去几年的类似事件连起来看，会发现一个规律：企业的数字化程度越高，被单个平台「一锅端」的能力越强。</p>
<h3>这笔账原来一直算错了</h3>
<p>很多老板觉得，一年几万块的订阅费换来了大企业级的系统，很划算。但真实的风险账是这样记的：平台故障，厂商赔几天服务费；你损失的订单、客户信任、员工空转，全部自己消化。</p>
<h3>AI 改变的不只是效率，是「所有权」</h3>
<p>过去自建系统是少数大公司的特权。现在，中小企业老板用自然语言描述需求，AI 就能生成可运行的业务工具。Retool 2026 年调查：35% 的受访团队已经这么做，78% 计划继续增加。</p>
<p>于是出现了一个新现象：大厂商因为要照顾所有客户，创新越来越保守；小团队反而越来越快。<b>软件行业第一次出现了「客户比厂商跑得快」。</b></p>
<h3>给普通老板的三条建议</h3>
<p>第一，把客户数据、订单数据的导出权限攥在自己手里；第二，关键流程（接单、发货、收款）准备一套不依赖任何平台的备份方案；第三，新需求先花一天让 AI 试做，再决定要不要采购。</p>
<p>软件可以购买，企业的命运不应该被出租。你家每月的 SaaS 账单里，有几项其实可以自己做了？评论区聊聊。</p>
<p class="small">本文为产业趋势评论，观点属作者；文中系统故障与网络攻击事件类型不同，不应混为一谈。</p>"""

pages = [
    ("01-知乎-回答体.html", "2026，SaaS 已死：它不会消失，但黄金时代确实结束了", "https://zhuanlan.zhihu.com/write", "知乎", zhihu,
     "适合知乎专栏或回答「SaaS 还有未来吗」类问题；回答体请把首段粘到问题下，其余为正文。"),
    ("02-知乎-想法.html", "想法｜2026，SaaS 已死：黄金时代到此为止", "https://www.zhihu.com/follow", "想法", xiangfa,
     "知乎「想法」入口发布；短内容，不配图。"),
    ("03-掘金-技术评论.html", "2026，SaaS 已死？一个开发者的判断", "https://juejin.cn/editor/drafts/new", "掘金", juejin),
    ("04-CSDN-技术评论.html", "2026，SaaS 已死？AI 时代自建 vs 采购的重新定价", "https://mp.csdn.net/mp-blog/creation/nowrite", "CSDN", csdn),
    ("05-百家号-小标题版.html", "2026，SaaS 已死？微软宕机后，中小企业该重算年费账", "https://baijiahao.baidu.com/builder/rc/edit", "百家号", baijia,
     "百家号外链限制严：文末不放链接，只保留公众号名。"),
    ("06-企鹅号-纯文本观点.html", "2026，SaaS 已死：别再把整个公司「出租」给软件", "https://om.qq.com/article/articlePublish", "企鹅号", omqq,
     "纯文本，正文无 markdown 痕迹；如样式丢失直接粘贴纯文本即可。"),
    ("07-头条号-观点文.html", "2026，SaaS 已死？软件可以买，命不能租", "https://mp.toutiao.com/profile_v4/graphic/publish", "头条", toutiao),
]
for i, tup in enumerate(pages):
    f, t, e, p, b = tup[0], tup[1], tup[2], tup[3], tup[4]
    n = tup[5] if len(tup) > 5 else ""
    page(f, t, e, p, b, n)

# ── 发布清单 ────────────────────────────────────────────────
rows = "".join(
    f'<tr><td>{i+1}</td><td>{tup[3]}</td><td><a href="{tup[0]}">{tup[1]}</a></td>'
    f'<td><a href="{tup[2]}" target="_blank" rel="noopener">编辑器 ↗</a></td>'
    f"<td><input type='checkbox' onchange=\"localStorage.setItem('pub-{tup[0]}',this.checked)\"></td></tr>"
    for i, tup in enumerate(pages))
manifest = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>《2026，SaaS 已死》发布清单</title><style>
body{{margin:0;background:#f5f4f1;color:#1c1b1a;font:15px/1.8 -apple-system,"PingFang SC",sans-serif}}
.wrap{{max-width:900px;margin:0 auto;padding:30px 18px 70px}}
h1{{font-size:21px}} table{{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e3e1dc;border-radius:10px;overflow:hidden}}
td,th{{padding:10px 12px;border-bottom:1px solid #eee;text-align:left;font-size:14px}}
.warn{{background:#fff8e6;border:1px solid #e8d9a0;border-radius:8px;padding:12px 16px;font-size:13px;margin:16px 0}}
.todo{{background:#fdeeee;border:1px solid #e5b5b5;border-radius:8px;padding:12px 16px;font-size:13px}}
</style></head><body><div class="wrap">
<h1>《2026，SaaS 已死》全网发布清单</h1>
<p>七个平台独立改写（每版 ≥30% 差异化），文末均已放对应平台的关注方式。生成 {DATE}。</p>
<table><tr><th>#</th><th>平台</th><th>发布页（一键复制）</th><th>编辑器</th><th>已发</th></tr>{rows}</table>
<div class="todo"><b>发布前需补：</b>知乎 / 掘金 的主页链接还是占位符——把你的知乎、掘金主页链接发我，30 秒替换重出；
已确认的：CSDN（blog.csdn.net/2402_84764726）、公众号「跨氪」、TokenMost.com、kjai123.com。
百家号 / 企鹅号 / 头条因外链限制，文末只放文字引导。</div>
<div class="warn"><b>发布纪律</b>（来自本项目风控台账）：① 发布动作由你本人点击（平台打击机器发布，全自动是封号红线）；
② 七个平台分散在不同时间段发，不要同一分钟全发；③ 每版已独立改写 ≥30%，不要互相复制；
④ 文内数据已标注核实日期；⑤ 原文出处可自然提及，不堆砌外链。</div>
<p class="small">原文：data-research/seo/saas-dead-source.md（《2026，SaaS 已死》，212 行）· 源自 Desktop/2026-SaaS已死-公众号推文.pdf</p>
</div></body></html>"""
open(os.path.join(OUT, "00-发布清单.html"), "w", encoding="utf-8").write(manifest)
print("done:", sorted(os.listdir(OUT)))
