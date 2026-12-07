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
