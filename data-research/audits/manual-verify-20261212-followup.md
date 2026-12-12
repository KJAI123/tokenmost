# 人工复核证据（2026-12-12，主会话）

接续批：每日核验机制上线前，对 7 条「已核验但只有数字锚点、锚点对不上」的老记录逐条重开官方页对照——多数是写法差异（页面写 200K / 1M、站内合计数页面不会出现），其中 SCNet 倍率表和 WorkBuddy 国际版确实变了。这 7 条现在都带原文证据句。
抓取方式：官方页直取（urllib/curl，UA `tokenmost-ops-verify`）；JS 壳页用老板 Chrome 的 Kimi WebBridge 自开后台标签页渲染后读取（只读，不点击不输入，读完即关）；文档站优先取 `.md` 原文。
除站方自己的邀请页外没有登录任何账号，没有点击签到/领取，没有调用任何模型 API。生成时间 2026-12-12 01:48（北京时间）。

## 结论一览

| 处置 | 条数 |
|---|---|
| 续证 | 4 |
| 改值 | 3 |
| 到期归档 | 0 |
| 下架归档 | 0 |
| 暂无法核实 | 0 |

续证 = 页面原文与记录一致，恢复已核验；改值 = 页面原文显示口径已变，按原文改写后再恢复；到期归档 = 官方页写明已结束或截止日已过；下架归档 = 官方页无法印证且只剩第三方口径；暂无法核实 = 官方页需要登录、被反爬拦截或仍是壳页，保持待复核。

### 改值（3）

| 记录 | 依据 |
|---|---|
| workbuddy-intl-pro | 官方定价文档：Pro 月付 $10，每月基础 1,000 + 奖励 1,000 Credits（合计 2,000）。今日页面没有「合资格首月 $7」的表述，按原文去掉 |
| qiniu-kimi-k3-free | 官方 Token API FAQ Q37 原文仍在列 Conatus Free、Nemotron 3 Ultra 550b a55b Free 为免费模型。中文值 12-08 已按新口径更新，英文值和英文规则还停在旧的「Kimi-K3 Free」，按中文现状改正 |
| deep-scnet-deepseek-price | 官方 Token Plan 页综合抵扣倍率表（按周调整）：DeepSeek V4.1 Flash 两个版本 0.13、V4-Flash-0731 0.20、V4-Pro-0813 0.61、Qwen3.8-Flash 0.12、GLM-5.3-Flash 0.13、GLM-5.3 1.46、Kimi-K3 3.13。原条目写「V4.1 Flash 0.23、V4 Flash 0.13」与现行表不符（12-08 的复核备注其实已写 0.13），按现行表改写 |

### 到期归档（0）

| 记录 | 依据 |
|---|---|

### 下架归档（0）

| 记录 | 依据 |
|---|---|

### 暂无法核实（0）

| 记录 | 依据 |
|---|---|

### 续证（4）

`monkeycode-referral`、`groq-free`、`regolo-core-trial`、`deep-sensenova-xiaohuanxiong`

## 页面原文

### https://monkeycode-ai.com（WebBridge 渲染后读取，5713 字）

- `monkeycode-referral`（续证）：…任务并发 云开发环境 2C / 8G 每日额度：每天 300M Token 模型范围：基础模型、专业模型、旗舰模型 每月赠送 10 万积分 更多第三方大模型 更多增强能力 订阅旗舰会员 → ▸ EARN 免费赚积分 ↗ 每邀请 1 位新用户 +5000 积分 ✓ 每日签到 每日 100 积分 # 其他社区活动 加入社区交流群 ▸ RECHARGE 充值积分 2000 积分 无折扣 ¥10 15000 积分 6.7 折 ¥50100000 积分 5.0 折 ¥25050000…
  - 对照：原监控的官方文档节点已换成 12-11《普通会员云端任务调整公告》，不再有邀请规则；改以官网首页为证据——首页「免费赚积分」区原文：每邀请 1 位新用户 +5000 积分。上限 10 人的说法出自旧文档，本轮未重读

### https://console.groq.com/docs/rate-limits（直取，5784 字）

- `groq-free`（续证）：…lama/llama-prompt-guard-2-22m 30 14.4K 15K 500K - - meta-llama/llama-prompt-guard-2-86m 30 14.4K 15K 500K - - openai/gpt-oss-120b 30 1K 8K 200K - - openai/gpt-oss-20b 30 1K 8K 200K - - openai/gpt-oss-safeguard-20b 3 1K 2K 200K - - qwen/qwen3.8-27b 30 1K…
  - 对照：官方 Rate Limits 文档 Free Plan Limits 表：openai/gpt-oss-120b 30 RPM、1K RPD、8K TPM、200K TPD——页面写 200K 而不是 200000，数字锚点对不上属写法差异，以原文证据句为准

### https://regolo.ai/pricing/（直取，12822 字）

- `regolo-core-trial`（续证）：…nt. Sign up and start building. Start Free Trial 1 month duration Full access for 30 days, then choose a plan 1M tokens per day Daily token limit to explore all features Stricter rate limits Fair usage throttling applies All Core Models Complete access to chat, embedding, and mo…
  - 对照：官方定价页 Free Trial 卡片：30 天试用、每天 1M tokens、全部 Core 模型、免绑卡——页面写 1M，以原文证据句为准

### https://www.workbuddy.ai/docs/workbuddy/pricing（直取，4826 字）

- `workbuddy-intl-pro`（改值）：…100 / month Annual subscription — $96 / year ($8 / month) $240 / year ($20 / month) $960 / year ($80 / month) Plan base credits / month 100 1000 2500 10000 Plan bonus credits / month — 1000 3000 15000 Daily check-in 25 credits / day 50 credits / day 100 credits / day 200 credits / day Monthly bonus rewards 3 …
  - 对照：官方定价文档：Pro 月付 $10，每月基础 1,000 + 奖励 1,000 Credits（合计 2,000）。今日页面没有「合资格首月 $7」的表述，按原文去掉

### https://doc.xiaohuanxiong.com/zh-hans/saas-user/user_manual/office_app/points_rules.html（直取，4351 字）

- `deep-sensenova-xiaohuanxiong`（续证）：…浣熊个人免费版、个人升级版、已申领过教育权益的用户。 一、积分类型 商汤小浣熊积分包括以下四种类型。 ※每日赠送积分 每日赠送积分是系统根据用户当前版本和权益每日提供的体验积分，领取成功后到账。 用户版本 每日赠送积分 个人免费版 300 积分/日 个人升级版 500 积分/日 每笔每日赠送积分领取后可用 7 天，含领取当天，可用至领取日后第 6 天的 24:00。 账户中同时有多笔尚未到期的每日赠送积分时，各笔按各自的到期时间清零剩余积分。 ※每月赠送积分 每月赠送积分是面向个人升级版用户提…
  - 对照：官方积分规则页原文：个人免费版每日赠送 300 积分（需手动领取，领取后含当天 7 天有效）。合计 9000 来自三项各 3000 的新人任务页（JS 应用），本轮未重读，以 12-05 核验为准；9000 是站内合计，页面不会出现这个数

### https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq?category=kb（直取，7245 字）

- `qiniu-kimi-k3-free`（改值）：…i-key调用非订阅套餐内的模型ID导致的，可以在 https://portal.qiniu.com/ai-inference/subscription 查询订阅套餐可用模型范围，修改套餐支持的模型ID即可。。 Q37：Conatus Free、Nemotron 3 Ultra 550b a55b Free等免费模型是否适合用于对稳定性要求高的生产业务？ 免费模型主要面向用户体验，免费模型的资源保障通常弱于其他模型，无法保证稳定性；如需更稳定的使用体验，建议选择其他模型或使用付费模型提供的试用资源。 Q38：/v1/images/edits图片编辑接口不清楚处理最长超时…
  - 对照：官方 Token API FAQ Q37 原文仍在列 Conatus Free、Nemotron 3 Ultra 550b a55b Free 为免费模型。中文值 12-08 已按新口径更新，英文值和英文规则还停在旧的「Kimi-K3 Free」，按中文现状改正

### https://www.scnet.cn/ac/openapi/doc/2.0/moduleapi/plans/token-plan.html（直取，4164 字）

- `deep-scnet-deepseek-price`（改值）：…20 万 tokens，输出约 170 万 tokens；综合折算约合 3500 万 tokens（因输入输出占比与缓存命中率差异较大，仅供参考，详情可查看常见问题）。 品牌 模型ID 模型能力 支持协议 综合抵扣倍率 DeepSeek DeepSeek-V4.1-Flash-1017 文本生成、深度思考 OpenAI、Anthropic、OpenAI Responses 0.13 DeepSeek DeepSeek-V4.1-Flash 文本生成、深度思考 OpenAI、Anthropic、OpenAI Responses 0.13 DeepSeek DeepSeek-V4-Flash-0731…
  - 对照：官方 Token Plan 页综合抵扣倍率表（按周调整）：DeepSeek V4.1 Flash 两个版本 0.13、V4-Flash-0731 0.20、V4-Pro-0813 0.61、Qwen3.8-Flash 0.12、GLM-5.3-Flash 0.13、GLM-5.3 1.46、Kimi-K3 3.13。原条目写「V4.1 Flash 0.23、V4 Flash 0.13」与现行表不符（12-08 的复核备注其实已写 0.13），按现行表改写
