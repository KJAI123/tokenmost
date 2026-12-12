# 人工复核证据（2026-12-12，主会话）

对 deals.json 里 147 条非已核验的已发布记录逐条复核：每条都重新打开官方页面，把页面原文和记录逐项对照。
抓取方式：官方页直取（urllib/curl，UA `tokenmost-ops-verify`）；JS 壳页用老板 Chrome 的 Kimi WebBridge 自开后台标签页渲染后读取（只读，不点击不输入，读完即关）；文档站优先取 `.md` 原文。
除站方自己的邀请页外没有登录任何账号，没有点击签到/领取，没有调用任何模型 API。生成时间 2026-12-12 01:37（北京时间）。

## 结论一览

| 处置 | 条数 |
|---|---|
| 续证 | 86 |
| 改值 | 29 |
| 到期归档 | 5 |
| 下架归档 | 7 |
| 暂无法核实 | 20 |

续证 = 页面原文与记录一致，恢复已核验；改值 = 页面原文显示口径已变，按原文改写后再恢复；到期归档 = 官方页写明已结束或截止日已过；下架归档 = 官方页无法印证且只剩第三方口径；暂无法核实 = 官方页需要登录、被反爬拦截或仍是壳页，保持待复核。

### 改值（29）

| 记录 | 依据 |
|---|---|
| agentscope-qwenpaw-free | 官方平台页（渲染读取）：One-Click Deploy——Get isolated workspace upon registration，Memory/Skills/MCP 配置保存、重部署自动恢复，首次成功部署 QwenPaw 得 200 Credits，标注 Free。现行页面未再出现「Beta」字样，条目去掉「Beta 期」 |
| baseten-starter-30 | 官方初创计划页：入选最高 $25,000（专用部署/训练）+ $2,500（Model APIs）。官网定价页已无 credit/trial/free 任何表述，$30 新工作空间试用金仅第三方口径——条目改以官方可证部分为主，$30 降入注记 |
| hf-spaces-free-cpu | 官方 Spaces 文档已改口径：只有静态 Spaces 对所有人免费；Gradio/Docker Spaces 创建需付费档（个人 PRO、组织 Team/Enterprise），信誉良好的免费个人账号仍可托管最多 2 个 ZeroGPU Gradio Space；CPU Basic 2 vCPU/16GB 无小时费 |
| kimi-cache | 价格页已拆成按模型入口：官方首页标 K3 输入 ¥20/输出 ¥100/缓存写入 ¥20/缓存命中 ¥2；缓存文档给 K3.1 Pro 为 5 分钟档写入 ¥13、1 小时档 ¥26、命中 ¥1.3。原条目的「写入 ¥40」未在 K3 行直接看到，改写为直接可证的数字 |
| kimi-filefree | 官方 API 参考「上传文件」页写明：单文件上限 100 MiB、按组织总存储量限制默认 10 GiB、文件解析服务限时免费；价格说明页同样写文件相关接口限时免费。12-08 的「100 MiB 已不再标注」需要更正 |
| monkeycode-daily | 官方首页：基础会员 ¥0 永久免费，1 个任务并发、云开发环境 1C/4G、仅基础模型、不赠送积分；免费赚积分=每邀请 1 位新用户 +5000、每日签到每日 100。官方文档《普通会员云端任务调整公告》：自 2026-12-11 起普通会员无法新建云端任务，已有任务 14 天后自动回收。原「新户赠 5,000 初始积分」在现行官方页面未见（首页写明基础会员不赠送积分），按现行口径改写并换额度 |
| ohmygpt-referral | 官方价目表零价行：GLM-4.7-Flash、GLM-4.6V-Flash、OhMyGPT Mock 输入输出均免费（128K），Gemini Decision 1 与 Jev 输出免费。推荐返利「双方各 $20」自 12-07 起三次复核均未在官方页面找到（/aff 404，价目页无 refer/invite 字样），条目改以官方可证的零价行为主、移除 $20 |
| opencode-go-deepseek | 官方 Go 页：Go $10/月、Go Plus $40/月，GLM-5.3 月上限 Go $200 / Go Plus $400 不变；官方更新日志写明 Go Teams 的 2 成员起订只到 2026-12-08，现在单人起订 |
| opencode-zen-free | 官方价格表零价行（12-12）：Big Pickle、Muse Ember 1.1 Free、Tidepool Alpha Free、Seaglass Alpha Free、Iceman Free、DeepSeek V4.1 Flash Free、Flint 1.1 Free、Hy4 flash Free、MiMo-V2.6-Flash Free、Nemotron 3.5 Lightning Free、Nemotron 3.5 Super VL Free、SubQ Savant 1.4 Free、Jev 1.13 Free；Tinsel Alpha Free 已不在表中，Flint 40B Free 变为 Flint 1.1 Free |
| qoder-efficient-zero-credits | 官方活动页：付费用户（含个人 Lite/Pro/Pro+/Ultra 与 Teams、Enterprise 席位）选 Efficient 不扣 Credits，倍率由 0.1x 降到 0.0x，2026-09-03 14:00 SGT 起、结束待通知。原条目写的「0.3×→0×」「Pro 试用用户」「Service Account 不参加」与现行页面不符，已按原文更正 |
| tokenrouter-free-ds41flash | 官方模型页（渲染读取）：deepseek/deepseek-v4.1-flash-1017-free 输入/输出均 $0.0000、标注 Free（Self-hosted Inference），支持 OpenAI 兼容 /v1/chat/completions；页面注明免费算力容量有限、不保证服务稳定性与并发，未写截止时间。规则按原文改写（去掉旧的匿名探测描述） |
| deep-windsurf-devin | 官方定价页：Free $0 档含轻量额度、有限模型可用、不限 inline edits 与 Tab 补全；现行页面只写 Limited model availability，未再点 SWE 型号 |
| workbuddy-invite-reward | 官方邀请活动页（经站方邀请链接渲染读取）：每邀一位好友最高得 650 积分——好友开始使用（首次注册并完成一次对话或任务）你得 50、好友得 2,000；好友活跃满 3 天你再得 100；好友首次付费升级你得 500、好友得 500；另有分享产物得 30 积分。原条目「奖励金额待核实」按原文补齐 |
| zcode-idle-tasks | 官方「闲时任务」文档（记录原地址 404 后找到的新地址）：闲时通道自动执行不消耗套餐额度；需登录 ZCode 并连接有效的 Z.ai 或 BigModel Coding Plan，支持个人和团队 |
| xiaomi-mimo-code | 官方 GitHub 仓库 XiaomiMiMo/MiMo-Code 为公开仓库、MIT 许可、终端 TUI 形态；「基于 OpenCode 二次开发」本轮未在官方仓库页看到，已从条目移除并补挂仓库为信源 |
| qianfan-signup | 千帆官方「新用户免费额度」表在：指定模型各 100 万 tokens、3 个月有效，仅抵扣预置模型在线推理。条目里写死的「17 个模型」改为列型号（站内不写死模型个数） |
| deep-comate-autofree-r2 | 官方价格页（渲染读取）：专业版 Pro 免费Auto-Free模式 150k tokens/h；旗舰版 Max ￥199/月含 100000 积分/月，「免费Auto-Free模式限时不限量 至12月31日」，平时 500k tokens/h；均注明无模型额度时自动切换。按原文改写，去掉旧口径里的原价与「首注赠 ¥10」 |
| deep-comate-signup | 官方价格页（渲染读取）：个人标准版 Free 免费、首次注册赠送 5000 积分；专业版 Pro ￥59/月含 25000 积分/月，旗舰版 Max ￥199/月含 100000 积分/月。原条目的「首注赠 ¥10 模型额度」来自旧版官方域文章，现行价格页已是 5000 积分——按现行口径改写并替换额度 |
| zhipu-flash-free | 官方定价表输入输出均为「免费」的行：文本 GLM-4.7-Flash / GLM-4-Flash-250414 / GLM-Z1-Flash，视觉 GLM-4.6V-Flash / GLM-4V-Flash / GLM-4.1V-Thinking-Flash，另有免费的 CogView-3-Flash 图像档；条目里写死的「8 款」改为列型号 |
| zhipu-signup | 官方活动页「活动五：推荐有礼」：经专属邀请链接注册并完成实名认证，邀请人与被邀请人均得 2000 万 GLM-4.5-Air Tokens，被邀请人另得 2500 万 Tokens 新用户礼包；规则原文补进条目 |
| siliconflow-freemodels | 官方价表零价行：GLM-Z1-9B-0414、Hunyuan-MT-7B、PaddleOCR-VL-1.5、bge-m3、bge-reranker-v2-m3、bge-large-en/zh-v1.5，图片 Kolors 免费；更新公告写 XingChenAGI 3 款语音识别自 12-14 00:00 起计费、XingChenGSR-V1.0 于 12-25 下线，已补进规则 |
| ant-bailing-monthly-10 | 官方域名已迁到 ant-ling.com（原 bailing.antgroup.com 解析失败）。官方《百灵计量计费服务升级说明》原文：原每日 50 万 Token 免费额度停止按日发放，改为每月 1 日向新计费平台的计费账户发放 1 张 10 元 Token 抵扣券，仅限发放当月使用、月末到期不结转；当月 1 日之后才升级的账户当月不补发。条目改挂官方文档为来源并补全规则 |
| ant-bailing-new-20 | 同一官方文档常见问题第 8 条原文；文档另写明升级礼包的 20 元消费券适用于全部模型、自实际到账之日起 60 天内有效、仅可抵扣模型调用消费。条目改挂官方文档为来源并补全规则 |
| deep-xunfei-claude-code | 官方文档 2.2 节给 Claude Code 配置路径与 Anthropic 兼容端点，FAQ 写明 Claude Code、OpenClaw、Cursor、OpenCode 均可接入；4.1.4 节限定额度只能用于编程工具的交互式编码场景——补进规则 |
| doubao-daily-quota | 官方三期规则原文在：双端（豆包电脑版/豆包工作电脑版）进度打通、奖励不重复；每笔赠额自发之日起 30 天有效、先到期先消耗、不提高每日或单次上限；每日签到每天 1 次。官方规则把任务清单与奖励数值交给活动页面展示，条目里的 200/50 是 11-19 本机活动页实测——规则里把这一点写明 |
| deep-bailian-limited-free | 官方价格页逐个对照：deepseek-r1-distill-qwen-1.5b 限时免费、facechain-facedetect 限时免费；decision-model-preview 北京/新加坡均标限时免费且注 2026-12-14 下线；「目前仅供免费体验、免费额度用完后不可调用」的模型远不止原条目写的 11 款（qwen-audio-turbo/latest、qwen2-audio-instruct、qwen-audio-chat、wanx-x-painting、image-instance-segmentation、wanx-virtualmodel、virtualmodel-v2、shoemodel-v1 等）——去掉写死的款数 |
| deep-bailian-newuser-quota | 官方新人免费额度文档原文在：仅北京地域、需实名、有效期 90 天、主子账号共享、各模型独立不互通、建议开用完即停。逐池脚本核对价格页：原 55 个池全部仍标 100 万 Token；另有 glm-5.4、qwen4-35b-a3b、qwen3.8-omni-flash、qwen-audio-3.1-understanding 四个模型新标 100 万——补进池清单，文案不再写死模型个数 |
| modelscope-free-infer | 官方 limits.md 与 magicube/intro.md 原文逐句对照：非商业、勿用于高并发/SLA 线上任务、须绑阿里云实名账号、并发动态限速、魔粒三档扣减（0.5/1/2）、旧模型会下架；魔粒短期 24 小时/长期 90 天，基础登录 200/日、绑阿里云另 50/日且当日有效，另写明用魔粒前须验证邮箱。两页仍未公布固定每日调用次数。/v1/models 当日 42 个模型——标题去掉写死的模型个数 |
| modelscope-gpu-free | 官方编辑部《魔搭平台免费资源 list》（2026-10-20 更新，渲染读取）：免费云端写代码入口为「我的 Notebook」，注册魔搭并绑定阿里云账号即可免费获取算力（具体额度在页面图片里，文本未给数字）；创空间 CPU 资源完全免费，GPU 需获 xGPU 资格。原条目的 36 小时 GPU/100 小时 CPU、AMD 叠至 1000+ 小时、edu 学生专属算力只见于第三方文章或官方页图片，未采信——按官方可证口径改写，额度池去掉未核实的 36 小时 |

### 到期归档（5）

| 记录 | 依据 |
|---|---|
| fiimeopc-token | 红包活动按条目原注 11 月下旬到期；官方站为 JS 壳无法直核，按到期处理 |
| modelscope-amd-gpu-100h | 官方活动页（渲染读取）：当前进行中的是「开发者激励计划 2.0」（报名截止 2026-12-31，玩法为体验魔搭热门大模型、分享实践赢算力），本条对应的 1.0（注册 AMD 开发者计划得 100 小时 GPU 等）已标「已结束」；官方编辑部文章《领取指南》也仍挂在站上。2.0 规则另述，未按本条口径收录 |
| zhipu-hangzhou-personal-discount | 官方规则页写明 12 月 9 日 20:00 结束审核、23:59:59 前购买，现已过期；补上可解析的截止日并归档 |
| volc-k27-alias-warning | 针对 10-28 模型下线的一次性提醒，事件早已过去；信源页现为无关文档壳页，无法复核——按过时提醒归档 |
| ecom-token-store-1111 | 双 11 电商货架活动，条目自注「1111 窗口限时」「拼多多补贴延至 11 月底」；窗口已过，信源页为壳——按活动结束归档 |

### 下架归档（7）

| 记录 | 依据 |
|---|---|
| aimlapi-startup-10m | 12-12 复核：官方站未见 Startup Plan 免费 1000 万 Token 的表述，原 Startups 页 404；单源线索未获官方印证 |
| deep-fitten-free | 12-12 复核：官网首页挂出产品近期调整公告，页面已无个人免费/终身免费表述，免费口径无法核实，下架归档（如产品恢复需重新核验） |
| zenmux-gifts | 12-12 复核：官网未见「注册送 Gifts」表述，仅有邀请有礼与保险补偿，单源线索未获官方印证 |
| unicom-cloud-6m | 12-12 复核：仅公众号渠道单源，官方活动页两次均未找到，未核验先发布，下架归档 |
| workbuddy-growth-credits-expiry | 12-12 复核：产品内预告类线索，公告地址 404，未核验且生效日 12-01 已过，下架归档 |
| loomy-signup-bonus | 12-12 复核：额度口径仅来自第三方文章与其专属兑换码，官方页面未见积分规则，未核验先发布，下架归档 |
| stepfun-75d | 12-12 复核：官方文档各页均无免费体验档位或关闭通知正文，生效时间与领取状态无法核实，条目不含可核实的免费额度口径，下架归档（如需恢复以登录后套餐页为准） |

### 暂无法核实（20）

| 记录 | 依据 |
|---|---|
| ace-music-daily-20 | 官方站 ace-step.ai 返回 525（源站 SSL 握手失败）无法直核；唯一可读来源是第三方 AIHOT，其 12-11 口径为「每天可生成 4 首歌」，与本条「10 首」不一致。保持待复核 |
| agentrouter-signup | 官方站仍是 WAF/滑块验证壳页（359 字无可读规则），额度来自第三方实测文章；不代解验证码，保持未核验 |
| google-ai-studio | 官方定价页为 JS 壳（60 字），静态抓取读不到（待 webReader 复试） |
| google-student | /students 现重定向到 Google 账号登录页，学生 12 个月免费是否仍开放无法印证；保持待复核至截止日 |
| kimi-subscribe-invite | 活动页为 JS 壳，且属付费订阅后的邀请发奖（站长邀请渠道）；12-08、12-12 两次均未见助力活动入口，保持未核验 |
| deep-minimax-mplan | 官方 M Plan 页为 JS 壳（801 字），补充包价格表读不到（待 webReader 复试） |
| minimax-code-daily-400 | 官方「M Plan 与积分」文档 12-11 改版后正文只剩订阅套餐说明，签到 400 积分/第 4、7 天 1000 的表述已不在页面上；M Plan 页为 JS 壳。保持待复核 |
| perplexity-education-pro | 官方学生页 403（反爬），12-08 起两次未能直核（待 webReader 复试） |
| comet-free | 官方页 403（反爬）；邀请奖励活动现状仅第三方口径（待 webReader 复试） |
| poe-daily-points | 官方站 403（反爬），12-08 起两次未能直核；每日积分口径来自第三方（待 webReader 复试） |
| vultr-trial-250 | 官方站 Cloudflare 反爬，12-08、12-12 两次未能直核；条款仍为第三方指南口径（待 webReader 复试） |
| wps-lingxi-daily | 官方页为 JS 壳（5 字节），唯一来源是第三方 AIHOT，官方口径未直核 |
| zcode-daily-1e8 | 产品内邀请活动，未登录落地页不展示奖励；两次复核均无公开证据，保持未核验 |
| deep-intern-inkpoint | 官方 Token Plan 页面为 JS 壳（21 字），「每月免费基础包 10,000 墨点」来自 11-26 老板账号实测流水，未登录无法复看；保持待复核 |
| qwen-app-5h-limit | 无官方规则页，5 小时上限来自 10-29 老板客户端截图实测；chat.qwen.ai 为壳页，无法复核 |
| tencent-ima-daily | 官网为 JS 壳（154 字），唯一来源是第三方 AIHOT，每日签到 50 算力未获官方页面印证 |
| xinghuo-signup | HTTP 文档只写「领取免费额度」未点名 Spark Lite 长期免费，产品定价页为壳页（待 webReader 复试） |
| deep-xunfei-39-crash | 事故类风险情报，来源为媒体报道（条目自注官方公告原文缺失）；按收录纪律只作避雷存档，不转已核验 |
| anti-charge-checklist | 站内汇编的四条避雷提醒，没有单一官方页可对照（来源是 smzdm 日报）；其中第②条与百炼官方「免费额度用完即停」文档一致，其余各条需拆成独立信源才能转已核验 |
| doubao-pro-invite | 官方邀请页静态与浏览器渲染后都只剩应用壳（36 字，「30 天免费体验套餐」标题不再出现在可读文本里）；官方三期规则页写的是额度重置机会，不是 30 天体验套餐。11-19 浏览器直核过标题，本轮无法续证 |

### 续证（86）

`100milionseek-free-daily`、`amd-token-factory`、`aws-freetier-ec2`、`aws-activate`、`anthropic-credits`、`deep-anthropic-code-limits-r4`、`deep-anthropic-sub-credits-r4`、`deep-claude-pro-max`、`deep-cerebras-free-trial`、`cline-free-tier`、`cline-pass-deepseek`、`cloudflare-workers-ai-free`、`deep-codegeex-free`、`cohere-trial`、`deep-cursor-x-subscription`、`dify-selfhost`、`digitalplat-dpdns-free`、`drex-monthly-5usd`、`elevenlabs-free-10k`、`experiential-core-free`、`fastgpt-free`、`freellmapi-router`、`deep-copilot-ai-credits`、`github-copilot-free`、`google-antigravity-cli-free`、`ibm-watsonx-lite`、`kimi-voucher`、`deep-kimi-membership`、`lightning-ai-studio-free-cpu`、`moss-api-quickstart`、`moss-api-vision-beta`、`moss-live-11-launch`、`azure-startups-5k`、`mistral-free`、`nvidia-nim`、`opendesign-reset-card-invite`、`oracle-cloud-always-free`、`deep-qoder-cn-free`、`deep-qoder-cn-paid`、`qoder-cn-new-user-task-rewards`、`deep-qoder-daily-credits`、`qoder-qwen-offpeak-discount`、`sambanova-free`、`somark-oxr-free-api`、`trae-free-tier`、`vercel-ai-gateway-free-credits`、`vikasit-nova-free`、`deep-zhipu-trialplan-r7`、`zed-pro-trial-5usd`、`zed-student-10usd`、`freepi-terminal-free`、`deep-laozhang-pricing`、`llm7-free-token`、`qiniu-conatus-1e8`、`qiniu-invite-3m`、`officeace-daily-100`、`teleai-xing41-preview-1b`、`ecloud-tianyi-25m`、`xiaomi-mimo-free5`、`xiaomi-mimo-refer`、`xiaomi-mimo-tokenplan`、`wx-miniprogram-growth-1b`、`autoclaw-invite-fission`、`deep-zhipu-coding-plan-points`、`deep-zhipu-flash-correction-r7`、`deep-zhipu-taobao-resale-warning`、`zhipu-pinhaomo`、`deep-volc-coding-plan`、`deep-volc-collab-reward`、`deep-volc-free-quota`、`siliconflow-referral`、`siliconflow-signup`、`miao-wu-daily-2000`、`catpaw-meituan`、`workbuddy-free`、`tencenthub-deepseek-search-billing`、`tencenthub-signup`、`deep-xfyun-spark-freepack-r6`、`xfyun-offpeak`、`deep-xunfei-coding-plan`、`deep-xunfei-token-plan`、`xfyun-spark-x26-nov17`、`deep-lingma-qoder-merge-r7`、`aliyun-yungongkaiwu-student`、`deep-bailian-pricing`、`electronhub-free-weekly`

## 页面原文

### https://100milionseek.top/docs（直取，5308 字）

- `100milionseek-free-daily`（续证）：…ft today:", response.headers.get("x-quota-remaining")); OpenAI-compatible · streaming · tools Daily allowance Each account gets 100000000 tokens per UTC day. A finished request adds prompt_tokens + completion_tokens from the model's usage report. A stream you cancel…
  - 对照：官方 Docs/注册页/状态页/条款四页均写每账号每天 1 亿 tokens、最多 5 并发、每人一个账号；12-12 起的调价公告只涉付费 pass

### https://marketplace.dify.ai/plugins/amdtokenfactory/amdtokenfactory（直取，2622 字）

- `amd-token-factory`（续证）：…models free APIs for Dify Install AMD Token Factory Author: Letian Kang · Contact: [email protected] Overview AMD Token Factory provides open-model APIs on AMD GPUs with a daily free quota —no GPU setup required. The service supports OpenAI- and Anthropic-compatible APIs. This plugin uses the Open…
  - 对照：Dify 官方市场插件页：每日免费额度（示例账号 1 USD/天、每日重置、20 请求/分钟，实际因账号而异，看 Model Usage）。与条目「$1/天（插件页）」一致；补挂该页为信源

### https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html（直取，2132 字）

- `aws-freetier-ec2`（续证）：…1 , sc1 , gp2 , and gp3 AMIs marked Free tier eligible Check for AMIs marked Free tier eligible . Usage limit Receive USD $100 sign-up credit and earn up to $100 in additional credits. Free Tier duration Your Free Tier lasts for 6 months from the date you created your account, or when your cr…
  - 对照：EC2 免费层文档、AWS Free Tier 页/FAQ/条款三处一致：开户 $100 + 活动最多 $100，6 个月或用完为止

### https://aws.amazon.com/startups/credits/（直取，9998 字）

- `aws-activate`（续证）：…ly using your AI agent Play How today’s startups build for tomorrow Move from prototype to production faster. Apply for up to $200000 in AWS Activate Credits, with additional credits available for AI startups ready to scale. Find the right tier for you AWS offers pro…
  - 对照：官方页：Activate Portfolio（Pre-Series B）最高 $200,000，需合作机构 Org ID

### https://platform.agentscope.io/（WebBridge 渲染后读取，16739 字）

- `agentscope-qwenpaw-free`（改值）：…ment. Get isolated workspace upon registration Memory, Skills, MCP configs saved Auto-restore on redeployment Get 200 Credits on your first successful QwenPaw deployment Free Registration Together, we make the QwenPaw community better Thanks to every contributor — every line of …
  - 对照：官方平台页（渲染读取）：One-Click Deploy——Get isolated workspace upon registration，Memory/Skills/MCP 配置保存、重部署自动恢复，首次成功部署 QwenPaw 得 200 Credits，标注 Free。现行页面未再出现「Beta」字样，条目去掉「Beta 期」

### https://platform.claude.com/docs/en/about-claude/pricing（直取，31231 字）

- `anthropic-credits`（续证）：…t uses on a specific model, count it with Token counting and that model’s ID. Are there free tiers or trials? The Claude API has no free tier or self-serve trial, and new accounts don’t include free credits. To get started, do one of the following: Buy credits on the Bil…
  - 对照：官方定价页「Are there free tiers or trials?」节原文仍在：无免费层/自助试用，新账号不含免费赠金

### https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work（直取，8356 字）

- `deep-anthropic-code-limits-r4`（续证）：… with Claude Code, before needing to wait for your limit to reset. Paid plans have two types of usage limits: a session limit that resets every five hours, and weekly limits that reset once every week. Your usage is affected by several factors, including the length and complexity of…
  - 对照：官方帮助中心：付费计划有每 5 小时会话限额与每周限额，claude.ai/Claude Code/Claude Desktop 共用同一限额；另一篇写明设置了 ANTHROPIC_API_KEY 时 Claude Code 走 API 计费
- `deep-claude-pro-max`（续证）：…an send to Claude, or how long you can work with Claude Code, before needing to wait for your limit to reset. Paid plans have two types of usage limits: a session limit that resets every five hours, and weekly limits that reset once every week. Your usage is affected by several factors, including the length and complexity of your conversations, the fe…
  - 对照：官方帮助中心原文；同页写明已验证的 Ultra 账号没有 5 小时限额

### https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers（直取，9337 字）

- `deep-anthropic-sub-credits-r4`（续证）：…y for annual plans), with no rollover Payment method for Claude Platform Not required API credit amounts Plan Monthly credit Max $100 USD Ultra $200 USD Team, Standard seat $20 USD per seat* Team, Premium seat $100 USD per seat* Discounted Team plans (Nonprofit, Scientists) Same as Team: $20 USD pe…
  - 对照：官方页金额表原文：Max $100、Ultra $200、Team 标准席 $20/高级席 $100，全队共池上限 $500

### https://www.baseten.co/talk-to-us/startup-program/（直取，1989 字）

- `baseten-starter-30`（改值）：…ion. If you are accepted into the program, you will get direct access to Baseten's platform and free credits. Up to $25000 for Dedicated Deployments or Training and up to $2500 for Model APIs. Apply today and stay focused on building products while we handle the complexities of infrastructure and mod…
  - 对照：官方初创计划页：入选最高 $25,000（专用部署/训练）+ $2,500（Model APIs）。官网定价页已无 credit/trial/free 任何表述，$30 新工作空间试用金仅第三方口径——条目改以官方可证部分为主，$30 降入注记

### https://www.cerebras.ai/inference（直取，13934 字）

- `deep-cerebras-free-trial`（续证）：…ce offers flexible, transparent pricing designed for everyone—from startups to global enterprises. Free Trial Get started with $5 in free credit after creating an account. Prototype prompts, agents, and real-time apps before you spend a dollar. Get API Key Developer Self-serve pa…
  - 对照：官方 Inference 页 Free Trial 原文

### https://cline.bot/pricing（直取，2804 字）

- `cline-free-tier`（续证）：…t GitHub Color theme System Light Dark © 2026 Cline Bot Inc. All rights reserved. Simple, transparent pricing Cline is free for individual developers. Pay only for AI inference on a usage basis - no subscriptions, no vendor lock-in. Trusted by developers and leaders at Frequently asked questions Is Cli…
  - 对照：官方定价页：个人开发者免费，只付模型推理用量，可自带 API Key 或用 Cline provider

### https://cline.bot/cline-pass（直取，4701 字）

- `cline-pass-deepseek`（续证）：…e provider gives access to a wider list of models, with pay-as-you-go API rate. How much does ClinePass cost? ClinePass costs $9.99/month. Additional processing fees may apply. Can I cancel? Yes. You can cancel through your account settings before the next renewal. You keep access thro…
  - 对照：官方页：$9.99/月（促销期后恢复标准价），用量为标准 API 速率上限的 2–5 倍，含 Z.ai/Moonshot/DeepSeek/MiniMax/MiMo/Qwen

### https://developers.cloudflare.com/workers-ai/platform/pricing/（直取，15692 字）

- `cloudflare-workers-ai-free`（续证）：…nd. Workers AI is included in both the Free and Paid Workers plans and is priced at $0.011 per 1000 Neurons . Our free allocation allows anyone to use a total of 10000 Neurons per day at no charge . To use more than 10000 Neurons per day, you need to sign up for the Workers Paid plan . On Workers Paid, yo…
  - 对照：官方定价文档：每天 10,000 Neurons 免费，00:00 UTC 重置；部分模型需付费计费方式

### https://marketplace.visualstudio.com/items?itemName=aminer.codegeex（直取，6679 字）

- `deep-codegeex-free`（续证）：…ob/main/evaluation/utils.py#L14 即刻开始免费使用CodeGeeX Get started now！Free！ CodeGeeX在主流IDE平台，以插件产品的形态提供给所有开发者免费使用。 CodeGeeX is available for free to all developers as a plugin product on your IDEs. 在 VSCode 和 JetBrains IDEs 、HBuilderX、Open VSX插件市场搜索“ CodeGeeX ”即可； 前往官网获取更多信息 Go to the Official WebSite For …
  - 对照：VS Code 官方市场（发布者 Zhipu AI）条目原文：插件对所有开发者免费

### https://docs.cohere.com/docs/rate-limits（直取，6915 字）

- `cohere-trial`（续证）：…such as Command A Reasoning. Please contact sales@cohere.com if you intend to use those models in production. Trial keys (and prod keys on newer Chat model variants) are limited to 1000 API calls a month. Chat API (per model) Model Trial rate limit Production and evaluation rate limit Command A+ 20 req / min Cont…
  - 对照：官方 rate limits 文档原文

### https://cursor.com/pricing（直取，4188 字）

- `deep-cursor-x-subscription`（续证）：…Premium checkmark Less timeline ads Enhanced creator tools Advanced Analytics Premium $ 30 /month Get Premium Everything in Plus, and: 4x more usage compared to Plus AI features Grok Bot Latest Grok models Make stunning AI images & videos Code & app hosting AI code review Cl…
  - 对照：cursor.com 现为 Grok 定价页（SpaceXSI）：Plus $8 / Premium $30 / Super $100 / Ultra $200，用量为 Plus 的 4/15/50 倍，第三方模型单独计费

### https://dify.ai/pricing（直取，8786 字）

- `dify-selfhost`（续证）：… only in Chat apps) Unlimited Log History No Dify API Rate Limit Sandbox For trying out Dify's core features. Free Start for Free 200 message credits Message credits are provided to help you easily try out different models from OpenAI, Anthropic, Gemini, xAI,…
  - 对照：官方定价页 Sandbox 档原文：200 message credits

### https://raw.githubusercontent.com/DigitalPlatDev/FreeDomain/main/README.md（直取，3780 字）

- `digitalplat-dpdns-free`（续证）：…eDomain setup to general DNS, website, email, operations, and advanced topics. --- ### 🌟 Trusted by Thousands With over 500000 domains already registered, DigitalPlat FreeDomain is a trusted choice for individuals and organizations alike. Join our growing communi…
  - 对照：官方 GitHub 仓库 README：已注册 50 万+ 域名，后缀列有 .DPDNS.ORG/.US.KG/.QZZ.IO/.XX.KG/.QD.JE（各后缀是否开放注册需看 Dashboard）；星标数改写为「20 万+」不再写死

### https://console.nace.ai/docs/drex/reference/pricing（直取，18720 字）

- `drex-monthly-5usd`（续证）：… if it meets these rules: The signup balance expires 3 months after sign-up. Unspent funds expire after that. The monthly allowance is $5. The first one arrives one month after sign-up, then one every month on the same day. Each expires at the next…
  - 对照：官方价表：月赠 $5（首笔在注册满月后到，不结转）；注册赠金价表现为 $5.00（注册后 3 个月内有效）

### https://elevenlabs.io/pricing（直取，8835 字）

- `elevenlabs-free-10k`（续证）：…2 kbps, 44.1kHz 25 FAQs How much does each ElevenCreative plan cost and what is included? On ElevenCreative , Free is $0 with 10000 credits. Starter is $6 per month with 30000 credits, Creator $22 with 121000, Pro $99 with 600000, Scale $299 with 18…
  - 对照：官方定价页：Free 档 10,000 credits/月

### https://www.experientiallabs.ai/pricing（直取，5836 字）

- `experiential-core-free`（续证）：… with no per-token charge within plan limits. Clef is a decision endpoint. Free core models share one pool of 10 RPM, 250K TPM and 1M input and output tokens a day, reset at 00:00 UTC. Is Free really free? Free is $0/month. We verify your card with a $1 hold. It drops off automatically withou…
  - 对照：官方定价页：Free 档每天 100 万输入输出 tokens、10 RPM/250K TPM；验卡为 $1 预授权、自动释放

### https://fastgpt.cn/price（直取，981 字）

- `fastgpt-free`（续证）：… Tiếng Việt 🇹🇭 ไทย 🇮🇩 Bahasa Indonesia 🇲🇾 Bahasa Melayu 定价 选择更适合你的版本 免费使用或升级更高的套餐 云服务 私有部署 按月 按年 支付10个月，畅享一年！ 免费版 ¥0/月 核心功能免费试用 100 AI 积分 600 组知识库索引 1 个团队成员 10 个 Agent 3 个 知识库 30 天对话记录保留 30 QPM 免费使用 基础版 ¥99/月 解锁 FastGPT 完整功能 4000 AI 积分 6000 组知识库索引…
  - 对照：官方定价页（中英一致）：免费版 100 AI 积分、10 个 Agent、3 个知识库、30 QPM

### https://raw.githubusercontent.com/tashfeenahmed/freellmapi/main/README.md（直取，27136 字）

- `freellmapi-router`（续证）：# FreeLLMAPI **10.1 billion tokens per month. 87 free LLM providers. 1313 free model endpoints. One OpenAI-compatible endpoint.** Aggregate free tiers from dozens of providers, plus custom OpenAI-compatible chat, embedding, image, and au…
  - 对照：官方仓库 README：聚合免费层的本地路由，工具本身免费；站内 5 次实测为 11-21 记录，不宣称全部提供方可用

### https://docs.github.com/en/copilot/get-started/plans（直取，25167 字）

- `deep-copilot-ai-credits`（续证）：…hat's included with each paid plan. Plan Price per month Base credits Flex allotment Total monthly AI credits Copilot Pro $10 USD 1000500 1500 Copilot Pro+ $39 USD 3900 3100 7000 Copilot Max $100 USD 10000 10000 20000 Copilot Free and Copilot Student b…
  - 对照：GitHub Docs：Pro 1000 基础 + 500 Flex = 1500 AI credits/月，1 credit = $0.01

### https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing（直取，22082 字）

- `github-copilot-free`（续证）：… Copilot Student both have an allowance of AI credits and access to models through auto model selection only. Copilot Free includes 2000 code completions per month and Copilot Student includes unlimited code completions. If you use everything included in your plan, you can…
  - 对照：GitHub Docs：Copilot Free 每月 2000 次代码补全，Chat 按 AI credits 额度、仅自动选模

### https://antigravity.google/docs/plans（直取，9166 字）

- `google-antigravity-cli-free`（续证）：…it a request to cancel your trial and switch to a paid plan (see How do I upgrade to a paid Google AI plan? ) Free and Google AI Plus users (not on Google AI Pro or Ultra plans) receive the following benefits: A meaningful quota, refreshed weekly A weekly rate limit Access to Gemini 4 Hydrogen The baseline rate limits are primarily determined by availabl…
  - 对照：官方 Plans 文档：Free 与 Google AI Plus 用户享有按周刷新的额度与周限流

### https://huggingface.co/docs/hub/spaces-overview（直取，16505 字）

- `hf-spaces-free-cpu`（改值）：…tatic HTML. If you select “Gradio” as your SDK, you’ll be navigated to a new repo showing the following page: Static Spaces are free for everyone. Gradio and Docker Spaces run on compute and require a paid plan to create: PRO for personal accounts, Team or Enterprise for organizations. Free personal accounts in good standing can…
  - 对照：官方 Spaces 文档已改口径：只有静态 Spaces 对所有人免费；Gradio/Docker Spaces 创建需付费档（个人 PRO、组织 Team/Enterprise），信誉良好的免费个人账号仍可托管最多 2 个 ZeroGPU Gradio Space；CPU Basic 2 vCPU/16GB 无小时费

### https://www.ibm.com/docs/en/watsonx/saas?topic=cloud-watsonxai-runtime-plans（直取，9074 字）

- `ibm-watsonx-lite`（续证）：…e 100 1000 3000 Deployment time to idle 1 day 3 days 3 days Foundation model inferencing (1000 tokens = 1 RU) 300000 tokens per month Billed in RU for token usage Billed in RU for token usage (1000 tokens = 1 RU) Rate limit per plan ID 2 inference requests per second 8 in…
  - 对照：IBM 文档 Runtime 服务计划表：Lite 档基础模型推理 300000 tokens/月（1000 tokens=1 RU）、限 2 次推理请求/秒；官方定价页为反爬壳页

### https://platform.kimi.com（直取，2659 字）

- `kimi-cache`（改值）：…的 3 万亿级模型（2.8 万亿参数）；原生支持视觉理解，100 万 token 上下文窗口，面向长程编程、知识工作和深度推理等前沿智能场景而设计。 输入 ¥20.00 / MTok 输出 ¥100.00 / MTok 缓存写入 ¥20.00 / MTok 缓存命中 ¥2.00 / MTok 官方工具即插即用 无论场景繁简，官方工具集都能无缝衔接——稳定与便捷的双重保障，开箱即用 查看文档 联网搜索 Web Search 联网搜索工具使大模型可以调用最新资讯，引用权威来源，让结果可验证，更前沿…
  - 对照：价格页已拆成按模型入口：官方首页标 K3 输入 ¥20/输出 ¥100/缓存写入 ¥20/缓存命中 ¥2；缓存文档给 K3.1 Pro 为 5 分钟档写入 ¥13、1 小时档 ¥26、命中 ¥1.3。原条目的「写入 ¥40」未在 K3 行直接看到，改写为直接可证的数字

### https://platform.kimi.com/docs/api/files-upload（直取，13154 字）

- `kimi-filefree`（改值）：…he platform could not complete the request. Retry later.", "request_id": "req_01h455vb4pex5vsknk084sn02q" } } 单文件大小上限为 100 MiB，超限时返回文件过大错误。文件个数不再受限，改为按组织总存储量限制，默认 10 GiB。文件解析服务限时免费，请求高峰期平台可能会有限流策略。 支持的格式 文件接口支持以下格式： .pdf 、 .txt 、 .csv 、 .doc 、 .docx 、 .xls 、 .xlsx 、 .ppt 、 .pptx 、 .md 、 .d…
  - 对照：官方 API 参考「上传文件」页写明：单文件上限 100 MiB、按组织总存储量限制默认 10 GiB、文件解析服务限时免费；价格说明页同样写文件相关接口限时免费。12-08 的「100 MiB 已不再标注」需要更正

### https://www.kimi.com/help/kimi-api/api-free-trial（直取，2455 字）

- `kimi-voucher`（续证）：…常见问题 帮助中心 Kimi API与企业合作 免费测试权益 免费测试权益 Kimi 开放平台为新注册用户提供免费测试额度，让你在正式使用前充分体验平台能力。 赠送规则 适用对象 ：国内手机号注册的新用户。 赠送金额 ：注册即赠送 15 元代金券 。 领取条件 ：完成实名认证后发放。 有效期 ：代金券自发放之日起 3 个月 内有效，过期自动失效。 代金券使用说明 代金券自动应用于 API 调用消耗，无需手动激活。 代金券余额优先于充值余额扣减。 可在控制台「费用…
  - 对照：帮助中心原文：国内手机号新用户注册即赠 15 元代金券、实名后发放、3 个月有效；平台财务文档写可用于 K3.1 Pro 与 K3（帮助中心另写不可用于 K3，两处口径不一，条目已如实标注）

### https://www.kimi.com/code/docs/kimi-code/membership（直取，3362 字）

- `deep-kimi-membership`（续证）：…enCode Codex Hermes Agent On this page 会员权益 📢 新套餐发布 Kimi 会员新套餐正式发布，定价不变。新套餐详情见 Kimi Code 套餐购买页 。新会员 取消每周额度限制 ，仅保留每 5 小时的滚动频率窗口；Go 档无 coding 额度，Plus 及以上档位可使用 Kimi Code。老套餐会员不受影响，档位名称、额度规则与自动续费均维持原样。新老套餐的规则差异见下方 套餐档位 对比。 概述 Kimi Code 是 Kimi 会员权益 中面向开发者的智能编程服务，随 Kimi 会员订阅一同提供，与 …
  - 对照：官方会员权益页原文：新会员取消每周额度限制、仅留 5 小时滚动窗口，Go 档无 coding 额度，老会员不受影响

### https://lightning.ai/pricing（直取，10001 字）

- `lightning-ai-studio-free-cpu`（续证）：…get SOC 2, HIPAA and 24/7 support. Run 1 Studio free 24/7*. No credit card. No commitments. Get started free *Free Studios run 24/7 but require restart every 4 hours. No restrictions in Pro or higher. CPU GPU TPU Clusters 1 2 4 8 Default (CPU) 16 GB Free Large (CPU) 32 GB $0…
  - 对照：官方定价页：可免费运行 1 个 Studio、无需信用卡，每 4 小时需重启；Default (CPU) 16 GB 标为 Free

### https://platform.moss.cn/en/docs/models（直取，5015 字）

- `moss-api-quickstart`（续证）：…hot: nex-n2.6-2026-11-05 Multimodal language model · Text, images, and video → Text POST /v1/chat/completions Input (cache miss) CNY 0.48 / 1M tokens 9.60 credits / 1M tokens Input (cache hit) CNY 0.138 / 1M tokens 2.76 credits / 1M tokens Output CNY 1.68 / 1M tokens 33.60 credits / 1M tokens ✓ — MOSS-TTS-2.0-Flash-Preview…
  - 对照：官方模型表：Nex-N2.6 输入（未命中）¥0.48、缓存命中 ¥0.138、输出 ¥1.68 / 1M tokens，与条目一致；站内公告限时 6 折预计 12 月 14 日结束、恢复原价计费，已补进规则
- `moss-api-vision-beta`（续证）：…rts audio up to 60 minutes · Audio → Text POST /v1/audio/transcriptions CNY 1.20 / hour 24 credits / hour ✓ ✓ MOSS-VL-1.0 Beta snapshot: moss-vl-1.0-2026-07-08 Multimodal understanding model, Beta · Text instructions + image/video → Text POST /v1/responses Free for a limited time 0 credits — — MOSS-VL-Rea…
  - 对照：官方模型表：MOSS-VL-1.0 Beta（/v1/responses）与 MOSS-VL-Realtime-1.0 Beta（WebSocket /v1/realtime）均标 Free for a limited time、0 credits，未列结束日期
- `moss-live-11-launch`（续证）：…eration New Realtime interaction New Model name Description Pricing Limited-time offer Streaming output Async MOSS-Live-1.1 Free for a limited time snapshot: moss-live-1.1-2026-12-03 Realtime voice and video conversation model that listens while it speaks, …
  - 对照：官方模型表：MOSS-Live-1.1（快照 2026-12-03）标 Free for a limited time、0 credits/分钟；结束时间仍按条目推算的 12-16 12:00

### https://learn.microsoft.com/en-us/startups/microsoft-for-startups/program-faqs（直取，7333 字）

- `azure-startups-5k`（续证）：…ne: Standard program benefits: The initial $200 credit milestone is available for up to 90 days from sign-up. After business verification, the $5000 milestone is available for up to 180 days while your startup works toward the next milestone. If the applicable requirements aren't met within those pe…
  - 对照：Microsoft Learn 原文：初始 $200 档最长 90 天，完成企业验证后 $5000 档最长 180 天

### https://docs.mistral.ai/admin/billing-usage/usage-limits（直取，6085 字）

- `mistral-free`（续证）：…ion link link Your Mistral plan defines the included monthly usage and limits available to your Organization. Free mode includes a monthly allowance for trying Vibe and Studio, but no API usage. You can create API keys in Studio › API keys arrowUpRight . Model requests made with these keys, such as cha…
  - 对照：官方文档 Plan, usage, and limits 节原文仍在

### https://monkeycode-ai.com（WebBridge 渲染后读取，5713 字）

- `monkeycode-daily`（改值）：…任务并发 云开发环境 2C / 8G 每日额度：每天 300M Token 模型范围：基础模型、专业模型、旗舰模型 每月赠送 10 万积分 更多第三方大模型 更多增强能力 订阅旗舰会员 → ▸ EARN 免费赚积分 ↗ 每邀请 1 位新用户 +5000 积分 ✓ 每日签到 每日 100 积分 # 其他社区活动 加入社区交流群 ▸ RECHARGE 充值积分 2000 积分 无折扣 ¥10 15000 积分 6.7 折 ¥50100000 积分 5.0 折 ¥250500000 积分 4.0 折 ¥1000 …
  - 对照：官方首页：基础会员 ¥0 永久免费，1 个任务并发、云开发环境 1C/4G、仅基础模型、不赠送积分；免费赚积分=每邀请 1 位新用户 +5000、每日签到每日 100。官方文档《普通会员云端任务调整公告》：自 2026-12-11 起普通会员无法新建云端任务，已有任务 14 天后自动回收。原「新户赠 5,000 初始积分」在现行官方页面未见（首页写明基础会员不赠送积分），按现行口径改写并换额度

### https://build.nvidia.com（直取，1350 字）

- `nvidia-nim`（续证）：…Introducing NemoClaw Safe agent execution. Control access. Protect data. Build a Claw Use Inference Endpoints Free inference with leading models nvidia nemotron-3.5-super-vl-120b-a12b nvidia nemotron-3.5-lightning-30b-a3b moonshotai kimi-k3.1-pro nvidia …
  - 对照：官方 build.nvidia.com 首页原文「Free inference with leading models」，列 nemotron-3.5-lightning-30b-a3b、kimi-k3.1-pro 等；按账号速率限流，无固定月赠额

### https://www.ohmygpt.com/pricing（直取，55379 字）

- `ohmygpt-referral`（改值）：…x Input $0.024752 Output $0.2475 Text Image Context 128K 30-day uptime — Text Image $0.024752 $0.2475128K — — GLM-4.7-Flash zhipu/glm-4.7-flash Input Free Output Free Text Context 128K 30-day uptime — Text Free Free 128K — — GLM-4.7-FlashX zhipu/glm-4.7-flashx Input $0.0825 O…
  - 对照：官方价目表零价行：GLM-4.7-Flash、GLM-4.6V-Flash、OhMyGPT Mock 输入输出均免费（128K），Gemini Decision 1 与 Jev 输出免费。推荐返利「双方各 $20」自 12-07 起三次复核均未在官方页面找到（/aff 404，价目页无 refer/invite 字样），条目改以官方可证的零价行为主、移除 $20

### https://opencode.ai/console/go（直取，5904 字）

- `opencode-go-deepseek`（改值）：… $60 $180 Go: $60; Go Plus: $180 GPT-5.6 Luna 2050 8200 Go: 2050; Go Plus: 8200 $15 $60 Go: $15; Go Plus: $60 GLM-5.3 2640 5280 Go: 2640; Go Plus: 5280 $200 $400 Go: $200; Go Plus: $400 Hy4 2710 10800 Go: 2710; Go Plus: 10800 $60 $240 Go: $60; Go Plus: $240 MiniMax-M3 3210 9620 Go: 3210; Go Plu…
  - 对照：官方 Go 页：Go $10/月、Go Plus $40/月，GLM-5.3 月上限 Go $200 / Go Plus $400 不变；官方更新日志写明 Go Teams 的 2 成员起订只到 2026-12-08，现在单人起订

### https://opencode.ai/docs/console/models/（直取，33569 字）

- `opencode-zen-free`（改值）：…the prices per 1M tokens , with image models priced per image and video models priced per second where noted. Model Input Output Cached Read Cached Write Big Pickle Free Free Free - Muse Ember 1.1 Free Free Free Free - Tidepool Alpha Free Free Free Free - Seaglass Alpha Free Free Free Free - Iceman Free Free F…
  - 对照：官方价格表零价行（12-12）：Big Pickle、Muse Ember 1.1 Free、Tidepool Alpha Free、Seaglass Alpha Free、Iceman Free、DeepSeek V4.1 Flash Free、Flint 1.1 Free、Hy4 flash Free、MiMo-V2.6-Flash Free、Nemotron 3.5 Lightning Free、Nemotron 3.5 Super VL Free、SubQ Savant 1.4 Free、Jev 1.13 Free；Tinsel Alpha Free 已不在表中，Flint 40B Free 变为 Flint 1.1 Free

### https://go.open-design.ai/（直取，20288 字）

- `opendesign-reset-card-invite`（续证）：…l access. Monthly Yearly Up to 60% off Monthly equivalent · billed yearly 30% off 20% off $ 8 /mo $10 20% off 1st mo, then $10/mo $ 7 /mo $10 $84 1st yr, then renews at $120/yr Total monthly credits, up to $220 Subscribe now No unlimited m…
  - 对照：官方 Go 页：Go 首月 $8、之后 $10/月，月额度上限 $220；Go Plus 首月 $16、之后 $20/月、上限 $310

### https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm（直取，20540 字）

- `oracle-cloud-always-free`（续证）：…e VM.Standard.E2.1.Micro shape , which has an AMD processor. OCI Ampere A1 Compute instances (Arm processor): All tenancies get the first 1500 OCPU hours and 9000 GB hours per month for free for VM instances using the VM.Standard.A1.Flex shape , which has an Arm processor . For Always Free tenancies…
  - 对照：Oracle 官方 Always Free 文档原文：所有租户每月前 1500 OCPU 小时、9000 GB 小时免费（VM.Standard.A1.Flex），Always Free 租户等效 2 OCPU、12 GB

### https://help.aliyun.com/zh/lingma/account-and-subscription（直取，3856 字）

- `deep-qoder-cn-free`（续证）：…o / Pro+） 个人订阅档位 个人订阅当前提供两档付费规格，规格之间在 Credits 配额与目标场景上有差异，账号体系、购买路径与升级流程一致： 规格 订阅周期 定价 Credits 体验版（原社区版） - 免费 为期 2 周的专业版试用及 300 Credits 专业版（Pro） 按月订阅 ¥59 / 月 每月限额 2000 Credits 高级版（Pro+） 按月订阅 ¥169 / 月 每月限额 6000 Credits 说明：个人 Pro 与 Pro+ 均通过同一 Qode…
  - 对照：阿里云帮助中心与 docs.qoder.cn 计费说明两处一致：体验版免费，含 2 周 Pro 试用及 300 Credits
- `deep-qoder-cn-paid`（续证）：…间在 Credits 配额与目标场景上有差异，账号体系、购买路径与升级流程一致： 规格 订阅周期 定价 Credits 体验版（原社区版） - 免费 为期 2 周的专业版试用及 300 Credits 专业版（Pro） 按月订阅 ¥59 / 月 每月限额 2000 Credits 高级版（Pro+） 按月订阅 ¥169 / 月 每月限额 6000 Credits 说明：个人 Pro 与 Pro+ 均通过同一 Qoder CN 账号在 Qoder.com.cn 下单，Credits 在 Qoder…
  - 对照：阿里云帮助中心：Pro ¥59/月 2000 Credits，Pro+ ¥169/月 6000 Credits

### https://docs.qoder.cn/events/task-rewards（直取，6951 字）

- `qoder-cn-new-user-task-rewards`（续证）：…，方可领取奖励。 北京时间 2026 年 11 月 20 日 12:00 起，首次注册 Qoder CN 的个人版用户，可在 Qoder CN 桌面端参加新人福利活动。完成对应的功能体验任务后，即可领取奖励。 本次推出的「18 元咖啡/奶茶免单卡」与「10 元天猫超市卡」两项奖励数量有限，先到先得。达标后请及时前往「Qoder CN 桌面端-权益中心」领取。两项奖励互不冲突，可叠加领取。 用户在完成猫超卡和咖啡/奶茶免单卡活动中的 3 项任务后，将自动获得 iPhone 18 Pro 抽奖资格，官方将在…
  - 对照：官方活动页原文：11-20 12:00 至 12-21 23:59 首次注册的个人版新用户，完成任务领 18 元咖啡/奶茶免单卡与 10 元天猫超市卡，数量有限

### https://docs.qoder.com/zh/events/100credits（直取，4924 字）

- `deep-qoder-daily-credits`（续证）：…取 100 Credits 2026 年 9 月 18 日 10:00 起，Qoder 国际版个人用户每天可在 Qoder 主动领取 100 通用 Credits 。自 2026 年 11 月 19 日 10:00 起，本活动面向 Pro 试用期用户及个人付费订阅用户 开放。奖励可在 Qoder 国际版全系产品中使用， 每笔奖励自领取之日起 30 天内有效，未到期的 Credits 可跨天保留 。 适用范围调整 ：自 2026 年 11 月 19 日 10:00 起，每日领取 100…
  - 对照：官方活动页：2026-11-19 10:00 起每日领 100 Credits 仅面向 Pro 试用期与个人付费订阅用户

### https://docs.qoder.com/events/efficientunlimited（直取，8691 字）

- `qoder-efficient-zero-credits`（改值）：… Qoder's standard-reasoning model tier: native multimodal, standard reasoning, cost-efficient . Starting now, all paid users can select Efficient without spending Credits, free for a limited time. Offer Details Start : September 3, 2026, 14:00 SGT End : To be determined. We will give advance notice befor…
  - 对照：官方活动页：付费用户（含个人 Lite/Pro/Pro+/Ultra 与 Teams、Enterprise 席位）选 Efficient 不扣 Credits，倍率由 0.1x 降到 0.0x，2026-09-03 14:00 SGT 起、结束待通知。原条目写的「0.3×→0×」「Pro 试用用户」「Service Account 不参加」与现行页面不符，已按原文更正

### https://docs.qoder.com/events/offpeakrate（直取，12378 字）

- `qoder-qwen-offpeak-discount`（续证）：… get more from every Credit, Qoder offers time-based Credits multiplier discounts on selected premium models. During Off-Peak hours (14:00–00:00 UTC daily), Qwen3.8-Max and Qwen3.8-Flash are 60% off. Pro Trial and paid users are automatically eligible. No signup required. Rates at a glance Model / tier Stand…
  - 对照：官方页价表原文：Off-Peak（14:00–00:00 UTC）Qwen3.8-Max 0.5x→0.2x、Flash 0.1x→0.04x，Pro Trial 与付费用户自动适用，结束未公布

### https://docs.sambanova.ai/docs/en/models/rate-limits（直取，3663 字）

- `sambanova-free`（续证）：…Requests per day (RPD) OpenAI gpt-oss-120b 60 12000 Google gemma-4-31B-it 60 12000 Developer Model ID RPM RPD TPD OpenAI gpt-oss-120b 20 20 200000 Google gemma-4-31B-it 20 20 200000 Rate limit response headers These headers are found in every request respo…
  - 对照：官方 Rate Limits 文档 Free Tier 表：gpt-oss-120b 与 gemma-4-31B-it 均 20 RPM、20 RPD、200000 TPD；页面写 Developer Tier 每日 2000 万 tokens 是 Developer（付费）档

### https://somark.cn/oxr（WebBridge 渲染后读取，9198 字）

- `somark-oxr-free-api`（续证）：…优解。 文档解析是我们的第一步，而 OXR 是文档解析的第一步。 我们是 SoMark 团队。 07 资源 Online Demo 上传 PDF 或图片，在线查看 OXR 的解析结果。 打开 Online Demo ↗ Free API 免注册、无需 API Key，可直接集成调用。服务可能排队，不保证稳定性，不建议用于生产环境；持续免费开放至服务器承载上限。 国内入口 ↗ 国际入口 ↗ API 文档 ↗ 模型与代码 获取 OXR 源码、模型权重与部署说明。 GitHub ↗ Hugging Face ↗ ModelScope ↗ SDK 与 CLI 通过 Python 或 …
  - 对照：官方 OXR 发布页（渲染读取）「Free API」段原文：免注册、无需 API Key、可直接集成调用；可能排队、不保证稳定性、不建议生产环境；持续免费开放至服务器承载上限

### https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1017-free（WebBridge 渲染后读取，5207 字）

- `tokenrouter-free-ds41flash`（改值）：…ens 46% off Text Showing 1 to 24 of 167 entries Show 24 1 2 3 4 5 6 7 TokenRouter Models Enterprise Docs Blog deepseek/deepseek-v4.1-flash-1017-free Free Self-hosted Inference Free compute capacity is limited. Service stability and concurrency are not guaranteed. Text API Endpoints All models on TokenRouter support the OpenAI-compatible API format. OpenAI-Compatible ： /v…
  - 对照：官方模型页（渲染读取）：deepseek/deepseek-v4.1-flash-1017-free 输入/输出均 $0.0000、标注 Free（Self-hosted Inference），支持 OpenAI 兼容 /v1/chat/completions；页面注明免费算力容量有限、不保证服务稳定性与并发，未写截止时间。规则按原文改写（去掉旧的匿名探测描述）

### https://docs.trae.cn/ide_plans-and-billing（直取，3010 字）

- `trae-free-tier`（续证）：…模型 在 TRAE 中，不同档位的会员可用的内置模型不同，详情参考模型列表： TRAE 内置模型 积分获取 免费用户 免费用户可以通过以下途径获得积分。 途径 积分数量 有效期 每月登录赠送 500 积分。 当前自然月 新用户注册福利 一次性赠送 1500 积分。 31 个自然日 每日签到 每天 100 积分。 31 个自然日 邀请新用户 每成功邀请一人，邀请人和被邀请人各获得 500 积分。 31 个自然日 会员用户 会员用户可以通过以下途径获得积分。此外，会员用户在调用 T…
  - 对照：官方文档「免费用户」积分表：每月登录 500（当月有效）、新注册一次 1500（31 个自然日）、每日签到 100（31 个自然日）、邀请双方各 500

### https://vercel.com/docs/ai-gateway/pricing（直取，17048 字）

- `vercel-ai-gateway-free-credits`（续证）：…. Purchase AI Gateway Credits and Vercel automatically deducts charges from your balance. Free and paid tiers Every Vercel team account gets access to both a free tier and a paid tier for AI Gateway Credits. For the paid tier, AI Gateway provides tokens with zero markup, including when you bring your own key. Free …
  - 对照：官方定价文档：每个团队都有免费档，月度 $5/month 额度，仅限 Free Tier 模型子集、BYOK 不可用；购买 Credits 后转付费档

### https://vikasit.ai/inference（直取，4053 字）

- `vikasit-nova-free`（续证）：…it Nova 2M tokens / day · free forever* A capable general + coding model, free for every signed-in developer. 2 million tokens every day, no card required. 2000000 tokens per day, free OpenAI-compatible — drop-in base URL Sign in with GitHub, get a key in seconds …
  - 对照：官方 Inference 页：Vikasit Nova 每天 200 万 tokens、无需绑卡，GitHub 登录取 Key；定价页同口径

### https://devin.ai/pricing（直取，5339 字）

- `deep-windsurf-devin`（改值）：…IM and role-based access control Centralized enterprise admin controls Dedicated deployment option Devin Bots Free $0 Light quota to code with agents Download Light quota to code with agents Limited model availability Unlimited inline edits Unlimited Tab comp…
  - 对照：官方定价页：Free $0 档含轻量额度、有限模型可用、不限 inline edits 与 Tab 补全；现行页面只写 Limited model availability，未再点 SWE 型号

### https://www.workbuddy.cn/events/invite?inviteCode=rks938c6qw3ctwn（WebBridge 渲染后读取，814 字）

- `workbuddy-invite-reward`（改值）：活动说明 下载 WorkBuddy 登录 邀请好友 一起赚积分 邀请好友使用 WorkBuddy，双方都有奖励 去邀请好友 下载 WorkBuddy 活动一 · 邀请好友 INVITE FRIENDS 每邀一位好友，最高得 650 积分 查看邀请记录 好友开始使用，你得 50 积分 首次注册，并完成一次对话或任务 好友得 2000 积分 好友活跃满 3 天，你再得 100 积分 注册后 7 天内累计达成 可与开始使用奖励累计 好友首次付费升级，你得 5…
  - 对照：官方邀请活动页（经站方邀请链接渲染读取）：每邀一位好友最高得 650 积分——好友开始使用（首次注册并完成一次对话或任务）你得 50、好友得 2,000；好友活跃满 3 天你再得 100；好友首次付费升级你得 500、好友得 500；另有分享产物得 30 积分。原条目「奖励金额待核实」按原文补齐

### https://zcode.z.ai/cn/docs/configuration（直取，16267 字）

- `deep-zhipu-trialplan-r7`（续证）：…套餐 ，无需付费，适合先在真实项目里试用 ZCode Agent，再决定是否升级到 GLM Coding 编程套餐。体验套餐在模型设置左侧单独列为“Start Plan”： 按升级套餐页上的说明，体验套餐为期 5 天 ，每天提供 800 万 token 的 GLM 系列模型额度： 模型 每日体验额度 GLM-5.4300 万 token / 日 GLM-5.3-Flash 500 万 token / 日 注意：体验额度 仅限 5 天 ，期满即失效，并非长期每天都有。具体额度与可用模型以登录后 …
  - 对照：官方连接模型文档：体验套餐为期 5 天，每日 GLM-5.4 300 万 + GLM-5.3-Flash 500 万 token，期满即失效，以登录后 Start Plan 页面为准

### https://zcode.z.ai/cn/docs/idle-time-tasks（直取，2562 字）

- `zcode-idle-tasks`（改值）：…集成 安全操作确认 智能体开发环境工具 帮助 常见问题解答 (Q&A) 核心功能 复制全文 闲时任务 闲时任务 用于处理无需立即完成的工作，例如代码分析、文档检查和改进建议。提交后，任务进入队列，在算力富余时段自动执行。通过闲时通道自动执行的过程免费，不消耗订阅套餐额度。 与 定时任务 不同，闲时任务不设置执行时间或重复规则。每个任务执行一次，开始时间取决于队列和可用算力。 使用前提 使用闲时任务需要登录 ZCode，并选中有效的 ZAI 或 BigModel Coding Plan …
  - 对照：官方「闲时任务」文档（记录原地址 404 后找到的新地址）：闲时通道自动执行不消耗套餐额度；需登录 ZCode 并连接有效的 Z.ai 或 BigModel Coding Plan，支持个人和团队

### https://zed.dev/pricing（直取，5587 字）

- `zed-pro-trial-5usd`（续证）：…ices specifically. SSO, SAML, and SCIM are planned but not currently available. How does the free trial work? We offer a 14-day free trial of Pro with $5 of GPT-6 Luna usage and unlimited accepted edit predictions. No credit card is required. The trial ends when you use the $5 balan…
  - 对照：官方定价页：Pro 试用 14 天、含 $5 GPT-6 Luna 用量，无需信用卡，额度用完或满 14 天先到者结束，$5 在 Zed 与 Delta 间共用

### https://zed.dev/education（直取，3609 字）

- `zed-student-10usd`（续证）：… of your application, your Student plan will remain active for one year. What's included in the Student Plan? Hosted AI access (GPT Luna) with $10/month in credits, unlimited edit predictions, and real-time collaboration. The plan is free for one year for verified university students. How do I verify my student status? Sign in w…
  - 对照：官方 Education 页：通过学生资格验证后免费一年，每月 $10 托管 AI（GPT Luna）额度，12 个月后自动降为 Free

### https://freepi.ai/credits（直取，2628 字）

- `freepi-terminal-free`（续证）：…e ladder Up to 8000 one-time bonus credits, plus up to 50000 credits a day from your squad. 1 . You showed up Locked + 5000 credits for showing up. Sign up with GitHub to claim it. Your GitHub account must be at least 30 days old. One claim per person. 2 . Come back tomorrow Locked + 2000 …
  - 对照：官方 Credits 页：GitHub 登录（账号需满 30 天、每人一次）得 5000 credits；次日 +2000 等属额外任务；邀请双方各 +5000 credits/天×30 天

### https://docs.laozhang.ai/models.md（直取，24468 字）

- `deep-laozhang-pricing`（续证）：…-image-2.0`复制**\$0.055**/ 次OpenAI 兼容 `grok-imagine-image-quality`复制**\$0.045**/ 次OpenAI 兼容 ## DeepSeek 4 文本对话 `deepseek-v4-flash`复制**输入 \$0.44 · 输出 \$1.32**/1M tokens缓存读 \$0.088defaultClaude CodeAnthropic Messages, OpenAI 兼容 `deepseek-v4-flash-vision-exp`复制**输入 \$0.44 · 输出 \$1.32**/1M t…
  - 对照：官方 models.md（数据更新于 2026-12-11 12:16）逐行比对：deepseek-v4-flash 0.44/1.32（缓存 0.088）、deepseek-v4-pro 1.74/3.96、glm-5.3 1.1429/4、claude-sonnet-5-5 2/10（>10 万 tokens 0.5/2.5）、claude-opus-5-5 4/20、kimi-k3.1-pro 2/10、kimi-k2.5 0.6/3.15、gpt-6.1-sol 2/10（>27.2 万 tokens 4/15）、gemini-nano-banana-2.1 $0.045/次、gpt-image-2.5 VIP $0.03/次，全部与条目一致

### https://docs.llm7.io/guides/models-api.md（直取，8672 字）

- `llm7-free-token`（续证）：…ocs.llm7.io/llms.txt > Use this file to discover all available pages before exploring further. # Models API > Read the live model catalog, pricing fields, limits, and capabilities. Use the Models API to list the models that are currently available through LLM7.io. ```bash theme={null} cur…
  - 对照：官方 Models API 文档在（实时目录、按量计费字段），/limits 仍为 404，固定免费日额度仍未见——与条目「未证实」口径一致

### https://www.qiniu.com/ai/free-models/conatus-2026（直取，3628 字）

- `qiniu-conatus-1e8`（续证）：…后可免费调用，仅支持活动免费额度，额度用完即停止调用。 每日免费额度上限 活动期间 10 亿 Token / 日 登录并完成实名认证后可参与，认证且 充值 后最高 10 亿 已认证 + 充值 每日 10 亿 Token 已认证 每日 1 亿 Token 未认证 不可调用 充值指任意一笔大于 100 元且已到账的充值，多笔不累计；每日 00:00 重置，未使用额度不结转 活动进行中 本期仅支持免费额度 活动结束后停止调用 FREE QUOTA 认证用户每日免费额度 额度…
  - 对照：官方活动页：2026-10-24 00:00 至 2026-12-31 23:59；已认证每日 1 亿 Token、认证+充值每日 10 亿，额度用尽即停

### https://www.qiniu.com/ai/promotion/invited（直取，1341 字）

- `qiniu-invite-3m`（续证）：…法 参与邀请活动需要什么条件？ 需要注册并登录七牛云账号，仅限个人用户参与（暂不支持企业用户），并需要开通推广功能。注册完成后即可获得邀请链接开始推广。 邀请好友可以获得多少Token奖励？ 邀请好友体验七牛云AI推理，好友完成激活后，您可获得300万Token，需在活动页面手动领取。好友完成首次体验后，好友可获得300万Token。通过完成不同的进阶任务，还可获得更多奖励，最高可享百亿Token。 如何分享邀请链接？ 开通推广功能后，系统会为您生成专属的邀请链接。您可以直接复制链接分享，也可以生成…
  - 对照：官方邀请活动页：仅限个人用户、需开通推广功能；好友完成激活后邀请人得 300 万 Token（手动领取、24 小时内到账），好友完成首次体验得 300 万 Token；奖励为融合资源包、按刊例价比例抵扣，仅支持实时推理

### https://activity.huaweicloud.com/officeace.html（直取，5803 字）

- `officeace-daily-100`（续证）：…分/天 奖励！详见 产品套餐说明 多种套餐，满足不同场景需求 多种套餐，满足不同场景需求 个人版 使用即享海量积分 企业版 更符合中小型公司场景 个人体验版 适合个人尝试使用、零成本体验 ¥0.00 免费体验 核心权益 首次注册登录赠送300积分（限时） 每日登录赠送50积分，当日有效（限时） 每日可AI创作2张图片 可自定义2个PPT模板 每日可生成2份文档（如Word、PPT等） AI创作带大水印，不支持去除水印 个人轻享版 轻量体验 AI 办公，满足日常基础需求 ¥39.00 /月 立即购买 核心权益 …
  - 对照：华为云活动页：个人体验版 ¥0，首次注册登录送 300 积分（限时）、每日登录送 50 积分当日有效（限时）

### https://www.teleai.com.cn/（直取，5650 字）

- `teleai-xing41-preview-1b`（续证）：…行业AI+ AI+智能装备解决方案 教育智能体 康养智能体 认识我们 公司介绍 新闻中心 加入我们 合作伙伴计划 合作咨询 社会招聘 最新活动 TeleAgent送福利 权益卡兑换中心 天翼AI开放平台-中国电信 热门 10亿 Tokens 免费领 国产万卡集群训练直播，限时福利放送中 新品 Xing4.1-Preview上新 285B 新一代模型，更强的Coding和Cowork能力 热门 TeleAgent送福利 积分体系全面升级，限时领福利 TeleAI合作…
  - 对照：官网首页「10亿 Tokens 免费领」横幅仍在，活动至 12-15；领券后 10 日内 0 元核销为控制台内流程

### https://www.ctyun.cn/document/11061839/00000000（直取，8149 字）

- `ecloud-tianyi-25m`（续证）：…开通模型权限，全部相关操作由主账号统一管控。 4.新增用量统计模块：支持统计各类模型按量计费模式下的调用数据。 5.扩充模型资源池：上线更多类型、多版本大模型，适配多样化业务场景与差异化性能需求。 6.免费推理额度调整：所有试用类模型统一赠送 50 万 Tokens 免费推理额度，额度有效期 14 天。 7.模型调用方式变更：DeepSeek-V3.1、GLM-5、Qwen3.5-397B-A17B、DeepSeek-V3.2（体验版即将下线）调用方式发生变更，为避免影响业务正常运行，请尽快使用高阶版本模型或提前完成…
  - 对照：天翼云产品动态与免费量包计费说明一致：试用类模型各 50 万 Tokens、14 天有效、主/子账号共享、每模型限领一次

### https://mimo.mi.com/docs/zh-CN/quick-start/promotions/new%20user（直取，1610 字）

- `xiaomi-mimo-free5`（续证）：…ken Plan 套餐与价格 有效期与到期 用量与额度 团队版权益相关 Token Plan 与 Desktop 会员 活动 其他 条款与协议 服务协议 隐私政策 邀请好友得体验金 新客注册专享 复制页面 一、活动概要 注册 Xiaomi MiMo 开放平台并首次完成实名认证，即可获得 ¥5 赠金 ，用于体验 MiMo 模型 API 服务。 二、活动对象 中国大陆尚未领取注册赠金的用户。已获得该赠金的存量用户不再重复获得。 三、奖励规则 领取条件： 注册并登录平台，首次完成实名认证。仅完成注册不发放赠金。 奖励金…
  - 对照：官方活动规则：中国大陆用户首次实名认证得 ¥5 赠金，每账号一次，到账起 40 天有效

### https://mimo.mi.com/docs/zh-CN/quick-start/promotions/refer（直取，2895 字）

- `xiaomi-mimo-refer`（续证）：…请人此前已获得 1 个月及以上的免费 Token Plan，其首单不再享受 9 折优惠，相应购买也不计入邀请奖励（不发放赠金） 四、上限与名额 为防止滥用，单账号邀请上限分三项独立计算： 4.1 注册激励名额：30 个 前 30 次绑定：双方各得 ¥10 赠金 超 30 次后：双方均停发 ¥10（不再发注册激励） 适用范围：¥10 注册赠金仅限注册地区为中国大陆的账号。 4.2 绑定本身：不封顶 不限人数：邀请人可邀请任意数量好友绑定 超 30 次后绑定的被邀请人仍享 Tok…
  - 对照：官方「邀请有礼」：注册 3 天内的新用户绑定邀请码后双方各得 ¥10（单账号前 30 次绑定），仅限中国大陆账号；另有首单 9 折与邀请人 10% 付费赠金

### https://mimo.mi.com/docs/zh-CN/price/token-plan（直取，3128 字）

- `xiaomi-mimo-tokenplan`（续证）：…用量控制分析、集中式账单与发票管理等权益 个人版定价与额度 月度套餐 Lite Standard Pro Max 定价 $6/月，¥39/月 $16/月，¥99/月 $50/月，¥329/月 $100/月，¥659/月 每月额度 41 亿 Credits 110 亿 Credits 380 亿 Credits 820 亿 Credits 年度套餐 Lite Standard Pro Max 定价 $63.36/年，¥408/年 $168.96/年，¥1044/年 $528.00/年，¥3468/年 $1056.00/年，¥6948/年 每年额度 492…
  - 对照：官方 Token Plan 定价表：Lite $6/月（¥39）含 41 亿 Credits，Standard/Pro/Max 依次 110/380/820 亿

### https://github.com/XiaomiMiMo/MiMo-Code（直取，29369 字）

- `xiaomi-mimo-code`（改值）：…: Where Models and Agents Co-Evolve mimo.xiaomi.com/mimocode Topics ai ai-agents cli mimo mimo-code Resources Readme MIT license Contributing Contributing Security policy Security policy Activity Custom properties Stars 13.8k stars Watchers 77 watching Forks 1.5k forks Report repository main Branches Tags Go to file Code Open more actions menu Latest commit History 1514 Commits 1514 Commits Fol…
  - 对照：官方 GitHub 仓库 XiaomiMiMo/MiMo-Code 为公开仓库、MIT 许可、终端 TUI 形态；「基于 OpenCode 二次开发」本轮未在官方仓库页看到，已从条目移除并补挂仓库为信源

### https://docs.cloudbase.net/ai/ai-inspire-plan（直取，3765 字）

- `wx-miniprogram-growth-1b`（续证）：…效，仅限小程序基础库、小程序调用云函数 / 云托管、云开发控制台使用，调用限制与合规要求见 关于“小程序成长计划”AI 资源包调用来源的治理公告 。 查看使用指南 一期（2026-01-01 ~ 2026-06-30） 二期（2026-07-01 ~ 2026-12-31） Token 额度 1 亿 10 亿 图片生成额度 1 万张 10 万张 文本模型 hunyuan-2.0-thinking-20251109 hunyuan-2.0-instruct-20251111 hunyuan-turbos-latest hunyuan-t1-latest （已下线…
  - 对照：腾讯云开发官方文档：二期（2026-07-01 至 2026-12-31）Token 额度 10 亿、生图 10 万张，自申请成功之日起 6 个月有效

### https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg（直取，14136 字）

- `qianfan-signup`（改值）：…同意用户协议后，系统将自动开通千帆大模型平台并发放新用户免费Tokens额度。 适用范围 新用户免费额度仅支持抵扣预置模型服务在线推理（调用）消耗的Tokens，不支持抵扣批量推理（调用）消耗的Tokens。 服务范围 首次开通千帆大模型时，平台将自动发放指定模型的免费使用额度，赠送服务范围、Tokens量以及有限期如下表所示： 序号 服务名称 赠送Tokens量 有效期 1 ERNIE-4.5-Turbo-128K 100万 3个月 2 ERNIE-4.5-Turbo-32K 100万 3个…
  - 对照：千帆官方「新用户免费额度」表在：指定模型各 100 万 tokens、3 个月有效，仅抵扣预置模型在线推理。条目里写死的「17 个模型」改为列型号（站内不写死模型个数）

### https://comate.baidu.com/zh/pricing（WebBridge 渲染后读取，930 字）

- `deep-comate-autofree-r2`（改值）：…高并发支持 专用推理服务 模型服务 官方模型无缝切换 优先体验国内 SOTA 模型 免费Auto-Free模式150k tokens/h （无模型额度时自动切换） 服务支持 7×24h智能客服 推荐 个人旗舰版·Max 免费Auto-Free模式限时不限量 至12月31日 ￥199/月 含100000积分/月 立即购买 产品矩阵 会员权益同享 › 产品功能 编程智能体 续写与改写 Spec 模式 Figma 转代码 自定义智能体、技能、规则 Mission 工作模式 优先体验新功能专属 高并发支持 专用推理服务 模型服务 官…
  - 对照：官方价格页（渲染读取）：专业版 Pro 免费Auto-Free模式 150k tokens/h；旗舰版 Max ￥199/月含 100000 积分/月，「免费Auto-Free模式限时不限量 至12月31日」，平时 500k tokens/h；均注明无模型额度时自动切换。按原文改写，去掉旧口径里的原价与「首注赠 ¥10」
- `deep-comate-signup`（改值）：首页 价格 资讯 文档 在线问答 企业版 ¥289/双席位/月 个人版 企业版 *如需了解更多价格说明，请访问官方文档 个人标准版·Free 免费 首次注册，赠送5000积分 前往下载 产品矩阵 会员权益同享 › 产品功能 编程智能体 续写与改写 Spec 模式 Figma 转代码 自定义智能体、技能、规则 Mission 工作模式 个人专业版·Pro ￥59/月 含25000积分/月 立即…
  - 对照：官方价格页（渲染读取）：个人标准版 Free 免费、首次注册赠送 5000 积分；专业版 Pro ￥59/月含 25000 积分/月，旗舰版 Max ￥199/月含 100000 积分/月。原条目的「首注赠 ¥10 模型额度」来自旧版官方域文章，现行价格页已是 5000 积分——按现行口径改写并替换额度

### https://autoglm.zhipuai.cn/misc/autoclaw-invite?activity_id=autoclaw_fission&channel=fission&source_location=credits_page&target_app=autoclaw&target_app_version=2.5.3&os=mac&IC=7WHSTDYA（WebBridge 渲染后读取，954 字）

- `autoclaw-invite-fission`（续证）：AutoClaw 邀请活动 你的好友邀请你体验AutoClaw 新用户注册最高得4800积分 邀请码 7WHSTDYA 复制邀请码 下载体验 在登录环节填写邀请码即可领取奖励 FLOW 👉 好友注册，奖励即时发放 每成功邀请 1 位好友完成注册并发起成功任务，邀请者可获得 1000 积分奖励 活动期间，每位邀请…
  - 对照：官方邀请活动页（渲染读取）原文在：新用户注册最高得 4800 积分，登录环节填写邀请码；每成功邀请 1 位好友完成注册并发起成功任务，邀请者得 1000 积分（最多 15 位、累计上限 15000）；月卡/加油包购买双方各得 8%（100 元以下档）或 12%（100 元及以上）积分奖励、可累积无上限；邀请奖励积分 7 天、购买奖励积分 30 天有效

### https://docs.bigmodel.cn/cn/coding-plan/overview（直取，3352 字）

- `deep-zhipu-coding-plan-points`（续证）：…继续消耗您的其他资源包/账户余额。 用量说明 团队版用量说明，请前往 团队版权益 查看。 积分额度 套餐同时设有每 5 小时和每周额度上限，您可以在 用量统计 中查看您的额度消耗进展： 套餐类型 5 小时积分 每周积分 Lite 套餐 2000 10000 Pro 套餐 12000 60000 Max 套餐 28000 140000 积分刷新规则 5 小时积分 ：采用动态刷新机制，积分额度在请求消耗 5 小时后刷新重置。 周积分 ：自套餐下单时起，以 7 天为一个周期刷新。 套餐升级与续费 ：已订阅用户升级套餐后，积分额度将按新套餐档位立即刷新；续…
  - 对照：官方套餐概览：Lite 2000/10000、Pro 12000/60000、Max 28000/140000（5 小时/每周）；非高峰按 50% 抵扣，高峰为周一至周五 14:00–18:00（UTC+8）；限时活动 11-24 至 12-24 GLM-5.3-Flash 再按 50% 结算

### https://docs.bigmodel.cn/cn/guide/start/pricing.md（直取，7551 字）

- `deep-zhipu-flash-correction-r7`（续证）：… | - | - | - | | GLM-5.4 | 1M | 8 | 28 | 限时免费 | 2 | 图片、视频、文件、文本 | | GLM-5.3 | 1M | 8 | 28 | 限时免费 | 2 | 文本 | | GLM-5.3-Flash | 1M | 0.8 | 2.8 | 限时免费 | 0.23 | 图片、视频、文件、文本 | | GLM-5.3-FlashX | 1M | 2 | 7 | 限时免费 | 0.57 | 图片、视频、文件、文本 | ## 模型推理 平台提供覆盖文本、视觉、多模态生成、语音和向量等场…
  - 对照：官方 API 定价表：GLM-5.3-Flash 输入 ¥0.8、输出 ¥2.8、缓存命中 ¥0.23，「限时免费」只在缓存存储一列
- `zhipu-flash-free`（改值）：…LM-4.5-Air | 输入 \[32K, 128K) | 1.2 | 8 | 限时免费 | 0.24 | > | GLM-4.7-FlashX | 200K | 0.5 | 3 | 限时免费 | 0.1 | > | GLM-4.7-Flash | 200K | 免费 | 免费 | 限时免费 | 免费 | > | GLM-4-Plus | 128K | 5 | 5 | 限时免费 | 2.5 | > | GLM-4-Air-250414 | 128K | 0.5 | 0.5 | 限时免费 | 0.25 | > | GL…
  - 对照：官方定价表输入输出均为「免费」的行：文本 GLM-4.7-Flash / GLM-4-Flash-250414 / GLM-Z1-Flash，视觉 GLM-4.6V-Flash / GLM-4V-Flash / GLM-4.1V-Thinking-Flash，另有免费的 CogView-3-Flash 图像档；条目里写死的「8 款」改为列型号

### https://docs.bigmodel.cn/cn/coding-plan/usage-notes（直取，1862 字）

- `deep-zhipu-taobao-resale-warning`（续证）：…项目的开发 Pro ： 建议同时进行 1-2 个项目的开发 Max ：建议同时进行 2+ 个项目的开发 套餐用户在低峰期将享有更高的并发权益（动态提升），能够支撑更高数量的项目开发。 账号使用规范 套餐仅限订阅人专享 ：禁止账号共享或多人共用，违规将限制套餐权益，严重时影响账号正常使用。 仅限指定工具使用 ：GLM Coding Plan 仅限在 指定工具与产品环境 中使用，用于非支持工具将被限制权益。 违规处置 ：违反 订阅及自动续费协议 将可能触发风控，会被进行限流、冻结等…
  - 对照：官方使用须知：套餐仅限订阅人专享；违规会被限流、冻结，3 次以上可能封禁；确认倒卖、中转、套利等严重违规会永久封禁，可在控制台套餐概览发起申诉

### https://docs.bigmodel.cn/cn/update/promotion（直取，2269 字）

- `zhipu-pinhaomo`（续证）：…an，双方都能获得专属优惠与奖励，越邀越划算，惊喜不停， 立即开拼 ！ 活动内容： 受邀用户福利 ：通过邀请链接或邀请码注册，并首次成功订阅 GLM Coding Plan，即可享受 首单 9 折 优惠。 邀请者福利 ：每邀请 1 位好友完成有效订阅，可获得该好友首单实付金额的 10% 赠金； 每累计满 30 位好友，再额外获得这 30 单总额的 10% 赠金， 可无限叠加 。 赠金使用 ：赠金为平台提供的专属优惠权益，可用于订阅 GLM Coding Plan、购买资源包、功能扩展包或抵扣 API 调用费…
  - 对照：官方「拼好模」活动：受邀首单 9 折、邀请者得首单实付 10% 赠金，好友需在收到邀请 72 小时内完成注册并订阅
- `zhipu-signup`（改值）：…I 调用 5 折优惠。 活动五：推荐有礼 · 共享 Tokens 分享前沿技术，与伙伴共赢发展。我们诚邀您参与推荐有礼活动，与好友共享模型资源。 活动规则： 通过您的专属邀请链接，每成功邀请一位新用户完成注册及实名认证，邀请人与被邀请人均可获赠 2000 万 GLM-4.5-Air Tokens 额度（按标准刊例价计算，价值 58 元），此外，被邀请人将会额外获得 2500 万 Tokens 新用户礼包。 额度上限： 每位用户每月最多可成功邀请 10 位新用户，每月累计最高可获得 2 亿 Tokens 的免费额度。 …
  - 对照：官方活动页「活动五：推荐有礼」：经专属邀请链接注册并完成实名认证，邀请人与被邀请人均得 2000 万 GLM-4.5-Air Tokens，被邀请人另得 2500 万 Tokens 新用户礼包；规则原文补进条目

### https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview（直取，4563 字）

- `deep-volc-coding-plan`（续证）：…持 Claude Code、OpenCode、OpenClaw、TraeCode、Cline、Cursor、Roo Code、Kilo Code 等主流编程工具，套餐额度共享，适配多种开发场景。 多种套餐适配不同场景 ：提供 Lite 与 Pro 套餐，适应普通与高强度编程场景。 稳定平稳运行 ：平台具有多租户隔离能力，调用高峰不会明显降速，TPM 满足正常开发需求。 方舟 Coding 开发者交流群 飞书扫码进群，交流 AI Coding 实践与心得 方舟 Agent 开发者交流群 飞书扫码…
  - 对照：官方文档（个人版使用指南）原文在：提供 Lite 与 Pro 套餐；支持 Claude Code、OpenCode、OpenClaw、TraeCode、Cline、Cursor、Roo Code、Kilo Code 等编程工具，套餐额度共享；每 5 小时限额与周限额规则同页

### https://docs.volcengine.com/docs/ark/collaboration-reward-program（直取，10248 字）

- `deep-volc-collab-reward`（续证）：…奖励计划活动规则（第二期） 火山引擎邀请客户（“您”）参与协作奖励计划（“本计划”），本计划旨在与您一起共建更优质的模型服务。 协作奖励计划权益说明 本计划合作期（ 原合作期为2024年12月1日至2025年5月31日，合作期延长至2026年9月30日 ）内，在您订购/使用火山方舟指定模型时（以【 产品活动介绍页 】公示为准）如选择参与本计划，火山方舟将为您提供一份冷启动资源包，同时为您提供每日奖励包（统称“方舟奖励资源包”或“奖励包”）。 （1）奖励包的免费资源额度…
  - 对照：官方协作奖励计划页在：权益说明与退出公告原文仍在（部分模型已退出，仍在计划内的模型继续生效），与条目口径一致；是否仍在发放以活动页与账号为准

### https://console.volcengine.com/ark/region%3Acn-beijing/docs/free-tokens-only-mode（直取，3568 字）

- `deep-volc-free-quota`（续证）：…验模式细则说明 安心体验模式细则说明 更新时间 : 2026-12-10 复制全文 什么是安心体验模式？ # 安心体验模式是火山方舟平台为您提供的体验模式，可以保障您免费体验模型推理服务，又不产生费用。在安心体验模式下，您调用推理 API 时仅消耗平台赠送的 50w token 免费额度，接近免费额度后服务将暂停，避免产生额外费用。 免费额度仅适用于抵扣模型推理消耗的 token（50w 免费 token），不能抵扣使用各类插件、知识库等产生的费用。因此，即使您开启安心体验模式，如果使用了联网插件、知识库等内容，这部分费用是无法…
  - 对照：官方安心体验模式细则（更新于 2026-12-10）：仅消耗平台赠送的 50 万 token 免费额度，用尽自动暂停；模式仅针对新用户体验免费额度，关闭后无法重新开启

### https://www.siliconflow.cn/pricing（直取，5499 字）

- `siliconflow-freemodels`（改值）：…oonshotai/Kimi-K2.6 ¥ 6.50 ¥ 27.00 ¥ 1.10 蚂蚁百灵 Ling-flash-2.0 inclusionAI/Ling-flash-2.0 ¥ 1.00 ¥ 4.00 - 腾讯混元 Hunyuan-MT-7B tencent/Hunyuan-MT-7B 免费 免费 - 百度 PaddleOCR-VL-1.5 PaddlePaddle/PaddleOCR-VL-1.5 免费 免费 - 智源研究院 bge-m3 BAAI/bge-m3 免费 - - bge-reranker-v2-m3 BAAI/bge-reranker-v2-m3 免费 - - bge-large-en-v1.5 BAAI/bg…
  - 对照：官方价表零价行：GLM-Z1-9B-0414、Hunyuan-MT-7B、PaddleOCR-VL-1.5、bge-m3、bge-reranker-v2-m3、bge-large-en/zh-v1.5，图片 Kolors 免费；更新公告写 XingChenAGI 3 款语音识别自 12-14 00:00 起计费、XingChenGSR-V1.0 于 12-25 下线，已补进规则

### https://www.siliconflow.cn/developer-talk/od7wj9rr23p95uhihmhrombp（直取，1719 字）

- `siliconflow-referral`（续证）：… ：用户（含机构用户）完成实名认证后，进入活动中心，并在 认证专享礼页面 领取 1 张 16 元通用代金券。 2. 邀请好友再获代金券 16 元/人 ： 手动点击获得“推荐官”身份 ，分享你的专属邀请链接或邀请码给好友，好友完成注册且实名认证后，你和 TA 各得 16 元通用代金券。 邀请人数在活动有效期内不设上限。 3. 代金券全平台通用 ：无论是 API 调用、批量推理，还是微调训练， 连 Pro 模型都能使用（包括标识为“⚡️”的高速模型） ，实现“一券通吃”。 参与指南 1. 已认证用户 …
  - 对照：官方推荐官公告：活动持续至 2026-12-31，邀请人数不设上限，代金券自获得之日起 180 天内有效
- `siliconflow-signup`（续证）：…们今天正式将 国内站的“邀好友送赠金”活动升级为“推荐官”计划，邀好友可获得全平台通用代金券。 新计划即日启动，持续至 2026 年 12 月 31 日。 推荐官权益 1. 认证立得 16 元代金券 ：用户（含机构用户）完成实名认证后，进入活动中心，并在 认证专享礼页面 领取 1 张 16 元通用代金券。 2. 邀请好友再获代金券 16 元/人 ： 手动点击获得“推荐官”身份 ，分享你的专属邀请链接或邀请码给好友，好友完成注册且实名认证后，你和 TA 各得 16 元通用代金券。 邀请人数在活动有效期内不设上限。 3. …
  - 对照：官方推荐官公告：实名认证后在活动中心认证专享礼页领 1 张 16 元通用代金券；邀请双方另各得 16 元

### https://docs.meoo.com/pricing（直取，4333 字）

- `miao-wu-daily-2000`（续证）：…能特性 个人免费版（Free） 个人轻量版（Lite） 个人进阶版(Pro) 个人高级版(Max) 连续包月 ¥0 ¥29/月 ¥59/月 ¥179/月 连续包年 ¥0 ¥348/年 ¥708/年 ¥2148/年 积分 每日登录赠送积分 500 1000 1500 2000 订阅会员积分 0（新人首月5000） 每月20000积分 每月50000积分 每月200000积分 单独购买积分包 — ✓ ✓ ✓ 云服务 & AI服务 云服务 (AI数据库等) 数量 0个 (7天限时体验) 1个 4个 20个 单实例共享项目数量 1个 …
  - 对照：官方订阅套餐页：个人免费版每日登录赠 500 积分，订阅会员积分 0（新人首月 5000）

### https://catpaw.meituan.com/（WebBridge 渲染后读取，933 字）

- `catpaw-meituan`（续证）：…团推出的 AI IDE，通过 Agent 驱动编程体验革新。 LongCat 自研大模型 立即体验 → Agent 原生、代码力强、深度适配主流编程工具。 Android iOS 登录 下载 妙手 AI 工作台全新上线！首登即得 1000 Credits 见面礼！LongCat-2.5 模型限时免费！ 登录领积分 妙手 AI 工作台 一句话，见成果 云端持续运行、多端随时接手的 AI 专家工作台 立刻下载 所有下载 随时随地接管 多 Agent 协同 自主执行交付 录制即技能 …
  - 对照：美团妙手官网（渲染读取）首页横幅：「妙手 AI 工作台全新上线！首登即得 1000 Credits 见面礼！LongCat-2.5 模型限时免费！」

### https://www.workbuddy.cn/docs/workbuddy/Pricing（直取，3069 字）

- `workbuddy-free`（续证）：… 5 个/人 8 个/人 10 个/人 跨文件理解 ✓ ✓ ✓ ✓ 注释生成代码 ✓ ✓ ✓ ✓ CLI 访问支持 — ✓ ✓ ✓ 适用场景 入门零成本体验 日常轻量辅助 高频/多项目办公创作 复杂项目高强度调用 说明 WorkBuddy 和 WorkBuddy Code 同一账号积分共享，无需分别订阅。 连续包月和连续包年在到期日前一天自动续费，可随时取消。如不想继续扣费，请提前取消续费。 老用户权益过渡（7月1日前的付费会员） 当前定价方案生效前（2026 年 7 月 1 日前）的付费会员，历史权益将继续有效并自动获…
  - 对照：WorkBuddy 官方定价页：体验版免费、基础积分 500/月，不含 CLI 访问；与 WorkBuddy Code 同一账号积分共享；开通付费会员后体验版 500 积分不再另发。CodeBuddy 定价页同表

### https://cloud.tencent.com/announce/detail/2538（直取，1261 字）

- `tencenthub-deepseek-search-billing`（续证）：…搜索工具产生的 Search/Fetch 调用。其余模型的联网搜索沿用既有计费规则，不在本次调整范围内。 ﻿ 二、计费规则 计费项 计费单位 后付费 API 接入 TokenPlan 个人版 TokenPlan 企业版 联网搜索 Search 千次成功请求 5 元/千次 100 积分/千次 500 积分/千次 联网搜索 Fetch 千次成功请求 5 元/千次 100 积分/千次 500 积分/千次 仅成功请求计费：Search 需返回非空结果、Fetch 需返回网页正文才计费。 请求失败、搜索无结果、超时均不计费。 Toke…
  - 对照：腾讯云官方公告：DeepSeek 原厂直供模型的 Search/Fetch 按 5 元/千次（API）、100/500 积分/千次（TokenPlan 个人/企业）收费，仅成功请求计费；API 自 11-01、TokenPlan 自 11-18 00:00 生效

### https://cloud.tencent.com/document/product/1823/130053（WebBridge 渲染后读取，2202 字）

- `tencenthub-signup`（续证）：…面，点击左上角免费体验卡片中的领取免费资源。 2. 在弹窗中勾选模型后，单击立即领取，即可获得多个模型的免费使用额度。 方式三：自动领取 对于支持免费体验的模型，用户首次调用时平台会自动帮用户领取。 免费额度 语言模型 所有语言模型均提供 100 万 Tokens 的免费体验额度，有效期 1 年。 视觉模型 视频生成 免费包 包含模型 免费额度 有效期 生视频 YT-Video-HumanActor 50 积分 1 年 3D 生成 Hy3D 系列模型均提供100积分免费额度，有效期1年。 免费包 包含模型 免费额…
  - 对照：官方文档（WebBridge 渲染读取，最近更新 2026-12-07）原文在：每个主账号一次免费体验额度、本期活动截至 2026-12-31；语言模型与多模态理解模型均 100 万 Tokens、有效期 1 年；视频生成 50 积分、Hy3D 系列 100/500 积分；主账号维度共享、不可转让叠加、每账号每模型限领一次，未开后付费则额度用尽自动停止——与条目逐项一致

### https://developer.ant-ling.com/zh-CN/docs/getting-started/changelog/billing-upgrade（直取，4477 字）

- `ant-bailing-monthly-10`（改值）：…放，发放进度不影响您使用百灵新计费平台。 5. 免费权益升级 升级前，百灵每日提供 50 万 Token 免费额度，使用时不区分输入 Token、输出 Token 或是否命中缓存。 升级后，后续免费权益将调整为按月发放：每月 1 日向使用百灵新计费平台的计费账户发放 1 张 价值 10 元的 Token 抵扣券 。额度更高、可执行的任务更多！ 二、不同用户将如何完成升级 新用户 新用户将直接使用百灵新计费平台和新钱包，无需进行额外迁移操作。 历史用户，小程序云钱包余额已为 0 系统将为您自动完成升级，后续请求直接使用百灵新钱包…
  - 对照：官方域名已迁到 ant-ling.com（原 bailing.antgroup.com 解析失败）。官方《百灵计量计费服务升级说明》原文：原每日 50 万 Token 免费额度停止按日发放，改为每月 1 日向新计费平台的计费账户发放 1 张 10 元 Token 抵扣券，仅限发放当月使用、月末到期不结转；当月 1 日之后才升级的账户当月不补发。条目改挂官方文档为来源并补全规则
- `ant-bailing-new-20`（改值）：…内通过支付宝充值且尚未使用的现金本金，资金按原充值路径退回；Token 消费券、已消费金额和不符合页面规则的资金不可提现。小程序云钱包余额则需要前往小程序云处理。 8. 新用户也会获得 20 元 Token 消费券吗？ 新用户在注册账户后，将立即获得 20 元 Token 消费券。 9. 升级后还有每日 50 万 Token 免费额度吗？ 不再按原方式每日发放。升级后，原每日 50 万 Token 免费额度将调整为月度 Token 抵扣券，系统在每月 1 日向使用百灵新计费平台的计费账户发放 1…
  - 对照：同一官方文档常见问题第 8 条原文；文档另写明升级礼包的 20 元消费券适用于全部模型、自实际到账之日起 60 天内有效、仅可抵扣模型调用消费。条目改挂官方文档为来源并补全规则

### https://www.xfyun.cn/activities/discount（直取，6545 字）

- `deep-xfyun-spark-freepack-r6`（续证）：…大赛 中文站 中文站 国际站 中东站 中亚站 控制台 **** 退出登录 星火认知大模型·优惠来袭 讯飞星火大模型API3.0版本全新升级，双十一优惠开卖，折扣多多 活动规则> V3.0套餐 V2.0套餐 V1.5套餐 免费包（个人） 服务量（tokens） 200万 QPS 2 有限期 1年 单价（元/万tokens） 免费 ￥0 免费领取 免费包（企业） 服务量（tokens） 500万 QPS 2 有限期 1年 单价（元/万tokens） 免费 ￥0 免费领取 8.3折 套餐一 服务量（tokens） 0.5亿 QPS 5 有限期 1年 单价（元/万t…
  - 对照：讯飞开放平台活动页原文：个人免费包 200 万 tokens、企业 500 万 tokens，QPS 2、有效期 1 年、免费领取；页面另挂双 11 付费套餐与热门能力 7 折

### https://www.xfyun.cn/doc/spark/CodingPlan.html（直取，16047 字）

- `xfyun-offpeak`（续证）：…9:30 至 26-05-14 10:09:30。 波谷系数 2026年6月18日上线波谷系数，分时段差异化计量，错峰使用即可享受优惠费率，具体计费规则如下： 高峰时段：工作日 08:00–22:00，计费系数 1.0 波谷时段：夜间时段22:00–次日08:00、周末全天、节假日全天（涵盖端午、中秋、国庆等节日），计费系数 0.8 波谷系数对流控次数的影响：以 5 小时流控 6000 次、波谷系数 0.8 为例，折算后实际 5 小时流控量为 7500 次；其他流控维度均按该逻辑换算。 # 4.1.3…
  - 对照：讯飞星辰 Coding Plan 文档：高峰（工作日 08:00–22:00）系数 1.0，波谷（夜间 22:00–次日 08:00、周末与节假日全天）系数 0.8
- `deep-xunfei-claude-code`（改值）：…i 、MiniMax、DeepSeek、Qwen等开源热门模型（受开源协议等法律责任限制，支持模型以讯飞星辰MaaS平台实际上架为准）。开发者通过订阅包月使用的方式有效防范了欠费风险，使用成本远低于常规 API 调用。 支持通过 OpenAI 协议与 Anthropic 协议接入，兼容 OpenClaw、Cursor、Claude Code 等主流 AI 编程工具，覆盖代码编写、理解与优化等场景，助力提升开发效率与代码质量。 # 四、套餐与计费 # 4.1 焕新版 2026年4月9日上线 按月订购 ，2026年6月15日上线 按季订购 ，2026年7月23日上线 速通版 备注：“…
  - 对照：官方文档 2.2 节给 Claude Code 配置路径与 Anthropic 兼容端点，FAQ 写明 Claude Code、OpenClaw、Cursor、OpenCode 均可接入；4.1.4 节限定额度只能用于编程工具的交互式编码场景——补进规则
- `deep-xunfei-coding-plan`（续证）：…版 ¥199 / 月 讯飞星辰 MaaS 平台套餐订阅页面 (opens new window) 展示为准 每 5 小时：最多约 6000 次请求；每周：最多约 45000 次请求；每订阅月：最多约 90000 次请求 速通版 ¥999 / 月，限时首月优惠：¥699 / 月 讯飞星辰 MaaS 平台套餐订阅页面 (opens new window) 展示为准 每订阅月：最多约 30000 次请求 按季订购 套餐类型 价格 支持模型 用量限制 无忧版 （已下线） ¥49.9 / 季（日常折扣…
  - 对照：官方套餐表原文在：高效版 ¥199/月（每 5 小时约 6000 次、每周约 45000 次、每订阅月约 90000 次）、速通版 ¥999/月限时首月 ¥699；专业版与按季无忧版标「已下线」

### https://www.xfyun.cn/doc/spark/TokenPlan.html（直取，14328 字）

- `deep-xunfei-token-plan`（续证）：…ls能力：开通任意档位套餐，即可享用超拟人合成、一句话声音复刻、票据识别、图片理解、文本翻译等讯飞核心AI能力 # 四、套餐与计费 成员类型 月价格(元/成员) 月积分额度 TPM 限时活动 即日起至2026年7月2日 标准成员 200 20000200w 8折，160元 高级成员 600 60000300w 7折，420元 尊享成员 2000 200000500w 6折，1200元 # 4.1 套餐额度消耗说明 单次提问将按实际模型使用情况扣除积分，在 讯飞星辰MaaS平台Token …
  - 对照：官方套餐表原文在：标准成员 200 元/成员/月含 2 万积分（TPM 200w）、高级 600/6 万、尊享 2000/20 万；页内限时活动横幅止于 2026-07-02，属站方旧内容不计

### https://www.xfyun.cn/activities/promotion（直取，8601 字）

- `xfyun-spark-x26-nov17`（续证）：…万元 20万元以上 关注能力 语音识别 语音合成 文字识别 离线语音 机器翻译 大模型 API 需求说明 提交，1 个工作日内联系我 商务合作咨询：msp_business@iflytek.com 注册即享， 免费好礼 注册即可领开发者权益。 MaaS 星火 X2.6 10亿 Tokens 立即领取 › AStudio 个人版 新用户免费领 1000 积分 立即领取 › Agent OS 内测体验 免费体验 AI协同 办公 立即领取 › AI加速计划 覆盖语音识别、大模型API、知识库、多模态等能力，适用于客服、教…
  - 对照：官方活动页「注册即享，免费好礼」区仍列 MaaS 星火 X2.6 10亿 Tokens，流程说明写「新用户免费领星火 X2.6 10 亿 Tokens」；页内 12/31 是付费套餐折扣与预存卡期限，满额礼里的 X2.6 Tokens 属付费赠送，不计入注册礼

### https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/incentive-campaign-rules/f7f2c423-c770-44e7-9be4-bd67a28f074e.html（直取，3995 字）

- `doubao-daily-quota`（改值）：…版本豆包电脑版 / 豆包工作电脑版； 在客户端中能看到活动入口。 做任务得额度 能拿到什么 完成活动页展示的任务，每完成 1 个任务可获得一笔 活动赠送额度 （活动赠送额度的性质与使用规则详见后文"活动赠送额度说明")。具体任务清单与每项奖励数值以活动页面展示为准。 怎么参与 进入任务列表 ：在客户端找到活动入口，进入活动页任务列表。 完成任务 ：按页面提示完成任务。其中每日签到每天可领取 1 次、次日刷新。 领取奖励 ： 如果您在活动页内完成任务，可直接在活动页领取奖励； 如果…
  - 对照：官方三期规则原文在：双端（豆包电脑版/豆包工作电脑版）进度打通、奖励不重复；每笔赠额自发之日起 30 天有效、先到期先消耗、不提高每日或单次上限；每日签到每天 1 次。官方规则把任务清单与奖励数值交给活动页面展示，条目里的 200/50 是 11-19 本机活动页实测——规则里把这一点写明

### https://help.aliyun.com/zh/lingma/qoder-cn-update-log（直取，23302 字）

- `deep-lingma-qoder-merge-r7`（续证）：…登录引导。 v1.4.0 (2026-06-23) 体验优化 优化模型选择器，新增模型描述。 优化个人订阅升级至 Qoder CN（全家桶）的页面提示。 v1.3.0 (2026-06-20) 一份订阅，全产品通用 ： Qoder CN 个人版统一 Credits 体系正式上线 Qoder CN 全产品矩阵现已面向个人用户实现 Credits 跨产品统一计量。无论您在 Qoder CN IDE 中完成 AI 辅助编码，还是在 QoderWork CN 中进行桌面端智能协作，都可以消耗同一份 Credits 额度——不再需要为不同产品分别订阅、分别管理。 新增 一号通用 Qo…
  - 对照：官方更新日志 v1.3.0（2026-06-20）写明个人版统一 Credits 体系上线、全产品跨产品统一计量，v0.11.x 写明原灵码升级为按 Credits 计费；账号与订阅页写明 Pro/Pro+ 的 Credits 在 QoderWork CN、Qoder CN CLI、Qoder CN IDE 等全家桶产品间统一计量

### https://help.aliyun.com/zh/model-studio/introduction-to-yungongkaiwu（直取，5761 字）

- `aliyun-yungongkaiwu-student`（续证）：…计划，向学生、教师提供优惠，旨在支持高等教育和培养科技人才。 活动时间 2025 年 11 月 11 日--2027 年 03 月 31 日 活动内容 学生优惠 面向中国高校学生（包括中国香港、中国澳门和中国台湾地区），完成实名认证后即可领取 300 元无门槛抵扣金 。该无门槛抵扣金 可抵扣 大模型的 推理费用（仅部分模型） 、 训练费用、部署费用 ，自领取之日起一年内有效。如订单退款，优惠券不返还。关于完整云工开物的活动规则可以点击 活动规则 查看。 具体抵扣范围与使用限制，请参…
  - 对照：官方活动页：活动时间 2025-11-11 至 2027-03-31；中国高校学生完成实名认证后领 300 元无门槛抵扣金，抵扣部分模型推理、训练与部署费用，自领取之日起一年内有效；2026-07-14 之后领取的不支持抵扣三方直供模型等指定商品

### https://help.aliyun.com/zh/model-studio/model-pricing（直取，91441 字）

- `deep-bailian-limited-free`（改值）：…元 忙时 27 元 闲时 13.5 元 100 万 Token deepseek-v4-flash-0731 上下文缓存 享有折扣 忙时 3 元 闲时 1.5 元 忙时 9 元 闲时 4.5 元 100 万 Token deepseek-r1-distill-qwen-1.5b 限时免费 deepseek-r1-distill-llama-70b 目前仅供免费体验 免费额度用完后不可调用，推荐使用 深度思考 、 DeepSeek-阿里云 、 Kimi-阿里云 作为替代模型 100 万 Token 美国（弗吉尼亚） 模型 ID（Model ID） 服务部署范围 输入单价（每百万 Token） 输出单价（每…
  - 对照：官方价格页逐个对照：deepseek-r1-distill-qwen-1.5b 限时免费、facechain-facedetect 限时免费；decision-model-preview 北京/新加坡均标限时免费且注 2026-12-14 下线；「目前仅供免费体验、免费额度用完后不可调用」的模型远不止原条目写的 11 款（qwen-audio-turbo/latest、qwen2-audio-instruct、qwen-audio-chat、wanx-x-painting、image-instance-segmentation、wanx-virtualmodel、virtualmodel-v2、shoemodel-v1 等）——去掉写死的款数
- `deep-bailian-pricing`（续证）：…和输出 Token 计费。 影响计费的因素：若模型支持 Batch 调用 ，其输入和输出 Token 单价均按实时推理价格的 50%计费；若模型支持 上下文缓存 ，仅输入 Token 享有折扣。两者不能同时生效。 说明 下表所列的免费额度仅适用于华北 2（北京）地域。 华北 2（北京） 模型 ID（Model ID） 模式 单次请求的输入 Token 数 输入单价（每百万 Token） 输出单价（每百万 Token） 思维链+回答 免费额度 （注） 有效期：自开通百炼/模型发布/申…
  - 对照：官方价格页：按地区、模型、输入/输出分别定价，展示原价、活动优惠以控制台与账单为准；免费额度仅适用北京地域

### https://help.aliyun.com/zh/model-studio/new-free-quota（直取，15247 字）

- `deep-bailian-newuser-quota`（改值）：…en。主账号消耗了 10 万 Token，RAM 子账号消耗了 20 万 Token，qwen-max 的剩余免费额度为 70 万 Token。 不同模型（含同一模型的不同快照版本）的免费额度相互独立，不互通、不共享。 每个模型均有独立的免费额度（通常为 100 万 Token），不能跨模型合并或转移使用。 带日期后缀的快照版本（如 qwen-max-2026-05-17 ）与不带日期的最新版本（如 qwen-max ）视为两个独立模型，各自拥有独立额度。 当某个模型额度用完后，系统不会自动切换到其他有额度的模型。如需使…
  - 对照：官方新人免费额度文档原文在：仅北京地域、需实名、有效期 90 天、主子账号共享、各模型独立不互通、建议开用完即停。逐池脚本核对价格页：原 55 个池全部仍标 100 万 Token；另有 glm-5.4、qwen4-35b-a3b、qwen3.8-omni-flash、qwen-audio-3.1-understanding 四个模型新标 100 万——补进池清单，文案不再写死模型个数

### https://www.modelscope.cn/docs/model-service/API-Inference/limits.md（直取，2344 字）

- `modelscope-free-infer`（改值）：…后，才可正常使用API-Inference。 - 不同模型允许的调用并发，会根据平台的压力进行动态的速率限制调整，原则上以**保障开发者单并发正常使用**为目标。 - 支持使用魔粒兑换 API-Inference 调用，魔粒余额充足即可调用任意次数。根据所需的基础算力和模型规模，魔粒扣减分为三档：轻量模型（0.5 魔粒/次），主流模型（1 魔粒/次），旗舰模型（2 魔粒/次）。魔粒体系说明请参考（[链接](https://www.modelscope.cn/doc…
  - 对照：官方 limits.md 与 magicube/intro.md 原文逐句对照：非商业、勿用于高并发/SLA 线上任务、须绑阿里云实名账号、并发动态限速、魔粒三档扣减（0.5/1/2）、旧模型会下架；魔粒短期 24 小时/长期 90 天，基础登录 200/日、绑阿里云另 50/日且当日有效，另写明用魔粒前须验证邮箱。两页仍未公布固定每日调用次数。/v1/models 当日 42 个模型——标题去掉写死的模型个数

### https://www.electronhub.ai/（WebBridge 渲染后读取，15624 字）

- `electronhub-free-weekly`（续证）：…d the router sends each one to a low-cost, healthy provider for that model. Is there really a free plan? Yes. The free plan gives you $0.25 of weekly credits, 5 requests a minute and up to 200 free-model requests a day through ad rewards. No card needed. When do weekly credits refill? Every Sunday at 21:00 UTC, on every plan. Unused credits can roll into your Fl…
  - 对照：官方首页（渲染读取）定价与 FAQ 原文在：免费档每周 $0.25 额度、免绑卡、5 请求/分钟、看广告每天最多 200 次免费模型请求；每周日 21:00 UTC 刷新；未用额度最多 20% 转入 Flex Wallet、上限为周额的一半——与条目逐项一致

### https://www.modelscope.cn/posts/1409（WebBridge 渲染后读取，1676 字）

- `modelscope-gpu-free`（改值）：…o﻿ ModelScope Notebook 内置 JupyterLab、WebIDE 以及 Terminal，为不同水平的AI开发者提供开箱即用的交互式编程环境，无需任何运维配置即可编写、调试和运行Python代码。 注册魔搭并绑定阿里云账号，即可免费获取以下算力资源： ﻿ ﻿ ﻿ 4. 免费部署应用（提供 GPU/CPU 资源） 创空间免费部署托管应用：https://modelscope.cn/studios﻿ 使用教程：https://modelscope.cn/docs/st…
  - 对照：官方编辑部《魔搭平台免费资源 list》（2026-10-20 更新，渲染读取）：免费云端写代码入口为「我的 Notebook」，注册魔搭并绑定阿里云账号即可免费获取算力（具体额度在页面图片里，文本未给数字）；创空间 CPU 资源完全免费，GPU 需获 xGPU 资格。原条目的 36 小时 GPU/100 小时 CPU、AMD 叠至 1000+ 小时、edu 学生专属算力只见于第三方文章或官方页图片，未采信——按官方可证口径改写，额度池去掉未核实的 36 小时
