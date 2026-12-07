# 人工复核证据（2026-12-07，主会话）

对 deals.json 里 10 条记录做的人工复核：每条都重新打开官方页，把页面原文和记录逐项对照。下面是页面原文摘录（抓取时间均为 2026-12-07 12:15–12:40 北京时间，QuWork 一条用 WebBridge 渲染后读取，其余 curl 直取）。没有登录任何账号，没有调用任何 API。对应提交：40464d3、a73d6d1。

## 结论一览

| 记录 | 处置 | 依据 |
|---|---|---|
| cheapllm-beta-free | 改写（Beta 已结束） | 官方文档 + 定价页 |
| qiniu-conatus-1e8 | 待复核 → 已核验 | 官方规则页 |
| openrouter-free | 待复核 → 已核验 | 官方限额页 + FAQ + /api/v1/models |
| ernie-5.5-flash-free | 标失效、停止发布 | /api/v1/models 已无 :free 变体 |
| deepseek-speech-discount | 续证 | 价格页 + TTS / ASR 计费页 |
| blockrun-free-models | 续证 | /api/v1/models + 文档 + /free |
| ccode-free-monthly | 续证 | Free plan 文档 |
| trae-free-tier | 续证，补「邀请各 500」 | docs.trae.cn 计费说明 |
| quwork-free-points | 续证 | 官网（渲染后） |
| xfyun-spark-x26-nov17 | 续证，observed_through 改 12-07 | 官方活动页 |

## 页面原文

### cheapllm.shop — https://cheapllm.shop/docs 、https://cheapllm.shop/pricing

- 站顶公告（两页相同）：`The beta has ended. Free accounts get 25,000 input and 5,000 output tokens per hour. From 9 December 2026 prices are $0.06 input, $0.011 cached input and $0.50 output per million tokens (priority credit: 50% off).`
- 文档「Limits → Free tier」：`Free during the beta. After it, every account keeps a permanent free tier, no card: at least 5,000 input and 1,000 output tokens per hour (5,000 and 1,000 today), per account over a rolling hour. Beyond it: $0.05 per million input tokens, $0.009 per million cached input tokens and $0.42 per million output tokens.`
- 文档「Reselling」：`Free requests are for your own use only: no reselling, no proxy or pool of keys for people without their own account.`
- 定价页表格：`rate limit none`、`free tier after beta 5,000 in / 1,000 out per hour`、`card needed no`
- 文档「Models」：`GET /v1/models lists one model` → `deepseek-v4.1-flash-1017`
- 注：页面上仍残留 `Free during the beta. No card needed.`、`No rate limit, no token quota` 等旧文案，以站顶公告为准。文档写 5,000 / 1,000，公告写 25,000 / 5,000：记录按公告计当前额度、按文档计保底。

### 七牛云 Conatus — https://www.qiniu.com/ai/free-models/conatus-2026

- `2026 年 10 月 24 日 00:00 至 2026 年 12 月 31 日 23:59`
- `已登录、完成实名认证且未受风控限制的用户，可享受每日 1 亿 Token 免费额度。任意一笔大于 100 元且已到账的充值后，每日免费额度上限可提升至 10 亿 Token；多笔充值不累计。`
- `免费额度于每日 00:00（北京时间）重置。当日未使用的额度不累计至次日，不兑换、不折现。同一账号下所有 API Key 共享额度。`
- `额度用尽后会直接拒绝请求，不调用上游模型，也不会扣除账户余额、资源包、订阅额度或积分。`、`不会自动转为付费模型，也不会自动迁移到其他模型。`
- `购买资源包或订阅不计入充值门槛`

### OpenRouter — https://openrouter.ai/docs/api_reference/limits 、https://openrouter.ai/docs/faq 、https://openrouter.ai/api/v1/models

- 限额页「Rate limits → Free usage limits」：`If you're using a free model variant (with an ID ending in :free), the following limits apply:` 表格 `Credits purchased (all time) | Requests per minute | Requests per day` → `Less than 10 | 20 | 50`，`At least 10 | 20 | 1000`
- `The free_model_daily_requests field in the GET /api/v1/key response above reports the daily counter and ceiling that gate your free-model requests`；`Accounts and endpoints exempt from free-model limits, and BYOK requests, are not gated by it`；`The per-minute limit is not reported there.`
- `To absorb rounding and top-up fees, the higher daily ceiling is granted starting one credit below the table's threshold (currently 9 credits)`
- `When OpenRouter itself returns a 429 error for a free-model or key-management limit, the error response carries X-RateLimit-Limit, X-RateLimit-Remaining, and X-RateLimit-Reset headers`
- FAQ「How are rate limits calculated?」：`If you have purchased at least 10 credits, your free model rate limit will be 1000 requests per day. Otherwise, you will be rate limited to 50 free model API requests per day.`
- 注：改版后的页面里「A request counts even if it then fails」一句位于 Key-management limits 段，免费用量段没有这句话，所以记录里「失败请求也计日额」已删除。
- `/api/v1/models`：464 个模型，以 `:free` 结尾的 id 共 11 个：`~recursive/flint-latest:free`、`recursive/flint-v1.1:free`、`scaledown/toolcall:free`、`liquid/lfm-3-1.7b:free`、`particle-ai/particle-1:free`、`nvidia/nemotron-3.5-super-vl:free`、`nvidia/nemotron-3.5-lightning:free`、`nvidia/nemotron-3-ultra-550b-a55b:free`、`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`、`google/gemma-4-26b-a4b-it:free`、`google/gemma-4-31b-it:free`
- ERNIE：目录里只有 `baidu/ernie-5.5-flash-preview`（pricing.prompt `0.00000028`，付费），没有 `baidu/ernie-5.5-flash-preview:free`。

### DeepSeek — https://api-docs.deepseek.com/zh-cn/quick_start/pricing/ 、/zh-cn/guides/tts/ 、/zh-cn/guides/asr/

- 价格表「语音价格」：`限时折扣价（5 折）`；语音合成（TTS）`每 10,000 字符` 刊例价 `3元` 折扣价 `1.5元`；语音识别（ASR）`每小时音频` 刊例价 `0.78元` 折扣价 `0.39元`。页面没有截止日期。
- TTS 指南「计费」：`汉字算 2 个字符，英文字母、数字、空格等其他字符算 1 个。`
- ASR 指南「计费」：`按音频时长计费，精确到秒，不足 1 秒按 1 秒计。`

### BlockRun — https://blockrun.ai/api/v1/models 、https://blockrun.ai/docs/api-reference/models 、https://blockrun.ai/free

- `/api/v1/models`：127 个模型，`billing_mode: "free"` 的 9 个：`nvidia/nemotron-3-super-120b`、`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`、`nvidia/nemotron-3.5-lightning`、`nvidia/nemotron-3-ultra-550b`、`poolside/laguna-xs-2.1`、`nvidia/nemotron-3.5-bolt`、`nvidia/minimax-m3.1-flash`、`stepfun/step-5-preview`、`thinkingmachines/inkling-2-small`（没有 DeepSeek）
- 文档：`Open-weight models served free of charge (no x402 payment), subject to a small per-IP rate limit. The free tier auto-routes around any temporarily unavailable model`
- /free 页：`Free · 9 OSS Models`、`Free LLM API. No key. No wallet. 9 open-source models, free through BlockRun.`、`No accounts, no sign-up`

### CCode Free — https://ccode.si/docs/plans/free-plan

- `Free plan Seven open models, no card. Price $0 / month Credits $10 / month Requests ~650 Models 7`
- `Connect GitHub to access the Free plan. Sign up with GitHub, or sign up with email and connect GitHub from your account.`
- `Every 5 hours $2 Every week $5 Every month $10`；`The Free plan runs on the 7 models below.`

### TRAE — https://docs.trae.cn/ide_plans-and-billing （另看 https://www.trae.cn/pricing）

- 「积分获取 → 免费用户」表：`每月登录赠送 500 积分。当前自然月`；`新用户注册福利 一次性赠送 1500 积分。31 个自然日`；`每日签到 每天 100 积分。31 个自然日`；`邀请新用户 每成功邀请一人，邀请人和被邀请人各获得 500 积分。31 个自然日`
- FAQ：`在 TRAE，点击你的头像，然后点击菜单中的 签到 按钮，即可完成签到，获得积分。`
- 定价页：`免费 Free ¥ 0 每月 500 积分 所有功能均可免费使用 支持 2 个云端任务同时执行`

### QuWork — https://qurwork.com/ （curl 只拿到 4KB 空壳，以下为 WebBridge 渲染后的页面文字）

- `新用户注册即得 1000 积分 邀请好友每人可得 1000 积分 每日签到即得 100 积分`
- `下载客户端并注册账号 注册即得 1000 积分`
- `每邀请一位好友，你和好友各得 1000 积分 入口在客户端右上角「邀请好友获积分」 不需要额外付费，可多次邀请新用户`

### 讯飞 — https://www.xfyun.cn/activities/promotion

- 「注册即享，免费好礼」区：`注册即可领开发者权益。 MaaS 星火 X2.6 10亿 Tokens 立即领取 ›`
- 页面没有写这份注册礼的领取截止日或使用期限；页内的 12 月 31 日属于新客折扣券。

### 天翼（未恢复，仅记录所见）— https://www.teleai.com.cn/

- 首页横幅：`热门 10亿 Tokens 免费领`。首页没有活动日期、核销时限等细节，领券页需登录。记录 teleai-xing41-preview-1b8 保持待复核。

---

## 午后追加：被移出 sitemap 的 7 个平台页所涉 8 条记录（14:0x–14:3x）

背景：sitemap 的收录规则是「已核验条目为 0 且条目少于 3 的平台页不收录」（build_seo.py 的 `sm_pages` 过滤，同时给页面加 noindex）。12-06/12-07 有 8 个平台页因此被移出：华为码道一页是活动到期（正常出图，不恢复），其余 7 页的记录都是因为监控源页面有变更被标「待复核」。下面逐条重新打开官方页对照（curl 直取原文，或 webReader 读页面；MiniMax 另按官方 sitemap 找到现行页面）。没有登录任何账号，没有调用任何需要密钥的 API。本节与 deals.json 的改动同一提交入库。

### 结论一览（8 条全部恢复已核验，其中 6 条内容有改动）

| 记录 | 处置 | 依据 |
|---|---|---|
| reducto-free-150usd | 待复核 → 已核验（内容不变） | reducto.ai/pricing |
| elevenlabs-free-10k | 待复核 → 已核验（内容不变） | elevenlabs.io/pricing、/text-to-speech |
| cloudflare-workers-ai-free | 待复核 → 已核验；付费模型条件写具体 | developers.cloudflare.com/workers-ai/platform/pricing |
| livekit-monthly-2.5usd | 待复核 → 已核验；补硬上限、月重置、项目共用 | docs.livekit.io/deploy/admin/quotas-and-limits |
| opencode-go-deepseek | 待复核 → 已核验；备注改为今日可核的事实 | opencode.ai/docs/console/go.md、/inference/go/v1/models |
| 100milionseek-free-daily | 待复核 → 已核验；删「注册名额」 | 100milionseek.top/docs、/signup、/status、/terms |
| minimax-code-daily-400 | 待复核 → 已核验；来源改指文档「用量」页 | code.minimax.cn/docs/code/account/usage（中英文） |
| opencode-zen-free | 待复核 → 已核验；免费清单更新，去掉写死的个数 | opencode.ai/docs/console/models.md、/inference/v1/models |

### 页面原文

#### Reducto — https://reducto.ai/pricing

- `Standard` / `Pay-as-you-go for early-stage teams` / `Free` / `$150 in free usage`
- `Parse API`、`Extract API`、`Edit API`、`Split API`
- `After your free $150, standard rates apply.`
- 价格计算器下方：`Standard includes $150 of free usage, then list rates apply.`、`Standard accounts include $150 in free credits.`
- 注：页面 meta description 仍写 `Standard includes 15,000 free credits`，与正文不一致，以正文为准。

#### ElevenLabs — https://elevenlabs.io/pricing 、https://elevenlabs.io/text-to-speech

- 定价页 Free 档：`Free` / `$0/mo` / `Build for free` / `10k credits per month`
- 定价页 FAQ：`On ElevenCreative, Free is $0 with 10,000 credits.`、`Credits are shared across all products.`、`Text to Speech uses 1 credit per character.`
- text-to-speech 页（curl 直取 HTML 核到原句）：`The free plan is intended for personal, non-commercial use and requires attribution to ElevenLabs.`、`The ElevenLabs free plan includes 10,000 credits per month, which is enough to generate roughly 10 minutes of audio.`

#### Cloudflare Workers AI — https://developers.cloudflare.com/workers-ai/platform/pricing/ （页面标注 Last updated Nov 18, 2026）

- `Our free allocation allows anyone to use a total of 10,000 Neurons per day at no charge.`
- `All limits reset daily at 00:00 UTC. If you exceed any one of the above limits, further operations will fail with an error.`
- 表格：`Workers Free | 10,000 Neurons per day | N/A - Upgrade to Workers Paid`；`Workers Paid | 10,000 Neurons per day | $0.011 / 1,000 Neurons`
- `Some models require a paid billing method. This applies to @cf/moonshotai/kimi-k2.6, @cf/moonshotai/kimi-k2.7-code, @cf/zai-org/glm-5.2, @cf/zai-org/glm-5.3, @cf/zai-org/glm-5.3-flash, @cf/deepseek-ai/deepseek-v4-flash-0731, @cf/deepseek-ai/deepseek-v4.1-flash-1017, @cf/deepseek-ai/deepseek-v4-pro-0813, and @cf/thinkingmachines/inkling-2-small. You can access these models with either the Workers Paid plan or prepaid AI Gateway credits.`
- 记录 `daily_estimate` 引用的三行 Neurons 单价（llama-3.3-70b-instruct-fp8-fast 26668/204805、llama-3.1-8b-instruct-fp8 13778/26128、llama-3.2-1b-instruct 2457/18252）与页面价格表逐项一致。

#### LiveKit — https://docs.livekit.io/deploy/admin/quotas-and-limits/

- `For projects on the free Build plan, the included allowance acts as a hard cap — after you exceed it, new requests fail rather than incurring overage charges. Free projects also share allowances and limits across all of a user's free projects; creating additional projects doesn't increase the total. Included allowances reset on the first day of each calendar month and don't roll over.`
- `LiveKit Inference serves STT, TTS, and LLM models.`
- Metered resources 表（Free allowance 列）：`LiveKit Inference | Aggregated usage for all LiveKit Inference models, at current pricing | $2.50`
- `The monthly included allowance for LiveKit Inference is expressed in credits, measured in USD. These credits can be used for any combination of supported models. Unused credits do not roll over to the next month.`

#### OpenCode Go — https://opencode.ai/docs/console/go.md 、https://opencode.ai/inference/go/v1/models

- 套餐表：`Go | $10/month`、`Go Plus | $40/month`、`Go Teams | $20/member/month, 2-member minimum | Every member gets their own limits, $5/month higher than Go on every model`
- `The paid models you use on Go share one allowance. On Go Teams, each member has their own allowance across models.`
- `The 5-hour limit is 20% of your monthly allowance. The window starts when you first use your allowance and lasts five hours.`、`The weekly limit is 50% of your monthly allowance. It resets on Monday at 00:00 UTC.`、`Your monthly allowance resets when a new paid period starts.`
- `Each model's monthly limit shows how much usage your plan covers if you use only that model over the month.`
- `Console's Go page estimates requests per 5 hours for each model, based on typical Go usage patterns. Actual usage varies.`
- `Go will fall back to your pay-as-you-go balance after you've reached your usage limits instead of blocking requests.`、`Go Teams starts with Extra Usage on`
- `OpenCode Go is designed for OpenCode and other coding agents that produce similar types of requests.`、`Send typical coding agent traffic`
- Go 模型接口 `glm-5.3`：`"monthly_usage": {"go": 200, "go-plus": 400, "go-teams": 205}`；单价 `input.price 1.4`、`output.price 4.4`、`cache.read 0.26`
- 注：记录旧备注里 11-24 的「每 5 小时约 2,640/5,280 次」「60% 折扣 $0.56/$1.76」「Beam Free、HungerG Free、Hy4 flash Free 显示 ∞」今日文档均未见，已从备注移除；今日文档的限时免费条目是 Beam Contributor、Iceman Contributor Free、SubQ Savant 1.4 Free。

#### 100milionseek — https://100milionseek.top/docs 、/signup 、/status 、/terms

- 文档：`Each account gets 100,000,000 tokens per UTC day.`、`A finished request adds prompt_tokens + completion_tokens from the model's usage report. A stream you cancel is counted from the prompt size and the text already sent.`、`The counter resets at 00:00 UTC.`、`Up to 5 requests per account can run at the same time. One more gets 429 session_limit_reached; wait for one to finish.`、`Failed requests do not count against your allowance.`、`Model deepseek-v4.1-flash-free`
- 文档页公告（`Update · Dec 6, 2026`）：`We are hunting down multi-account farms and large-scale abusers. Free sign-ups are open, one account per person.`
- 注册页：`Email and a human check. Nothing else.`、`The key comes with 100,000,000 tokens per day.`、`Up to 5 requests at once.`、`One account per person.`、`Use an address that can receive mail. We check that its domain has a mail server before the human check.`、`One account per inbox: name+tag and dotted Gmail addresses count as the same inbox.`
- 条款：`One account per person.`、`Opening accounts to get around the daily allowance, or reselling access, ends all of them.`
- 四个页面都不再出现「名额 / slots」字样，旧记录的「注册名额按小时开放」已删（`sites.json` 里该站描述同步改）。

#### MiniMax Code — https://code.minimax.cn/docs/code/account/usage 、https://code.minimax.io/docs/code/account/usage

- 定位过程：原引用的 `features/ai-game-builder` 页今天是游戏生成器落地页，已没有签到表；按官方 sitemap 在文档「用量」页找到现行规则。
- `打开 MiniMax Code 完成每日签到即可领取积分奖励，仅限 MiniMax Code 使用（不包括 H3、H3 Image 模型）。`
- `每日签到可领取 400 积分`、`连续签到第 4 天、第 7 天，单日奖励加码至 1000 积分`、`完成一周签到，累计可领取 4000 积分`、`签到积分可累计使用，自到账之日起 30 天内有效`
- 页面列出的入口：`订阅、充值、发票和签到入口`；`具体档位、可用模型、计费和额度规则以产品内展示为准。`
- 英文页：`Daily check-ins earn 400 points`、`Check-ins on day 4 and day 7 award 1,000 points per day`、`A full week of check-ins earns 4,000 points`、`Check-in points can be accumulated and are valid for 30 days from the day they are credited`
- 连带改动：`tools/sources.json` 里该记录的监控源 `quota-review-dec05-minimax-code-daily-400` 改指向文档「用量」页，并从 `.sync-state.json` 删掉它的旧哈希（否则下一轮 sync 会把它当成页面变更再降级一次）。只改这一条 URL，`auto_verify` 仍是 false。
- 更正（14:4x）：第一版把两条旧的功能页信源从 `sources` 里换掉了，GitHub Pages 的发布闸门 `tools/source_audit.py --against <上一版 deals.json>` 当场拦下（`ERROR: minimax-code-daily-400: 丢失信源 …`）——记录里的信源只能增不能删。已改回：两条旧链接保留，标题注明「原签到表出处，12-07 复核时已不含签到表」，文档页作为新增信源。平台页只显示信源类型、不显示标题，页面内容没有变化。

#### OpenCode Console 免费型号 — https://opencode.ai/docs/console/models.md 、https://opencode.ai/inference/v1/models

- `Free-tier chat models require OpenCode; use paid models or Go from other clients.`
- 价格表零价行（Input、Output 均为 Free）：Big Pickle、Tinsel Alpha Free、Tidepool Alpha Free、Seaglass Alpha Free、Iceman Free、DeepSeek V4.1 Flash Free、Flint 40B Free、Hy4 flash Free、MiMo-V2.6-Flash Free、Nemotron 3.5 Lightning Free、Nemotron 3.5 Super VL Free、SubQ Savant 1.4 Free、Jev 1.13 Free
- `Tinsel Alpha Free is a stealth model that's free on OpenCode for a limited time. The team is using this time to collect feedback and improve the model. It's only available in certain regions.`、`SubQ Savant 1.4 Free is free on OpenCode for a limited time, with its own daily request limit. Its provider does not use your data for model training.`
- 数据政策：`Big Pickle: During its free period, collected data may be used to improve the model.`、`Tinsel Alpha Free: Not used for model training. Data is retained for 30 days.`、Tidepool Alpha Free / Seaglass Alpha Free / Iceman Free 三条均为 `During its free period, collected data is retained and used to improve the model.`、`Flint 40B Free: During its free period, collected data may be used to improve the model. Data is retained for 30 days.`、`SubQ Savant 1.4 Free: Not used for model training, but requests are retained and may be reviewed by the provider to detect misuse.`、`DeepSeek V4.1 Flash Free is free on OpenCode for a limited time. Its provider follows a zero-retention policy and does not use your data for model training.`（Hy4 flash Free 同句）
- 模型接口（110 个型号里输入、输出单价都是 0 的 12 个）：big-pickle、mimo-v2.6-flash-free、deepseek-v4.1-flash-free、iceman-free、flint-40b-free、nemotron-3.5-super-vl-free、jev-1.13-free、nemotron-3.5-lightning-free、hy4-flash-free、seaglass-alpha-free、subq-savant-1.4-free、tinsel-alpha-free。接口没有返回 tidepool-alpha-free。
- 对照旧记录：「现列 11 个」已过期；Beam Free 不在今天的 Console 价格表零价行里。按「站内不写死模型个数」改成列型号与各自限制。
