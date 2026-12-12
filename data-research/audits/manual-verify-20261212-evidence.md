# 人工复核证据（2026-12-12，补证据批）

每日核验机制上线后，机器只给带 `evidence` 原文句的记录自动续期。这一批是此前已核验、但只有数字锚点的老记录：逐条重开官方页，把能印证记录口径的原文句写进 `evidence`，核对中发现的口径变化按原文改写。
抓取方式：官方页直取（urllib/curl，UA `tokenmost-ops-verify`）；取不到正文的 JS 壳页不写入证据句。除站方自己的邀请页外没有登录任何账号，没有点击签到/领取，没有调用任何模型 API。生成时间 2026-12-12 08:57（北京时间）。

## 结论一览

| 处置 | 条数 |
|---|---|
| 续证 | 34 |
| 改值 | 13 |
| 到期归档 | 0 |
| 下架归档 | 0 |
| 暂无法核实 | 0 |

## 续证（34）

### 302ai-payg

- 来源：https://help.302.ai/docs/chang-jian-wen-ti
- 说明：官方 FAQ 中英文两页都写明 0 月费、按用量付费、先充值后扣费；英文页另写最低充值 $5
- 原文（https://help.302.ai/docs/chang-jian-wen-ti）：

  > 302.AI采用0月费、按用量付费模式。先充值，后扣费。

- 原文（https://help.302.ai/en/docs/FAQ）：

  > 302.AI does not offer monthly subscription plans and set any thresholds for our products. Pay as you go and be open to all.

- 页面上下文：

  > 的发展，也方便了企业用户自行进行定制 开放平台：所有的AI功能均提供API接入，稳定性业界领先 302.AI适用于哪些人群？ 针对个人用户，我们功能全面、更新快/按用量付费、适合尝鲜/易于分享给他人使用 针对企业用户，我们开箱即用、0开发成本/易于管理和控制成本/开源生态、支持定制化 302.AI的价格是如何计算的？ 302.AI采用0月费、按用量付费模式。先充值，后扣费。可类比为零月租的手机话费，有些功能就像通话，是按Token收费；有些功能就像短信，是按次数收费。具体费用请查看价格表。 Token是什么？ Token是AI行业的专用术语，用于衡量文本的单位，可以粗略的理解为按字数收费。根据换算，1百万个tokens相当于550000个汉字或750000个英文字符，可以查看 此文章 了解更多。 302.AI是否提供免费试用？ 是的，每个注册用户绑定手机后都可以获得


### gcp-freetier-vm

- 来源：https://docs.cloud.google.com/free/docs/free-cloud-features
- 说明：官方免费层文档（Actions 同样方式抓到的英文版）：每月 1 个非抢占式 e2-micro（us-west1 / us-central1 / us-east1）、30 GB-月标准永久性磁盘、每月 1 GB 出站数据（北美发出，目的地排除中国和澳大利亚）；限额按时长不按实例数。证据句改用英文版——中文版是按请求语言给的，Actions 上抓不到
- 原文（https://docs.cloud.google.com/free/docs/free-cloud-features）：

  > 1 non-preemptible e2-micro VM instance per month in one of the following US regions

- 原文（https://docs.cloud.google.com/free/docs/free-cloud-features）：

  > 30 GB-months standard persistent disk. 1 GB of outbound data transfer from North America to all region destinations (excluding China and Australia) per month.

- 原文（https://docs.cloud.google.com/free/docs/free-cloud-features）：

  > Your Free Tier e2-micro instance limit is by time, not by instance.

- 页面上下文：

  > ons are combined across these regions. Learn about Cloud Storage pricing . Cloud Vision 1000 units per month. Learn about Cloud Vision pricing . Compute Engine 1 non-preemptible e2-micro VM instance per month in one of the following US regions: Oregon: us-west1 . Iowa: us-central1 . South Carolina: us-east1 . 30 GB-months standard persistent disk. 1 GB of outbound data transfer from North America to all region destinations (excluding China


### suno-free-daily

- 来源：https://help.suno.com/en/articles/2524993
- 说明：官方帮助中心：免费档每天重置为 50 Song credits；另一篇写明免费档歌曲 only intended for personal, non-commercial use、按 UTC 每日补 50
- 原文（https://help.suno.com/en/articles/2524993）：

  > your Song credits reset to 50 each day

- 原文（https://help.suno.com/en/articles/2524993）：

  > Whether you use all 50 or just 10, you'll start the next day with 50 Song credits again!

- 原文（https://help.suno.com/en/articles/9601601）：

  > only intended for personal, non-commercial use

- 页面上下文：

  > ption. This happens on the same day of the month you originally subscribed. You can check your subscription details on your Account page . With the Free plan , your Song credits reset to 50 each day. Whether you use all 50 or just 10, you'll start the next day with 50 Song credits again! On a paid plan and running out of Song credits early? You can keep creating! Starting the next day, you'll re


### kiro-free-monthly

- 来源：https://kiro.dev/pricing/
- 说明：官方定价页：KIRO FREE $0 per month 50 credits
- 原文（https://kiro.dev/pricing/）：

  > KIRO FREE $0 per month 50 credits

- 页面上下文：

  >  Skip to main content Pricing Free trial: when you first upgrade to Pro, you'll get the rest of the month free, plus 500 trial credits to use within 12 months. KIRO FREE $0 per month 50 credits Open-weight models and Claude Sonnet 4.5 Download now KIRO PRO $20 per user / month 1000 credits Premium models Add-on credits ($0.04/credit) Sign up / upgrade KIRO PRO+ $40 per user / month 2000 cre


### kiro-pro-first-upgrade

- 来源：https://kiro.dev/docs/billing/upgrading/
- 说明：官方计费文档：首次从 Free 升级，当月剩余时间 Pro 免费，另得 500 试用 credits（12 个月内使用）；11-01 起施行
- 原文（https://kiro.dev/docs/billing/upgrading/）：

  > If this is your first upgrade from the Free tier, the rest of that month on Pro is free and you get 500 trial credits to use any time in the next 12 months.

- 页面上下文：

  > y. Kiro prorates your plan fee and plan credits to the second for the time left in the month. See How proration works for the formula and worked examples. Info If this is your first upgrade from the Free tier, the rest of that month on Pro is free and you get 500 trial credits to use any time in the next 12 months. See First-time upgrade from Free . Upgrading a social or AWS Builder ID account for the first time Use the following instructions to upgrade a social account or an AWS Builder ID account for the firs


### today-ai-free

- 来源：https://todayai.cn
- 说明：官网首页横幅：新用户注册即领 3亿 Tokens，畅享 3 个月 Pro 权益，基础版永久免费
- 原文（https://todayai.cn）：

  > 新用户注册即领 3亿 Tokens，畅享 3 个月 Pro 权益，基础版永久免费使用。

- 页面上下文：

  > Today AI 记忆 主动性 能力 用户故事 登录 下载 下载 新用户注册即领 3亿 Tokens 畅享 3 个月 Pro 权益，基础版永久免费 新用户注册即领 3亿 Tokens，畅享 3 个月 Pro 权益，基础版永久免费使用。 这 是 「 T o d a y 」 懂 你 所 想 ， 为 你 先 行 的 个 人 A I 助 理 Today 正在处理任务：第一印象 · 发布页视觉设计 正在处理任务：第一印象 · 发布页视觉设计 April，很高兴在这里认识你。我是「Today」。每一天都从这里开始。 我已经有点了解你了，你希望我先帮你关注什么？ Today 能帮你做些什么呢？ 整理设计工作 把旅行从计划变成现实 无负担的健


### qiniu-nemotron-ultra-free

- 来源：https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq?category=kb
- 说明：官方 Token API FAQ Q37 仍把 Nemotron 3 Ultra 550b a55b Free 列为免费模型，并说明免费模型不保证稳定性
- 原文（https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq?category=kb）：

  > Q37：Conatus Free、Nemotron 3 Ultra 550b a55b Free等免费模型

- 原文（https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq?category=kb）：

  > 免费模型主要面向用户体验，免费模型的资源保障通常弱于其他模型，无法保证稳定性

- 页面上下文：

  >  active subscription includes this model"错误？ 使用订阅套餐的api-key调用非订阅套餐内的模型ID导致的，可以在 https://portal.qiniu.com/ai-inference/subscription 查询订阅套餐可用模型范围，修改套餐支持的模型ID即可。。 Q37：Conatus Free、Nemotron 3 Ultra 550b a55b Free等免费模型是否适合用于对稳定性要求高的生产业务？ 免费模型主要面向用户体验，免费模型的资源保障通常弱于其他模型，无法保证稳定性；如需更稳定的使用体验，建议选择其他模型或使用付费模型提供的试用资源。 Q38：/v1/images/edits图片编辑接口不清楚处理最长超时时间是多久的 /v1/images/edits 为同步接口，服务侧没有公开固定的"最长处理完成时间"承诺；图片尺寸、质量及排队情况会影响耗时，


### deepseek-speech-discount

- 来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/#speech-pricing
- 说明：官方中文价格页语音价格表：刊例价 / 限时折扣价（5 折）——TTS 每 10000 字符 3元 → 1.5元，ASR 每小时音频 0.78元 → 0.39元
- 原文（https://api-docs.deepseek.com/zh-cn/quick_start/pricing/#speech-pricing）：

  > 限时折扣价（5 折）

- 原文（https://api-docs.deepseek.com/zh-cn/quick_start/pricing/#speech-pricing）：

  > 语音合成（TTS） 每 10000 字符 3元 1.5元

- 原文（https://api-docs.deepseek.com/zh-cn/quick_start/pricing/#speech-pricing）：

  > 语音识别（ASR） 每小时音频 0.78元 0.39元

- 页面上下文：

  > 。使用以下接口时会触发服务端搜索： 联网工具 、 Anthropic API 的 web_search 工具 、 Responses API 的 web_search 工具 。 文件解析与 OCR 价格 项目 计费单位 价格 文件解析 、 OCR API 每 1000 页 1.5元 语音价格 API 计费单位 刊例价 限时折扣价（5 折） 语音合成（TTS） 每 10000 字符 3元 1.5元 语音识别（ASR） 每小时音频 0.78元 0.39元 扣费规则 模型调用费用 = token 消耗量 × 模型单价；Search API 与 Fetch API 按上表价格按次计费。对应的费用将直接从充值余额或赠送余额中进行扣减。 当充值余额与赠送余额同时存在时，优先扣减赠送余额。 产品价格可能发生变动，DeepSeek 保留修改价格的


### ccode-free-monthly

- 来源：https://ccode.si/docs/plans/free-plan
- 说明：官方 Free plan 文档：7 个开源模型、不要卡、每月 $10 credits；三个刷新窗口 $2/5 小时、$5/周、$10/月
- 原文（https://ccode.si/docs/plans/free-plan）：

  > Seven open models, no card.

- 原文（https://ccode.si/docs/plans/free-plan）：

  > Price $0 / month Credits $10 / month Requests ~650 Models 7

- 原文（https://ccode.si/docs/plans/free-plan）：

  > Every 5 hours $2 Every week $5 Every month $10

- 页面上下文：

  > odels GLM 5.4 GLM 5.3 Kimi K3.1 Pro Qwen 4 Max Qwen 3.8 Max DeepSeek V4.1 Flash GLM 5.3 Flash How usage refreshes Prompt caching Billing Docs · Plans Free plan Seven open models, no card. Price $0 / month Credits $10 / month Requests ~650 Models 7 Getting the plan # Connect GitHub to access the Free plan. Sign up with GitHub, or sign up with email and connect GitHub from your account 


### blockrun-free-models

- 来源：https://blockrun.ai/free
- 说明：官方免费页：9 个开源模型免费调用，无需 key 和钱包
- 原文（https://blockrun.ai/free）：

  > 9 open-source models, free through BlockRun. No key. No wallet.

- 页面上下文：

  > e, Cursor and ChatGPT SDKs Python, TypeScript and Go, MIT All open source → Blog Request a Verified Eval → Free · 9 OSS Models Free LLM API. No key. No wallet. 9 open-source models, free through BlockRun. No key. No wallet. Six ways to call any of them. curl copy curl https://blockrun.ai/api/v1/chat/completions \ -H "Content-Type: application/json" \ -d '{ "model": "nvidia/nemotron-3.5-lightning", "messages": [{"role": 


### autodl-student

- 来源：https://www.autodl.com/docs/coupon
- 说明：官方文档「福利与活动」：新用户注册立送 30 天会员；「学生认证」：优享会员价，单次认证周期为一年
- 原文（https://www.autodl.com/docs/coupon）：

  > 新用户注册立送30天会员。

- 原文（https://www.autodl.com/docs/student/）：

  > 单次认证周期为一年有效期，过期需再次认证。

- 页面上下文：

  > 金券 优惠券 炼丹会员 学生认证 AutoDL高校合作 充值与计费 发票 API文档 API文档 API文档 容器实例Pro API 弹性部署API 维护与故障 服务协议 服务协议 AutoDL服务协议 网盘服务协议 实例自定义服务补充协议 实名认证服务协议 隐私政策 反挖矿协议 高校先用后付使用须知 福利与活动 ¶ 新用户注册立送30天会员。


### dmxapi-discount

- 来源：https://dmxapi.com/shouye.html
- 说明：官方首页「7 折优惠，小额可充」一段
- 原文（https://dmxapi.com/shouye.html）：

  > 提供 Openai 等官方价格 7 折优惠，1美金只需要人民币 5元，1美金起充。

- 页面上下文：

  > M 无上限 没有 RPM / TPM 限制，企业客户集群服务器，支持无限并发。单个 Key 和多个 Key 是一样的并发，再也不用烦恼和同事抢RPM了。 🌍 合规发票，充值即开 企业客户支持公对公付款，开具正规发票，发票项目"信息服务费"或"技术服务费"，税额6%的普票或专票。 查看发票样章 💰 7 折优惠，小额可充 提供 Openai 等官方价格 7 折优惠，1美金只需要人民币 5元，1美金起充。企业级大额客户请联系客服咨询。 三步接入： Python 例子 🔴 API接入【视频教程】 新增令牌：（令牌就是 API Key） 注册登录后，令牌菜单 > 添加令牌，生成类似： sk-********************************************** 修改代码内的Key： 在你代码中将原 Openai 的 key 换成刚才新建的令牌 key。 更换 Base URL： 


### openai-api-data-sharing-tokens

- 来源：https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai
- 说明：官方帮助中心：部分组织可就与 OpenAI 共享的流量获得每日赠送 token，是否合资格以数据共享设置页的提示为准
- 原文（https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai）：

  > Some organizations may qualify for daily complimentary tokens on traffic shared with OpenAI.

- 页面上下文：

  > ' inputs and outputs that are sent to OpenAI on enabled projects will be shared with OpenAI. Complimentary tokens on prompts and completions shared with OpenAI Some organizations may qualify for daily complimentary tokens on traffic shared with OpenAI. How do I know if I am eligible for the free tokens or if I am enrolled for the free tokens? You can see if you're eligible for the offer by going to your data sharing settings page and confirming whe


### google-startups

- 来源：https://cloud.google.com/startup/ai
- 说明：官方 AI 初创计划页（英文版）：两年内最高 35 万美元赠金（普通初创 20 万）。证据句改用英文版，同上
- 原文（https://cloud.google.com/startup/ai）：

  > Receive up to $350000 Google Cloud Credits to support your development costs over 2 years

- 原文（https://cloud.google.com/startup/ai）：

  > Up to $200000 USD in Google Cloud (up to $350000 USD for AI startups)

- 页面上下文：

  > Founded within the last five years Not yet received more than $5000 in Google Cloud credits Eligibility at the discretion of Google Cloud. Google Cloud Credits Receive up to $350000 Google Cloud Credits to support your development costs over 2 years Up to $200000 USD in Google Cloud (up to $350000 USD for AI startups)[4]: Year 1: 100% up to $100000 USD in Google Cloud credits [1] For AI-first startups: 100% up to $250000 USD in Google Cloud cred


### codex-free

- 来源：https://openai.com/codex
- 说明：官方页：Codex included in your ChatGPT plan，Plus 每周含一定用量、Pro 更高用量上限
- 原文（https://openai.com/codex）：

  > Codex is included in your ChatGPT plan.

- 原文（https://openai.com/codex）：

  > Plus Includes Codex usage for focused coding sessions each week.

- 原文（https://openai.com/codex）：

  > Pro Higher usage limits to power full workdays across multiple projects.

- 页面上下文：

  >  (opens in a new window) Login OpenAI Build anything with Codex Move faster, go further, and bring your biggest ideas to life. Trusted by top teams Get started Codex is included in your ChatGPT plan. Plus Includes Codex usage for focused coding sessions each week. ¥3000 / month Get Plus (opens in a new window) Pro Higher usage limits to power full workdays across multiple projects. ¥16800 / month


### novita-freetostart

- 来源：https://novita.ai
- 说明：官网首页：200+ models … Free to start, scales as you grow
- 原文（https://novita.ai）：

  > 200+ models and secure agent runtimes — unified under one API. Free to start, scales as you grow.

- 页面上下文：

  > onfigure the Novita base URL and the exact model ID. The API Keys guide explains authentication and key management. Everything you need to build production AI. 200+ models and secure agent runtimes — unified under one API. Free to start, scales as you grow. Get Started Power your AI applications with Novita AI's model APIs and agent sandbox. Product Model APIs Agent Sandbox Resource Talk to Sales Contact Support Pricing Docs Novi Compare Partners Affili


### deepinfra-payg

- 来源：https://deepinfra.com/pricing
- 说明：官方定价页：多数模型按 token 计费，按用量付费，无长约、无预付
- 原文（https://deepinfra.com/pricing）：

  > Most language models are priced per token, and many have a lower rate for cached input tokens.

- 原文（https://deepinfra.com/pricing）：

  > You only pay for what you use, with no long-term contracts or upfront costs for pay-as-you-go use.

- 页面上下文：

  > el Zero Shot Image Classification Docs Pricing GPUs Sandboxes Chat DeepStart DeepCluster Blog Feedback Contact sales Log in Simple Pricing, Deep Infrastructure Most language models are priced per token, and many have a lower rate for cached input tokens. Other models are mostly billed for inference execution time, and dedicated GPUs for your own models are billed by the minute. You only pay for what you use, with no long-term contracts or upfront cos


### azure-free-trial

- 来源：https://azure.microsoft.com/en-us/free/
- 说明：官方免费帐户页（en-us）：最多 30 天免费试用、20+ 项热门服务 12 个月免费量、65+ 项始终免费服务、$200 额度；中文首页按请求语言给不同内容，证据句用英文版
- 原文（https://azure.microsoft.com/en-us/free/）：

  > Pay as you go or try Azure free for up to 30 days.

- 原文（https://azure.microsoft.com/en-us/free/）：

  > Free monthly amounts of 20+ popular services for 12 months (new Azure customers only)

- 原文（https://azure.microsoft.com/en-us/free/）：

  > Free monthly amounts of 65+ always-free services

- 原文（https://azure.microsoft.com/en-us/free/）：

  > Access to full catalog of services up to free amounts and $200 credit

- 页面上下文：

  > ount types Free services Resources Next steps FAQ Locations Choose the Azure account that's right for you</h2> "> Choose the Azure account that's right for you Pay as you go or try Azure free for up to 30 days. There's no upfront commitment—cancel anytime. Pay as you go Best for customers ready to start building workloads. Free monthly amounts of 20+ popular services for 12 months (new Azure customers only)


### openai-pro-api-credits

- 来源：https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions
- 说明：官方帮助中心英文原文：Pro 100/200/500 每个账单周期 $100/$200/$500，Business 标准席每席 $20、高级席每席 $100（工作空间共享，每周期合计上限 $500）；领取前付费订阅须已生效至少 7 天，Plus 与免费试用不合资格
- 原文（https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions）：

  > The included plans are Pro 100, Pro 200, Pro 500, and eligible Business workspaces with paid Standard or Premium seats.

- 原文（https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions）：

  > Pro ($100 tier) $100 per monthly billing period Pro ($200 tier) $200 per monthly billing period Pro ($500 tier) $500 per monthly billing period

- 原文（https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions）：

  > Business Standard seats $20 per paid Standard seat, pooled for the workspace

- 原文（https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions）：

  > Business Premium seats $100 per paid Premium seat, pooled for the workspace

- 原文（https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions）：

  > Your paid eligible subscription must have been active for at least 7 days before claiming.

- 页面上下文：

  > imits . ChatGPT and API billing remain separate. For settings and charges, see Managing billing for ChatGPT and the API platform . Eligibility and availability The included plans are Pro 100, Pro 200, Pro 500, and eligible Business workspaces with paid Standard or Premium seats. Plus, free trials subscriptions do not qualify for this offer. Enterprise, Edu and legacy Codex seats are not established eligible plans or seats for this offer. Your paid eligible subscription must 


### commandcode-glyph-free

- 来源：https://commandcode.ai/pricing
- 说明：官方定价页（英文版）对比表：Glyph Cluster effective usage —— Requests cost no credits while the stealth preview lasts；各档均 Free on Glyph Cluster
- 原文（https://commandcode.ai/pricing）：

  > Free on Glyph Cluster

- 原文（https://commandcode.ai/pricing）：

  > Glyph Cluster effective usage Requests cost no credits while the stealth preview lasts

- 页面上下文：

  > 3 $ 10 on Qwen 3.8 27B $ 10 on Qwen 3.7 Max $ 10 on Qwen 3.7 Plus $ 10 on DeepSeek V4.1 Flash + 18 more models: Kimi, DeepSeek, MiniMax, Qwen, MiMo, Grok, GLM… Free on Glyph Cluster Free on Crux Alpha Free on Flint 1.1 Free on Beam 1.0 Contributor Free on SubQ Savant 1.4 Free on Muse Ember 1.1 Limited usage analytics Discord community support ✦ New GOAT $ 10 /month + processing 


### simular-box-free

- 来源：https://box.simular.ai/
- 说明：官方页：免费档一次性 5000 credits（3000+2000 两笔，各 90 天有效），4 vCPU/8 GB 盒 200 credits/小时，1000 credits=$1；S $19/月、M $39/月；连续休眠 14 天删除（付过费 30 天，S/M 不删）
- 原文（https://box.simular.ai/）：

  > Free: 5000 credits once, in two parts (3000 and 2000

- 原文（https://box.simular.ai/）：

  > each valid 90 days, on the Free box (4 vCPU / 8 GB).

- 原文（https://box.simular.ai/）：

  > 1000 credits = $1.

- 原文（https://box.simular.ai/）：

  > 4 vCPU / 8 GB: 200 credits an hour

- 原文（https://box.simular.ai/）：

  > S, $19/month: one 4 vCPU / 8 GB box that sleeps when idle, plus 5000 credits a month. M, $39/month

- 原文（https://box.simular.ai/）：

  > A box asleep 14 days in a row is deleted with its files and saves (30 days if the account has ever paid for box or Sai; never while it has an S or M plan)

- 页面上下文：

  > e by size, per second while the box is awake (4 vCPU / 8 GB: 200 credits an hour), residential IP on paid plans (10000 credits a GB) and box's own model calls. Free: 5000 credits once, in two parts (3000 and 2000; an account claimed from an agent signup gets them in the other order), each valid 90 days, on the Free box (4 vCPU / 8 GB). Pay as you go: top up from $5 (10% bonus at $20, 20% at $50); top-ups are 


### northwest-first-com-free

- 来源：https://www.northwestregisteredagent.com/domains
- 说明：官方域名页 FAQ：首个域名免费（最高 $25 价值），只要域名留在 Northwest 续费也由它承担；首单最多注册 20 个；WHOIS 隐私免费
- 原文（https://www.northwestregisteredagent.com/domains）：

  > Your first domain is free up to a $25 value and we’ll also cover your domain renewal as long as you keep your domain with us.

- 原文（https://www.northwestregisteredagent.com/domains）：

  > Your first domain is free and you can register up to 20 domains with your first order.

- 原文（https://www.northwestregisteredagent.com/domains）：

  > Your personal information stays off of WHOIS databases for free.

- 页面上下文：

  > nt and get renewal reminders well in advance. If a registry changes its wholesale rate, we'll let you know before renewal. Is my first domain really free? Yes! Your first domain is free up to a $25 value and we'll also cover your domain renewal as long as you keep your domain with us. Claim Your Domain With an independent registrar. Let's go! Search Domains Got it Company Manifesto Services Office Locations Careers Referral Affiliates Wholesale Partners Press Reviews MCP Server Lo


### dnshe-free-domains

- 来源：https://www.dnshe.com/
- 说明：官网：注册完全免费、无需绑卡；有效期默认 1 年、到期前 180 天内免费续期；支持修改 NS 托管到第三方 DNS；累计服务 10 万+ 用户
- 原文（https://www.dnshe.com/）：

  > 完全免费 ，无需绑定信用卡或提供任何付款信息

- 原文（https://www.dnshe.com/）：

  > 免费域名的注册有效期默认为 1 年 ，您可在到期前 180 天内免费续期

- 原文（https://www.dnshe.com/）：

  > DNSHE 提供的免费域名支持 修改 NS 及管理多种 DNS 记录

- 原文（https://www.dnshe.com/）：

  > 已累计服务 10万+ 用户

- 原文（https://www.dnshe.com/）：

  > .de5.net 短小精悍，极客首选。

- 页面上下文：

  > "value" : "1.1.1.1" , "ttl" : 600 }' # Response { "success": true, "id": "rec_293847" } 开始您的互联网之旅 无需等待，立即注册属于您的免费域名。 免费创建账户 常见问题 域名注册真的免费吗？需要信用卡或展示广告吗？ 是的，域名注册 完全免费 ，无需绑定信用卡或提供任何付款信息。域名由您自主管理，DNSHE 不会在您的域名或网站上 强制投放广告 。 免费域名需要续期或保持活跃吗？ 免费域名的注册有效期默认为 1 年 ，您可在到期前 180 天内免费续期 。您也可以前往 功能中心 → 域名永久升级 ，通过好友助力免费升级为 永久有效（免续期） 状态。 可以使用自己的 DNS 服务器吗？ 可以。DNSHE 提供的免费域名支持 修改 NS 及管理多种 DNS 记录，您可以将域


### kilo-gateway-auto-free

- 来源：https://kilo.ai/docs/getting-started/using-kilo-for-free
- 说明：官方文档：Auto Free（kilo-auto/free）自动路由到当前可用的免费模型；匿名用户每 IP 每小时 200 次
- 原文（https://kilo.ai/docs/getting-started/using-kilo-for-free）：

  > Kilo Code supports free models for coding and background tasks.

- 原文（https://kilo.ai/docs/getting-started/using-kilo-for-free）：

  > This is a Kilo-provided model tier that automatically routes your requests to the best available free models

- 原文（https://kilo.ai/docs/gateway/models-and-providers）：

  > Anonymous users are rate-limited to 200 requests per hour per IP address.

- 页面上下文：

  >  Cost Efficiency & Model Selection Cost Controls and Usage Safeguards Help FAQ Migrating from Cursor Troubleshooting Using Docs with Agents Using Kilo for Free Kilo Code supports free models for coding and background tasks. Where Kilo Uses Models Agentic interactions — Conversations with coding agents in IDE extensions (VS Code, JetBrains), CLI, and cloud services like Code Reviewer Background tasks — Automatic session 


### ccode-usage-credits-discount

- 来源：https://ccode.si/pricing
- 说明：官方定价页：Usage credits 对 GPT 80% off、Claude 50% off；Free 档每月 $10 用量、7 个开源模型、不要卡
- 原文（https://ccode.si/pricing）：

  > Usage credits: 80% off GPT, 50% off Claude

- 原文（https://ccode.si/pricing）：

  > Free $ 0 per month $10 of usage a month Seven open models No card

- 页面上下文：

  >  Changelog Sign in Every model, at its maker's price One key for Claude, GPT and the open models. Start free, and pay only when you need more. Free with GitHub Usage credits: 80% off GPT, 50% off Claude Nothing renews on its own Free $ 0 per month $10 of usage a month Seven open models No card Start free Starter $ 1 per month $5 of usage a month All 27 models 8 sessions at once Get Starter Pro $ 10 


### autoclaw-signup-200m

- 来源：https://autoclaw.zhipuai.cn/
- 说明：官网首页横幅：新用户注册领取福利——领取 2亿 tokens，价值 120 元
- 原文（https://autoclaw.zhipuai.cn/）：

  > 新用户注册福利 新用户注册领取福利 领取 2亿 tokens，价值 120 元

- 页面上下文：

  > 6_64） 下载 ARM 版（aarch64） 选择方案 下载体验 智谱 AutoClaw 替你干活的 AI 搭档 AutoClaw 是智谱推出的通用 AI Agent，能跨文件、浏览器和各类工具持续工作，交付可直接用于决策的报告、经过测试的软件和开箱即用的设计稿。 下载 AutoClaw 获取移动端 获取麒麟系统版 新用户注册福利 新用户注册领取福利 领取 2亿 tokens，价值 120 元 AutoClaw 智谱 Coding Plan 畅享智谱专属权益 体验 GLM 5.4，享 150% 额度 个人版 / 团队版均支持 每月登录领积分 Lite 5000 · Pro 10000 · Max 26000 Folio 社区首页设计 读一下飞书文档里的 Folio 社区 PRD，按我们的设计工作流做一版高保真的移动端首页，导出为 HTML。 处理 2m 14s Folio 首页已经做好


### opendesign-free

- 来源：https://open-design.ai/zh
- 说明：官网：基于 Apache-2.0 开源；免费版为完整桌面客户端，支持本地 Agent 和自己的 API Key，无需账号。原 sources 里的 GitHub 仓库地址现 404，补官网为官方信源（旧链接保留）
- 原文（https://open-design.ai/zh）：

  > 开源 基于 Apache-2.0 协议开源，开发过程公开

- 原文（https://open-design.ai/zh）：

  > OpenDesign —— 最佳 Claude Design 开源替代

- 原文（https://open-design.ai/zh）：

  > 免费版 完整桌面客户端，支持本地 Agent 和自己的 API Key，无需 OpenDesign 账号。

- 页面上下文：

  > ，无需 OpenDesign 账号。 下载 macOS 版  Plus、Pro、Max 使用 OpenDesign Cloud 云端模型，每月包含模型额度，并支持发布和分享链接。按量选择档位。 对比方案 团队版 项目、设计系统和插件统一在一个工作区管理，支持所有者、管理员和成员三种角色，按席位计费。 查看团队版定价 开源 基于 Apache-2.0 协议开源，开发过程公开 点个 Star 每月一个趋势点；缺失月份根据 GitHub 已核验采样插值，仅示意趋势，非逐月实测值。快照：2026-09-24 · 97852 04 05 06 07 08 09  109K GitHub Star  387 贡献者  458+ 插件  152+ 设计系统  21 Coding Agent 支持 这些团队正在用 OpenDesign 创造更多可能 查看全部客户故事 "


### github-codespaces-free

- 来源：https://github.com/features/codespaces
- 说明：官方功能页 FAQ：免费版个人账号每月 120 core hours（2 核机 60 小时）+15 GB 存储
- 原文（https://github.com/features/codespaces）：

  > GitHub will provide users in the free plan 120 core hours or 60 hours of run time on a 2 core codespace, plus 15 GB of storage each month.

- 页面上下文：

  > tHub.com accounts include a quota of free usage each month, which organizations can enable (see the next question) for their private and internal repositories. GitHub will provide users in the free plan 120 core hours or 60 hours of run time on a 2 core codespace, plus 15 GB of storage each month. See how it's balanced on the billing page . Is Codespaces available for teams and companies? Codespaces is available for teams and companies, but needs to be enabled first in an organization's settin


### cf-workers-free

- 来源：https://workers.cloudflare.com
- 说明：官方页：Free 档每天 10 万次请求、每请求 CPU 10 ms
- 原文（https://workers.cloudflare.com）：

  > Requests Free 100k / day

- 原文（https://workers.cloudflare.com）：

  > CPU Time Free 10 ms / request

- 页面上下文：

  > der a day. " Jordan Neill SVP Engineering Workers Pricing Serverless functions that run everywhere, instantly. View Compute pricing details Component Free Paid Requests Free 100k / day Paid $0.30 / million requests CPU Time Free 10 ms / request Paid $0.02 / million CPU ms Powerful primitives, seamlessly integrated Built on systems powering 20% of the Internet, Workers run on the sa


### daytona-startup-50k

- 来源：https://daytona.io/pricing
- 说明：官方定价页：初创企业最高 $50k credits；免费试用无需信用卡；全部按秒计费
- 原文（https://daytona.io/pricing）：

  > Daytona supports startups with up to $50k in credits for free

- 原文（https://daytona.io/pricing）：

  > Sign up for a free trial - no credit card required

- 原文（https://daytona.io/pricing）：

  > All billing is calculated per second.

- 页面上下文：

  > y as you go with usage-based pricing Pay as you go with usage-based pricing Unlock volume discounts as you scale Unlock volume discounts as you scale Start-ups Daytona supports startups with up to $50k in credits for free . Sign up for credits Sign up for credits Enterprise Designed for businesses that need larger limits, SSO, audit logs, or BYOC Contact Sales Contact Sales ')"> NEW Startup Program Learn More Company 


### runway-free-125

- 来源：https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details
- 说明：官方帮助中心「Free plan details」：免费档一次性 125 credits、有限模型、5GB 素材存储。该页对脚本抓取返回 403，用浏览器渲染后读取，所以证据句带 via:browser，Actions 静态抓取对不上时只算判不了
- 原文（https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details）：

  > The Free plan is designed for those looking to explore Runway's AI models before committing to a paid tier.

- 原文（https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details）：

  > The Free plan includes: 125 credits (one time) Access to a limited set of generative AI tools 5GB of asset storage

- 页面上下文：

  > illing Subscription Management Plans Free plan details Table of Contents Who is the Free plan for? What models are supported on the Free plan? FAQ Introduction The Free plan is designed for those looking to explore Runway's AI models before committing to a paid tier. With a limited, one-time credit allocation and access to a select range of models, it's ideal for testing capabilities and getting a feel for what Runway has to offer. Who is the Free plan for? The F


### quwork-free-points

- 来源：https://qurwork.com/
- 说明：官网首页（JS 渲染后读取）：新用户注册即得 1000 积分、邀请好友每人 1000 积分、每日签到 100 积分；证据句带 via:browser
- 原文（https://qurwork.com/）：

  > 新用户注册即得 1000 积分 邀请好友每人可得 1000 积分 每日签到即得 100 积分

- 页面上下文：

  > Seedance限时特惠更新 12.1起 2.0&2.5享6折｜2.0 fast5折，2.0 mini4折，免会员体验！ 新用户注册即得 1000 积分 邀请好友每人可得 1000 积分 每日签到即得 100 积分 去注册 去邀请 去签到 → 案例 产品功能 模型价格 文档 QuWork AI 对话 注册 / 登录 免费下载 一句话交代工作，剩下的交 依托 DeepSeek Harness 打造的全场景 AI 工作台，一站式实现漫剧制作、数据分析、图文视频、办公能力，支持插件化自定义拓展专属 AI 功能 DeepSeek Harness 底层框架 在线使用 QuWork AI 对话 下载 macOS（App


### manus-free-credits

- 来源：https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus
- 说明：官方帮助中心：Free Plan $0/月，每日刷新 300 credits；每天 00:00 UTC 重置为 300，未用完的不保留、不并入主余额。注册 1,000 / 入门任务 400 / 邀请 2,500 三项来自 12-08 老板产品内实读，公开帮助中心没有对应条目，维持原记录
- 原文（https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus）：

  > [Free Plan Price: $0/month] Features: Daily Refresh Credits: 300 credits provided daily for quickly answering simple questions.

- 原文（https://help.manus.im/en/articles/11711121-will-my-daily-refresh-credits-accumulate-or-reset）：

  > The daily credit balance resets to 300 at midnight Coordinated Universal Time (UTC). Unused credits from the previous 24-hour period are removed.

- 页面上下文：

  > ifferent users. Whether you are an individual user or a team user, Manus can provide you with efficient solutions. Here are the detailed contents of each plan: [Free Plan Price: $0/month] Features: Daily Refresh Credits: 300 credits provided daily for quickly answering simple questions. Concurrent Tasks: Supports 1 concurrent task. Scheduled Automations: Supports 2 Scheduled Automations. Use Cases: Suitable for individual users with low functional requirements to experience Manus's 


### deep-zhipu-coding-plan-points

- 来源：https://docs.bigmodel.cn/cn/coding-plan/overview.md
- 说明：官方文档 Markdown 原文的积分额度表：Lite 2000/10000、Pro 12000/60000、Max 28000/140000（5 小时/每周）。HTML 版在不带浏览器头的抓取下只返回页面前半段，证据句改用 .md 原文，保证 Actions 每天都能对上
- 原文（https://docs.bigmodel.cn/cn/coding-plan/overview.md）：

  > 套餐同时设有每 5 小时和每周额度上限

- 原文（https://docs.bigmodel.cn/cn/coding-plan/overview.md）：

  > | Lite 套餐 | 2000 | 10000 |

- 原文（https://docs.bigmodel.cn/cn/coding-plan/overview.md）：

  > | Pro 套餐 | 12000 | 60000 |

- 原文（https://docs.bigmodel.cn/cn/coding-plan/overview.md）：

  > | Max 套餐 | 28000 | 140000 |

- 页面上下文：

  > 额度。当套餐额度耗尽后，需要等待下一个 5 小时周期恢复额度，系统不会继续消耗您的其他资源包/账户余额。 ## 用量说明 > [!WARNING] > > 团队版用量说明，请前往 [团队版权益](https://docs.bigmodel.cn/cn/coding-plan/team.md) 查看。 ### 积分额度 套餐同时设有每 5 小时和每周额度上限，您可以在 [用量统计](https://www.bigmodel.cn/coding-plan/personal/usage) 中查看您的额度消耗进展： | 套餐类型 | 5 小时积分 | 每周积分 | | :-: | :-: | :-: | | Lite 套餐 | 2000 | 10000 | | Pro 套餐 | 12000 | 60000 | | Max 套餐 | 28000 | 1400



## 改值（13）

### claude-for-oss

- 来源：https://claude.com/contact-sales/claude-for-oss
- 说明：官方页现为「6 months of Claude Ultra」：原「Claude Max 20x（≈$1,200 价值）」「无需绑卡」「名额 1 万」页面已无，按原文去掉；资格按页面五类重写（包维护者 500+ 依赖仓 / 100+ 依赖包 / 月下载 20 万+，核心贡献者，近 12 个月 100+ 合并 PR，20+ 外部贡献者，OpenSSF criticality ≥0.4）；期满 complimentary 订阅结束，原有付费计划按原价恢复
- 原文（https://claude.com/contact-sales/claude-for-oss）：

  > 6 months of Claude Ultra on us.

- 原文（https://claude.com/contact-sales/claude-for-oss）：

  > The Claude for Open Source Program is our way of saying thank you for all your hard work, with 6 months of free Claude Ultra.

- 原文（https://claude.com/contact-sales/claude-for-oss）：

  > At the end of the 6-month period, your complimentary subscription ends.

- 页面上下文：

  >  Contact sales Try Claude Contact sales / Claude for Open Source Explore here Ask questions about this page Copy as markdown Thank you for everything you ship. 6 months of Claude Ultra on us. Open-source contributors keep the ecosystem running. The Claude for Open Source Program is our way of saying thank you for all your hard work, with 6 months of free Claude Ultra. Apply now. Who shoul

- 改动字段：quota_reviewed_at、rule、value

### deep-trae-intl-pricing

- 来源：https://www.trae.ai/pricing
- 说明：官方定价页现为 Free $0 / Pro $20/月（含 $20 使用额度）/ Pro+ $60/月 / Ultra $200/月，年付省 17%：原「Pro $10/月含 $20（花 $10 得 $20）」「年付 Pro $80」「Max $600」与页面不符（12-08 复核备注其实已写 Pro $20/月，当时没改值），按现行页改写
- 原文（https://www.trae.ai/pricing）：

  > Free $0 Start for free Auto mode only Limited usage Limited Autocomplete

- 原文（https://www.trae.ai/pricing）：

  > Pro Recommended $20 per month, auto-renews

- 原文（https://www.trae.ai/pricing）：

  > $20 usage / month Unlimited Autocomplete Up to 10 concurrent cloud tasks in TraeWork

- 原文（https://www.trae.ai/pricing）：

  > Pro+ $60 per month, auto-renews

- 原文（https://www.trae.ai/pricing）：

  > Ultra $200 per month, auto-renews

- 原文（https://www.trae.ai/pricing）：

  > monthly yearly Save 17%

- 原文（https://www.trae.ai/pricing）：

  > Autocompletion 5000 / month Unlimited Unlimited Unlimited Concurrent Cloud Tasks 2 10 15 20

- 页面上下文：

  > Pricing | TRAE - Collaborate with Intelligence Pricing Looking for enterprise solutions? Contact us via BytePlus . monthly yearly Save 17% Free $0 Start for free Auto mode only Limited usage Limited Autocomplete Get started Pro Recommended $20 per month, auto-renews To get started Auto + all models $20 usage / month Unlimited Autocomplete Up to 10 concurrent cloud tasks in TraeWork Upgrade plan Pro+ $60 per 

- 改动字段：quota_reviewed_at、rule、usd、value

### fireworks-payg

- 来源：https://fireworks.ai/pricing
- 说明：官方定价页：Serverless 按 token 付费，$0.05/1M 输入 token 起，No commitment，先买 credits 按用量扣，可设月度消费上限；原「$1 起步」在页面上找不到最低充值说明，按原文改写
- 原文（https://fireworks.ai/pricing）：

  > Serverless Pay per token · From $0.05 / 1M input tokens

- 原文（https://fireworks.ai/pricing）：

  > Call any serverless model in seconds. No commitment. Usage draws down prepaid credits.

- 原文（https://fireworks.ai/pricing）：

  > You buy credits, and usage draws them down: per token for Serverless, per GPU-second for On Demand, and per token or GPU-hour for training.

- 页面上下文：

  > Platform Nexus Inference Training Deploy on your terms. Start on shared serverless capacity, guarantee it as traffic grows, or run Fireworks inside your cloud. Serverless Pay per token · From $0.05 / 1M input tokens Call any serverless model in seconds. No commitment. Usage draws down prepaid credits. Best for: Launching fast and spiky traffic Standard, Priority, Fast, Spot and Flex modes Cached input billed at 

- 改动字段：quota_reviewed_at、value

### deep-xai-grok-code-status-r3

- 来源：https://x.ai/news/x-subscription
- 说明：x.ai 新闻页档位表：Free $0（含 Cursor 编码 agent 入门额度）/ Limited Plus $8（Grok 与 Cursor 用量更多）/ Base Premium $30（4× Plus）/ Super $100（15×）/ Ultra $200（50×）；第三方模型在 Cursor 的 Premium 及以上可用、按 API 牌价 top-up 计费。原「Plus $8 仅 Grok」与页面不符，按原文改写
- 原文（https://x.ai/news/x-subscription）：

  > Free $0 Daily access to Grok, a starter allowance for Cursor's coding agents, and standard X

- 原文（https://x.ai/news/x-subscription）：

  > Limited Plus $8/month More AI usage in Grok and Cursor, plus a checkmark, creator tools, and fewer ads on X

- 原文（https://x.ai/news/x-subscription）：

  > Base Premium $30/month The benefits of SuperGrok, Cursor Pro, and X Premium+, previously $90/month combined 4× Plus Plan Super $100/month All of the above features 15× Plus Plan Ultra $200/month All of the above features 50× Plus Plan

- 原文（https://x.ai/news/x-subscription）：

  > With the new plans, third-party models are still available in Cursor on Premium and above. Usage is billed separately at API list prices, through top-ups.

- 页面上下文：

  > n gives you Grok, Cursor, and X for roughly what a comparable standalone plan for one of those products used to cost. Plan Price What's Included Included Usage Free $0 Daily access to Grok, a starter allowance for Cursor's coding agents, and standard X Limited Plus $8/month More AI usage in Grok and Cursor, plus a checkmark, creator tools, and fewer ads on X Base Premium $30/month The benefits of SuperGrok, Cursor Pro, and X Premium+, previously $9

- 改动字段：quota_reviewed_at、value

### command-code-goat

- 来源：https://commandcode.ai/pricing
- 说明：官方定价页（Actions 同样方式抓到的英文版）：GOAT $10/月+处理费，Up to $100 in credits included；Ling 3.1 Flash / DeepSeek V4.1 Flash / GLM-5.3 Flash 各 $100、Tencent Hy3 / Qwen 3.8 27B 各 $70，另有 35 个模型。原写「29+ 模型共享」是写死的个数，按规矩去掉
- 原文（https://commandcode.ai/pricing）：

  > Up to $100 in credits included

- 原文（https://commandcode.ai/pricing）：

  > $ 100 on Ling 3.1 Flash

- 原文（https://commandcode.ai/pricing）：

  > $ 100 on DeepSeek V4.1 Flash

- 原文（https://commandcode.ai/pricing）：

  > $ 100 on GLM-5.3 Flash

- 页面上下文：

  > n Beam 1.0 Contributor Free on SubQ Savant 1.4 Free on Muse Ember 1.1 Limited usage analytics Discord community support ✦ New GOAT $ 10 /month + processing fee Up to $100 in credits included Up to ~$ 100 usage with deals Best value subscription in market. Subscribe What's included ~75K requests taste-1 model access API access Per-model allowances $ 100 on Ling 3.1 Flash $ 100 on DeepSeek


### commandcode-go-plan

- 来源：https://commandcode.ai/pricing
- 说明：官方定价页（英文版）：Go $1/月+处理费，Up to $10 in credits included、Up to ~$15 usage with deals；GLM-5.2 / DeepSeek V4.1 Flash 等各 $10。Go 档实为 $1/月付费档，原记成 via=free，按页面改成 subscribe、usd=1
- 原文（https://commandcode.ai/pricing）：

  > Up to $10 in credits included

- 原文（https://commandcode.ai/pricing）：

  > Up to ~$ 15 usage with deals

- 原文（https://commandcode.ai/pricing）：

  > $ 10 on GLM-5.2

- 原文（https://commandcode.ai/pricing）：

  > $ 10 on DeepSeek V4.1 Flash

- 页面上下文：

  >  individuals Hello, command code. From a buck a month to all-out, all-models. Swap, upgrade, or cancel — whenever. ✦ placeholder Go $ 1 /month + processing fee Up to $10 in credits included Up to ~$ 15 usage with deals A buck. Lots of code. Subscribe What's included ~9K requests taste-1 model access API via extra usage only Per-model allowances $ 10 on GLM-5.2 $ 10 on Tencent Hy3 $ 10 o

- 改动字段：quota_paid、quota_reviewed_at、usd、via

### modal-free-credits

- 来源：https://modal.com/pricing
- 说明：官方定价页 Starter 档：$30/月免费 credits、3 席位、250 容器+10 GPU 并发、1 TiB/月免费出网。原写「100 容器并发」与页面不符，按原文改
- 原文（https://modal.com/pricing）：

  > $0 + compute / month $30 / month free credits 3 workspace seats included

- 原文（https://modal.com/pricing）：

  > 250 containers + 10 GPU concurrency

- 原文（https://modal.com/pricing）：

  > 1 TiB / month free network egress

- 页面上下文：

  > 03 Completion: $0.36 per 1M tokens. Try model Contact sales Pricing plans Starter Popular Built for small teams and independent developers looking to level up. $0 + compute / month $30 / month free credits 3 workspace seats included 250 containers + 10 GPU concurrency Scheduled and Web Functions (limited) Real-time metrics and logs Region selection 1 TiB / month free network egress Get started with $30 / month free credit Get st

- 改动字段：freebies、quota_reviewed_at

### e2b-hobby-free

- 来源：https://e2b.dev/pricing
- 说明：官方定价页：Hobby 档免费，含 $100 一次性用量抵用金（另付用量成本）、10 个并发沙盒、会话最长 1 小时、磁盘 10 GiB、无需信用卡；Pro $150/月为 100 并发沙盒（原写 20）；累计启动 3B+ 沙盒（原 2B+）
- 原文（https://e2b.dev/pricing）：

  > Hobby FREE with $100 in credits (+usage costs)

- 原文（https://e2b.dev/pricing）：

  > $100 one-time usage credit Sessions up to 1 hour 10 concurrent sandboxes

- 原文（https://e2b.dev/pricing）：

  > No credit card required*

- 原文（https://e2b.dev/pricing）：

  > Sessions up to 24 hours 100 concurrent sandboxes

- 原文（https://e2b.dev/pricing）：

  > Disk (GiB) Plan Costs 10 Hobby Free 20 Pro Free

- 原文（https://e2b.dev/pricing）：

  > 3B+ sandboxes started

- 页面上下文：

  > e Book a Demo pricing Pay for What You Run. Nothing More. Free Hobby tier, and paid upgrades to cover all needs. Separate usage costs. ↓ calculate your costs ↓ Hobby FREE with $100 in credits (+usage costs) See our cost calculator $100 one-time usage credit Sessions up to 1 hour 10 concurrent sandboxes 10 concurrent sandboxes The maximum number of sandboxes that can run at the same time. Up to 8 vCPUs a

- 改动字段：freebies、quota_reviewed_at、rule、value

### replit-free-mode

- 来源：https://replit.com/pricing
- 说明：官方定价页只有 Core / Pro / Enterprise：「最多 30 小时 Free Mode 对话、60 个 Free Mode 项目、$20 更强模型抵用金」写在 Core $20/月 档位下（Pro 是 Everything in Core plus）。此前把这几项当成 Free Mode 免费额度是误读——改为付费档记录
- 原文（https://replit.com/pricing）：

  > Core $20 $18 / month, billed annually For personal projects and simple apps.

- 原文（https://replit.com/pricing）：

  > Up to 30 hours of chat on Free Mode Up to 60 projects on Free Mode $20 towards more powerful models Unlimited workspaces

- 原文（https://replit.com/pricing）：

  > Pro $100 $90 / month, billed annually For commercial and professional builds. Everything in Core plus: Even more Free Mode usage $100 towards most powerful models

- 页面上下文：

  > munity Support Partners DISCOVER Customer Stories Blog Frontier Blog Newsroom Log in Sign up Pricing Choose the best plan for you. Monthly Yearly Up to 10% off Core $20 $18 / month, billed annually For personal projects and simple apps. Up to 30 hours of chat on Free Mode Up to 60 projects on Free Mode $20 towards more powerful models Unlimited workspaces AI integrations Try now Pro $100 $90 / month, billed annually For commercial a

- 改动字段：category、freebies、quota_paid、quota_reviewed_at、rule、type、usd、value、via

### instabox-free-agent-vm

- 来源：https://instabox.sh/pricing
- 说明：官方定价页：免费档 1 台机器、5 个快照、200 GiB 存储、空闲 30 分钟暂停、单次最长连跑 120 分钟（随使用增长最高 480 分钟）；docs/pricing.md：4 vCPU/8 GiB、20 GiB 盘、100 GiB 出网/月；docs/ports.md：每台最多 16 个发布端口。原规则只写「最长连跑 480 分钟」，按原文补上 120 分钟起步
- 原文（https://instabox.sh/pricing）：

  > Plan limits: Free 1 machine, 5 snapshots, 200 GiB stored data, idle pause fixed at 30 min, max run 120 min a run, growing with use up to 480 min.

- 原文（https://instabox.sh/pricing）：

  > Sizes (vCPU/GiB): Free 4/8 only

- 原文（https://instabox.sh/docs/pricing.md）：

  > 1 machine, 4 vCPU / 8 GiB

- 原文（https://instabox.sh/docs/pricing.md）：

  > 20 GiB disk (fixed)

- 原文（https://instabox.sh/docs/pricing.md）：

  > 100 GiB egress / month

- 原文（https://instabox.sh/docs/ports.md）：

  > A machine has up to 16 published ports.

- 页面上下文：

  >  grow it (`rootDiskGiB` is `400 spec_not_allowed`). PATCH refuses fields it does not know too, so `diskGiB` there is `400 unknown_field` and nothing changes. - Plan limits: Free 1 machine, 5 snapshots, 200 GiB stored data, idle pause fixed at 30 min, max run 120 min a run, growing with use up to 480 min. Pro 500 machines, 100 running. Builder 1000 machines, 200 running. Team unlimited machines, 500 running. Paid plans choose the idle time (5-30 min in whole minutes; a part minute, below 5 or above 30


### cheapllm-beta-free

- 来源：https://cheapllm.shop/docs
- 说明：官方文档已改：DeepSeek V4.1 Flash 1017 免费额度从每小时 25,000 输入 + 5,000 输出降为 25,000 输入 + 2,000 输出（文档保底仍是 5,000 + 1,000）；新增 qwen4-35b-a3b 免费、无每小时限制、不占免费额度；免费账号并行请求 1 个。中文站（/zh/docs）同样口径。证据句取 Actions 能抓到的英文版
- 原文（https://cheapllm.shop/docs）：

  > Free accounts get 25000 input and 2000 output tokens per hour on deepseek-v4.1-flash-1017.

- 原文（https://cheapllm.shop/docs）：

  > qwen4-35b-a3b is free with no hourly limit and does not count against the free tier.

- 原文（https://cheapllm.shop/docs）：

  > Parallel requests 1 per free account, 16 with priority credit, 4 on qwen4-35b-a3b

- 页面上下文：

  > TR AR HE FA UR PS KU HI BN PA GU MR TA TE KN ML SI NE ZH ZH-TW JA KO VI TH LO KM MY ID MS TL JV SW AM HA YO IG ZU XH AF SO RW MG EO LA Sound off Get a free key Free accounts get 25000 input and 2000 output tokens per hour on deepseek-v4.1-flash-1017. qwen4-35b-a3b is free with no hourly limit. Prices: $0.06 input, $0.011 cached input, $0.50 output per million tokens. Docs Hook up in two lines. Everything on one page. OpenAI-compatible code only n

- 改动字段：rule、rule_en、value、value_en

### aihubmix-free

- 来源：https://aihubmix.com/models/free
- 说明：官方免费模型页（12-10 更新）：每个账号起初只有 10 次试用调用（无需信用卡、不过期），一次性充值 $1 起全部免费模型转为每日额度——100 次/天、10 次/分钟、100 万 Token/天，每日重置。原记录只写「有标注 Free 的模型」，漏了 10 次试用和充值前置条件，按原文补全；领取入口改指免费模型目录页（旧 pricing 链接保留在 sources）
- 原文（https://aihubmix.com/models/free）：

  > Every account starts with 10 trial calls, no credit card , and a $1 top-up switches you to permanent daily quotas.

- 原文（https://aihubmix.com/models/free）：

  > No credit card required, and trial calls never expire. Trial calls 10 total, all free models

- 原文（https://aihubmix.com/models/free）：

  > Top up once — any amount from $1 — and every free model switches to daily quotas with no expiry, reset every day. Requests 100 /day Requests 10 /min Tokens 1M /day Resets daily

- 页面上下文：

  > ll — AIHubMix covers the inference cost for all 82 models on this page, and every model answers all three protocols: Chat Completions, Messages and Responses . Every account starts with 10 trial calls, no credit card , and a $1 top-up switches you to permanent daily quotas. 82 models 25 model authors Every model $0 /M input & output Updated 2026-12-10 Before your first top-up No credit card required, and trial calls never expire. Trial calls 10 total, all free models Af

- 改动字段：quota_reviewed_at、rule、rule_en、url、value、value_en

### cleanapis-free-chat

- 来源：https://www.cleanapis.com/pricing
- 说明：官方定价页（webReader 渲染读取；直连此前 523）：免费档从每月 50 万 Token 上调为 5M Token/月（60 requests/min、全部 chat 模型、无需卡）；超额改为按各模型单价从余额扣、空余额返回 402（口径与原记录一致）；页面现写「全部 33 个模型」。原 token_quota 500,000 按官方现值改 5,000,000
- 原文（https://www.cleanapis.com/pricing）：

  > Start free with 5M tokens — no card required

- 原文（https://www.cleanapis.com/pricing）：

  > 5M tokens / month

- 原文（https://www.cleanapis.com/pricing）：

  > With an empty balance you get a clear `402` instead of a surprise invoice.

- 页面上下文：

  > ## Buy tokens, not seats Every plan unlocks all 33 models with streaming, tool calling, and vision. The only difference is how many tokens you get each month. Start free with 5M tokens — no card required ## Free Try every model with no card required. Free Forever — no card required - 5M tokens / month - 60 requests / min - All chat models - Streaming, tools & vision - Community support Run out mid-mo

- 改动字段：quota_reviewed_at、rule、rule_en、token_quota、value、value_en
