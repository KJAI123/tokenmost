# TM 流量管线运行日志（AutoClaw 每日自动追加，倒序查看用 tail）

> 派单定义：data-research/growth/autoclaw-pipelines.json（22 条，tools/ac_schedule.py 下发）
> 基线（12-04 实测）：近 7 完整天会话 2,391（日均 ≈342）；12-03=296，对 500/天缺口 204；100 倍目标≈日均 3.4 万
> 归因纪律：观察不当事因（growth-traffic-ops），来源拆解每周 TM19 归因

（由管线自动追加，格式：`<日期时间> <管线ID> <一行结果>`）
2026-12-04 06:52 TM14 build_guides/build_discovery/build_seo 三脚本跑通；verified.xml/sitemap.xml/llms.txt 已刷新(06:51)，rss.xml 归 sync/check 本管线不写(本地仍12-03 21:52)；线上3文件均200可达，verified/sitemap线上为06:00版，本轮重建待auto-sync部署
2026-12-04 06:53 TM14 三脚本跑通；verified.xml/sitemap.xml/llms.txt 已刷新(06:53)，rss.xml 归 sync/check 本管线不写(本地12-03 21:52)；线上3文件200可达，verified/sitemap线上仍06:00版(06:51/06:53两轮重建待auto-sync部署)
2026-12-04 08:32 TM11 15发全量只读普查：在途10条open无变化，状态变化4条——#171 merged(11-21 APPROVED, en.html落地, 累计第2发merged)、#1 closed=收录(README两行上线)、#8 closed婉拒(留issue改投路径)、#12 closed未收录；存活抽查3收录位全✅；已更新github-backlinks-log.md 12-04节
2026-12-04 11:08 TM02 提问 question/2112140036615436272 2026 年还有哪些平台可以免费领取大模型 token？
2026-12-04 11:15 TM01 邀答 1/20 question/7301065221 answer/2112119157596623982
2026-12-04 11:15 TM01 邀答 2/20 question/2040898490306389896 answer/2112121398789412549
2026-12-04 11:15 TM01 邀答 3/20 question/2021978803178619763 answer/2112123754621026511
2026-12-04 11:15 TM01 邀答 4/20 question/7846282477 answer/2112126023454282679
2026-12-04 11:15 TM01 邀答 5/20 question/2011103855119659210 answer/2112128324881347131
2026-12-04 11:15 TM01 邀答 6/20 question/2002685709492965776 answer/2112130596646413950
2026-12-04 11:15 TM01 邀答 7/20 question/14579715245 answer/2112132853714765224
2026-12-04 11:15 TM01 邀答 8/20 question/2075877364995724861 fail——发布点击后 URL 未跳 /answer，探针复核为「编辑回答」仅草稿态（服务器未收），疑当日回答频控≈7 题（与 12-03 七题日吻合）；草稿留存，发布器次日会自动清稿重试
2026-12-04 11:15 TM01 邀答 9/20 question/2062284941589753893 fail——同上（探针确认仅草稿态）
2026-12-04 11:15 TM01 邀答 10-20/20 未尝试——连续失败 2 题触发批停（发布器自带纪律），未硬闯；未见验证码/禁言等风控页；明日 TM01 轮查三态查重后自动续答余下邀请
2026-12-04 11:26 TM03 评论七卡瓦180赞实测答(question/14579715245,74字真实呼应屎山实测主题)+同时发布到想法已勾(CheckCircleFill实证)+pin落库(/people/iiii-34-88-71/pins含评论文案)+收藏平凡27赞答(计数25→26,收藏夹1008211005首条落库实证)
2026-12-04 11:45 TM04 想法已发——主题：天翼 AI 10 亿 Token 资源包券「领券≠到手，须 10 日内电脑端 0 元核销」限额陷阱（deals.json 12-03 官方核验口径，活动 12-15 止；146 字单点干货，自然提及 tokenmost.com 一次）；/people/iiii-34-88-71/pins 已验证含文案
2026-12-04 12:35 TM05 发布失败——点发布后 toast「您的账号由于存在异常行为暂时被限制使用。如需恢复，请解封账号」，按纪律立即停手不硬闯；⚠️回溯定性：今日 TM01 第8/9题「发布后未能验证」同因（账号级异常行为限制，非单纯频控）；文章本身已完备：线上草稿 zhuanlan.zhihu.com/p/2112154929418785504/edit 保留（标题+正文1093字+AI声明均就位、字数计数器同步），本地全文备份 /tmp/tm05-draft-2026-12-04.md；待老板解封申诉后原页一键重发即可；建议明日 TM01-TM04 全线降频或暂停（涉及排期调整需老板定夺，本管线不动定时任务）
2026-12-04 12:32 TM22 情报转内容弹药 3 条候选已入队——①CCode 分窗限制≠叠加误区（12-03核验）②超额行为分野：七牛云拒绝vs AWS扣费（12-04/11-18核验）③动作要求陷阱：Trae手动签到/秒悟自动登录/WorkBuddy真实对话（12-04核验）；文件 idea-2026-12-04-1/2/3.md（219/211/224字，三角度互不重复、均带来源+核实日期）
2026-12-04 12:40 运营 知乎账号被平台限制：账号页实测「你的账号由于广告营销暂时被限制使用，1天后恢复正常」（1 天临时限制，到期自动恢复，无需解封）；定性=此前连续 5 天每天 7 题带植入 + 同日提问/评论/想法/专栏连发触发；处置=TM01–05 改保守节奏并加发布前账号预检（周二/四/六 14:30 邀答≤2 题且最多 1 题植入、周一提问、周三评论、周五想法、周日专栏，每天最多一个知乎动作；DB rev4，备份 /tmp/ac-backup-20261204-123223）；待办=12-05 恢复后 TM05 存量草稿 p/2112154929418785504 优先发、原会话技术稿引用返修（p/2111996327387320680）恢复后再做
2026-12-04 13:05 运营 老板令「想法不要发了，注意一下风控」：通知中心实读违规史——11-21 三条想法被删→禁言 1 天→当晚禁言 7 天；12-04 11:51 想法被删+禁言 1 天（触发点都是想法）；处置=TM04 想法管线停用并移除定义、知乎 01/02/03/05 加冷却期（至 12-11 不提站名不放链接，DB rev5）、发布器加硬闸（单次 ≤2 题/首败即停/发布前账号预检，实测禁言期退出码 3 零发布）
2026-12-04 TM06 掘金 post/7715134039879761958 ProseMirror 自动化踩坑记：从 insertText 到 DOM 粒度操控
2026-12-04 TM07 百家号 提交成功，审核中《免费 AI 额度领了却用不上？四个常见坑，12 月初刚核实》——新稿 b5-free-credit-pitfalls.md（853字小标题版式·无链接无植入·四坑口径 12-03/12-04 官方核验：天翼领券10日内电脑端0元核销/CCode分窗≠叠加/Trae签到·秒悟自动·WorkBuddy真实对话/七牛云拒绝vs AWS扣费）；封面本地上传900×600、创作声明「采用AI生成内容」已勾；后台home投稿计数未即时刷新（仍显示5），以成功页「提交成功，正在审核中」为准；待办：次日核「已推荐」状态
2026-12-04 TM08 头条号 审核中 article/7709372980740063763《免费 AI Token 盘点：官方渠道核验（附核实日期）》——草稿箱 11-18 旧稿完善重发：正文重写 767 字（纯文本无链接无植入），口径全部换 fresh 核验（11-24 BlockRun 免Key 9款模型·cheapllm Beta 排队/QuWork 签到积分、11-26 DeepSeek 语音五折、12-03 天翼 10亿券 0元核销 12-15 止）；头条首发声明已取消（沿用 11-28 口径）、封面无封面；toutiao.com/article/7709372980740063763 公网回读全文一致 ✅；昨日数据 展现 0/阅读 0（新号第 6 天、粉丝 0）；本地稿存 data-research/seo/toutiao-daily/t8-free-token-channels.md
2026-12-04 TM12 提交 Insidr.ai https://www.insidr.ai/submit-tools/（免费表单提交成功，回执页显示 RECEIVED·Thanks, we've got it·SUBMITTED，待编辑审核；条目 TokenMost + utm_source=insidr 着陆 URL + 分类 AI Resources + 定价 Free + 联系邮箱 hello@tokenmost.com；首跑排查记录：toolify 已全付费$99、easywithai $125、dokeyai 免费需页脚互链、ai-bot.cn 微信/付费、aidirectori.es 登录制，均已绕过不提交；directory-targets.md Insidr 行已标 🔄）
2026-12-04 TM09 简书发布键仍需人工（老板登录）——实测：writer 页匿名态（cookie 仅有统计项、无 auth token、无头像），kalamu publicize「发布文章」点击（CDP+el.click+事件序列）均无弹窗无反应，与 11-28 结论一致；js1《OpenAI 替代方案》1021 字仅存于旧标签页 1136206245 的编辑器内存（note 146792036 服务器端为空壳、字数:0，12-03「自动保存」未落库），全文已备份 data-research/seo/jianshu-drafts/js1-openai-alt-1021chars-20261204.txt 与 /tmp/tm09-js1-content.txt；处置=保留旧标签页不关不导航，老板登录 jianshu 后在该页点「发布文章」即可
2026-12-04 TM15 落地页草稿 page-queue/token-too-expensive-free-alternatives.md 目标词「token 太贵了怎么办」（知乎题库同簇 3 问；1705 字·标题=搜索词形态·3 条内链带 UTM utm_source=page-queue&utm_campaign=token-too-expensive→free-ai-api.html/运营商云.html/deepseek.html；口径 12-03/12-04/11-26/11-24/11-18 核验无编造；待主会话审核后交 build 管线）
2026-12-04 16:45 运营 TM15 草稿审核通过（token-too-expensive-free-alternatives.md，逐条对照 deals.json 无编造）；TM09 发现 js1 简书稿仅存于旧标签页 1136206245 编辑器内存（服务器端 note 为空壳），全文已备份 jianshu-drafts/js1-openai-alt-1021chars-20261204.txt，标签页保留待老板登录发布
2026-12-04 TM16 英文线（轮换 b·首跑）page-queue/en-no-credit-card-free-llm-api.md 目标词「free llm api without credit card」（522 词英文卡草稿；素材=deals.json verified：BlockRun 9 模免Key 11-24、cheapllm Beta 排队/503 11-24、CCode $10 月共享三层分窗 12-03；内链 en.html 带 UTM utm_medium=en-guide；拟上线 id no-credit-card-free-llm-api，待主会话审核后由 build_guides 转 guides/*.md）
2026-12-04 TM17 GEO（首跑）样本问题「哪个平台的免费token最多 免费AI API额度对比」：Perplexity 撞 Cloudflare 安全验证按协议停手；秘塔匿名实测回答未引用 tokenmost.com（引用源=APIRank/网传免费TOKEN/awesome 清单类聚合站）→ 缺口建议落 data-research/seo/page-queue/geo-free-ai-api-citation-gap.md（free-ai-api.html 补 JSON-LD+直答段、llms.txt 加深页清单、外链引证链路把 APIRank 列入 TM16 提交候选；站内 llms.txt ✅ robots 未拦 AI 爬虫 ✅）
2026-12-04 TM18 巡检+看板（首跑）：步骤0 发布器 diff 规范副本一致、pipelines.json 21 条含 TM18 ✅；sweep CSDN ok（12-03 13:04 阅读145/赞2/藏3 等 8 篇）知乎 ok（在架 96：回答73/提问7/文章5/想法11，创作分 2,637）；dashboard_check ✓ 契约（ids 24/取数 25/css 16439B/产物 43212B）→ dashboard.html 已刷新（data updated=2026-12-04T20:01+08:00），git 未动留 auto-sync。流量日报（--end 12-05 --days 7）：昨日官方会话 195（12-04 截至 20:00，含非真人；12-03 完整日 276）| 像真人 43 | 有点击 IP 2 | 对 500 缺口 457；7 天日均官方 261 / 像真人 60 / clickIP 8 / clicks 25（7 天 interaction 合计 179：home/claim 173·comparison/claim 5·platform/claim 1）；官方会话含只抓 HTML 脚本与链接预览渲染器，不当真人口径
2026-12-04 20:2x 运营 TM16/TM17 审核采纳：英文卡草稿转正 guides/no-credit-card-free-llm-api.md（13 篇构建，sitemap 收录）；对比页补 ItemList+FAQPage JSON-LD（4 问答案与页面可见内容一致）；llms.txt 加「按问题找页面」映射节；APIRank 按 TM12 硬协议登记进 directory-targets.md（未改提示词）
2026-12-04 TM20 外链材料银行（首跑）目标 Supertools（therundown.ai，DR72，幂等核查无重复投）：实测 supertools/submit 重定向 www.therundown.ai/submit，官方规则原文=邮件 support@therundown.ai（name/URL/category/一句话描述，团队人工审，免费无墙无蜜罐；Newsletter Feature 付费位不投）→ 材料包落 data-research/seo/submission-queue/supertools-therundown-2026-12-04/（README 调研+证据 / email-draft.md 披露式可直发稿），directory-targets.md 该行备注已更新，未执行任何提交
2026-12-04 TM21 站内转化巡检（首跑，纯只读公开回归）：6 资源全 200（/、en.html、free-ai-api.html、free-cloud-servers.html、guides/、sitemap.xml）；15 入口全绿失效 0——deals.json 线上 343 条抽样 10（home 100milionseek-free-daily/teleai-xing41-preview-1b/deepseek-speech-discount、api cheapllm-beta-free、cloud serv00/instabox/oracle、en 3 条）HEAD/GET 非 4xx/5xx，coupon 口令 2 条（siliconflow-signup 12 位、zai-subscribe-coupon 10 位）码在页 200，guides 前 3 页 200；无失效不触发 HANDOFF 同步
2026-12-05 TM14 订阅源与 SEO 基础刷新：build_guides（13 篇，新增 xunfei-claude-code/zhipu-weekly）→ build_discovery（静默 OK）→ build_seo（free-cloud-servers 21 条；platform/ 154 页 + llms.txt/llms-full.txt + sitemap 82 URL）全绿；verified.xml/sitemap.xml/llms.txt 时间戳已刷至 12-05 06:00 ✅，rss.xml 按设计不在本管线（owner=sync/check），线上 rss.xml lastBuildDate 已是 12-05 00:00 GMT 新鲜版、最新 item 同日——线上同步正常；观察项：线上 sitemap 98 loc vs 本地 build 82（疑服务器 check.py 另含 guides 等页），非本管线失败，留主会话核对口径；无 git 操作
2026-12-05 TM11 轮查「无变化」：在途 10 发全 open（#19/#44/#205/#98/#527/#2827/#2333/#136/#83/#63），0 新 review，#205 仍为已知 comments=2/reviews=1；收录位存活抽查 3/3（ai-megalist README L895 行+tools/tokenmost.md 200、awesome-ai-coding README L144 en.html 行、wool-gathering L19-20 两行）；github-backlinks-log.md 未动
