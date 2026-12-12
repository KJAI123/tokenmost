# Coding Plan 选购攻略：谁的积分最值钱，谁在挖坑

> 核实于 2026-10-27（官网/文档直核）｜ 2026-11-11 增补全网大对比总表（◆=搜索口径待 TK 复核，其余官方直核）｜ 全文只列各厂商**官方公布的数字**，官方不公布的一律标注。

选套餐前，先<a href="#plan-eligibility">核对免费档与活动资格</a>，再看额度单位和数据授权。Qoder、TRAE 和火山方舟三项规则于 2026-11-25 复核。

## 先看一张表：官方敢公布折算的只有这三家

绝大多数编程套餐的「积分」是黑箱，官方不给 token 换算。敢把公式写在文档里的目前只有三家：

| 厂商 | 计量 | 官方折算口径（原文） | 出处 |
|---|---|---|---|
| 智谱 GLM Coding Plan | 积分 | 消耗积分=(输入×系数+缓存×系数+输出×系数)÷10000；GLM-5.3 系数 6.9/1.7/24、GLM-5.3-Flash 2.3/0.56/8；1 积分=1 万加权 token | docs.bigmodel.cn/cn/coding-plan/overview |
| 讯飞 Token Plan | 积分 | 每百万 token 耗积分表：Spark-X2-Flash 输入 100/输出 200（最便宜档），GLM-5.2 800/2800，DeepSeek-V4-Pro 1200/2400 | xfyun.cn/doc/spark/TokenPlan |
| SCNet Token Plan | Credits | 官方示例：6 万 Credits ≈ 缓存命中输入 1.2 亿 / 输出 170 万 / **综合约 3000 万 tokens**（Kimi-K2.6，倍率 1.0） | scnet.cn 官方 OpenAPI 文档 |

**快算口诀**：按智谱公式，Lite 档（官网公示月付优惠 ¥94.4，标价 ¥118）周额度 10000 积分 ≈ **Flash 输出 1250 万 tokens/周**；把重活排到「非高峰时段」（工作日 14-18 点以外，按 50% 计）直接翻倍。

## 积分→token 快速换算表（仅列官方数字可推的）

- **智谱 Lite**：2000 积分/5h + 10000/周 ≈ Flash 输出 250 万/5h 或 1250 万/周（闲时口径再 ×2）
- **智谱 Pro/Max**：12000/60000 与 28000/140000（同公式线性放大）
- **讯飞基础版**：¥30/月 6 万积分 ≈ Flash 输出 3 亿 tokens 或 Kimi 综合约 3000 万
- **SCNet 基础版**：¥30/月 6 万 Credits ≈ 综合 3000 万 tokens（倍率 1.0 模型；Flash 类倍率 0.12-0.13 可放大 7-8 倍，倍率按周调整）
- **不可换算的黑箱**：Kimi（官方只给"简单请求约 ¥0.03、复杂任务约 ¥1.6"）、Claude（官方拒绝公布绝对数，Settings>Usage 进度条是唯一口径）、Copilot（AI Credits 无 token 换算）

## <span id="plan-eligibility">决策树</span>：你该买包月还是按量

1. **每天写代码 <2 小时 / 只是偶尔问问题** → 别买包月。用免费层：智谱 BigModel 的多款输入输出均免费的模型（GLM-4.7-Flash、GLM-4.6V-Flash 等，以官方定价表零价行为准）、ZCode 新用户体验套餐（以登录后 Start Plan 页面显示可领为准。[官方文档](https://zcode.z.ai/cn/docs/configuration)列出 5 天体验期，每日 GLM-5.4 300 万 token、GLM-5.3-Flash 500 万 token，期满失效）、CodeBuddy 体验版 500 Credits/月和 TRAE 国内个人版免费档。Qoder 活动资格见下方。
2. **重度但能接受限定模型** → 首选**智谱包月**：官方公式透明、闲时 5 折、Flash 限免兜底；¥49 V2 老价若还能续（老用户权益）是全场最划算档。
3. **要多模型聚合（GLM+DeepSeek+Kimi 一份钱）** → **讯飞 Token Plan ¥30 档**或 **SCNet ¥30 档**，两家都有官方折算且 Flash 类倍率极低；注意都禁 API 自动化调用（仅编程工具交互式使用）。
4. **海外模型刚需（Claude/GPT 原生）** → Claude Max/Team 订阅满 7 天可领 API credits（限 Max/Team，非 Pro）；GitHub Copilot 按新 AI Credits 体系选档。
5. **算力侧需求（微调/跑模型）** → 走 GPU 租赁（并行智算/智星云/AutoDL 学生价），别用编程套餐硬凑。

- **Qoder CN 日领活动（2026-11-27 核对）**：11 月 19 日 10:00 起，试用期、个人付费订阅及有效会员卡账号可领，免费体验版和企业订阅不适用。每天北京时间 10:00 开放一轮，在国内版桌面端、移动端或 IDE 手领 100 通用 Credits，每笔有效 30 天。活动结束时间另行公告。[查看 Qoder CN 官方规则](https://docs.qoder.cn/zh/events/100credits)
- **Qoder 国际版活动**：[查看 Qoder 国际版领取规则](https://docs.qoder.com/zh/events/100credits)。自 2026-11-19 10:00（UTC+8）起，Pro 试用期和个人付费订阅用户可在桌面端、移动端或 IDE 每日主动领 100 Credits。每笔自领取起有效 30 天，活动结束时间另行公告。国际版免费体验账号已停止新领。两版按各自账号资格和产品使用范围查看，额度分别列示。
- **TRAE 国内个人版 Free**：[查看 TRAE 国内个人版定价](https://www.trae.cn/pricing)。每月 500 个 TRAE 积分，用于产品内消费。国际版适用独立规则，通用 API 额度另查对应平台。

## ⚠️ 翻雷清单（2026 年实雷，收录站实测/官方口径）

1. **讯飞 ¥3.9 不限量 Coding Plan——已翻车**：2026-03 上线、4 月宣传"不限量"，5 月起 system busy，8-13 用户称"几乎瘫痪"（GLM 系上下文被压到 50K），8-18 微博/小红书集中退款；官方仅口头"服务器超载"。现行文档最低档已改 ¥199。教训：**超低价"不限量"不可持续，订阅一律按月不囤年卡**。
2. **GitHub Copilot 已改 AI Credits 计量**：老口径"Pro 300 / Pro+ 1000 premium requests"作废；现为 Pro $10=1500 credits、Pro+ $39=7000、Max $100=20000（官方 docs 直核）。看旧攻略买 Copilot 会算错账。
3. **Cursor 已并入 X Subscription**：SpaceX 收购 Anysphere 后（2026-08-14 交割），2026-10-12 起官方档位变成 Plus $8 / Premium $30 / Super $100 / Ultra $200 的共享池（周刷新，Grok 模型为主）。**老攻略"$20 Pro=500 fast requests"全部过期**；社区正抱怨套餐重叠混乱，建议观望再入。
4. **Kimi 新老会员双轨**：新会员（Plus ¥99 及以上）Kimi Code 取消周限额、只有 5 小时滚动窗口；老会员仍有周限额。Go 档（¥49）**没有** coding 额度，别买错。
5. **Trae 计费争议**：GitHub issue #2318 用户称 2026-02 计费变更令权益缩水 5-10 倍、GPT-5.3-Codex 仅 Ultra 档可用。国内个人版采用积分制，下单前查上文的国内个人版定价。
6. **文心快码 Auto-Free"不限量"是旗舰档福利**：免费档只有补全；专业版 Auto-Free 限 150k tokens/h；"不限量至 2026-12-31"绑 ¥199/月旗舰版（官方文直核）。看到"免费不限量"标题党的先看绑定档位。
7. **智谱多 IP 风控**：官方明文禁共享、3 次违规封号，社区已有"服务器+多 IP+出差"被封 Lite 的实锤。单人单环境最安全。
8. **火山协作奖励计划**：火山引擎可永久使用合作期内已授权的协作奖励数据。撤回授权后，后续调用数据停止提供，个人参与随之结束。部分模型会按公告退出。参与前请[查看火山方舟协作奖励计划规则](https://docs.volcengine.com/docs/ark/collaboration-reward-program?lang=zh)，核对授权条款与在列模型。

## 全网大对比总表（2026-11 增补，22 个套餐一屏看完）

> 口径：官方定价页/文档直核优先；搜索补充的标 ◆（未经站内直核，TK 巡检复核中）。「≈综合 tokens」按各家官方折算或官方示例，跨家仅作量级参考。

### 国内（¥ 计价）

| 厂商/套餐 | 月费 | 额度口径 | 编程工具兼容 | 备注 |
|---|---|---|---|---|
| **讯飞 Token Plan 基础版** | **¥30** | 6 万积分 ≈ Flash 输出 3 亿 / Kimi 综合 3000 万 | 官方编程工具（禁 API 自动化） | **正规最低档**；¥3.9 不限量前车之鉴 |
| **SCNet Token Plan 基础版** | **¥30** | 6 万 Credits ≈ 综合 3000 万（Flash 倍率 0.12-0.13 → 放大 7-8 倍） | 同上（禁 API 自动化） | 与讯飞并列最低；倍率玩法上限更高 |
| 阿里云百炼 Token Plan ◆ | ¥39 / ¥139 / ¥499 | Credits 11,500 / 45,000 / 180,000 | 千问桌面端+Qoder+Qwen Code+Claude Code 通享 | 原 Coding Plan（Lite 首月 ¥7.9 已停售，Pro 曾 ¥39.9）；一份钱捆 Qwen3.5+GLM+Kimi+MiniMax；用量包 ¥100/2 万 Credits |
| 智谱 GLM Coding Plan Lite | ¥94.4 官网展示 / ¥118 标价 | 2000 积分/5h + 10000/周 ≈ Flash 输出 1250 万/周（闲时 ×2） | Claude Code/Cline/OpenCode 等 | **公式最透明**；老用户 ¥49 V2 若能续=全场最划算；禁多 IP |
| 智谱 Pro / Max | ¥269 起 / ¥885 起（官方页为准） | 12000/60000 与 28000/140000 积分 | 同上 | 同公式线性放大 |
| Kimi 会员（Plus ¥99+） | ¥99 起 | Kimi Code 5 小时滚动窗（新版取消周限） | Kimi Code | ⚠️ Go ¥49 档**无** coding 额度 |
| 通义灵码 专业版 ◆ | ¥49/人/月 | 官方未公布 token 换算 | 自家 IDE/插件 | 深度适配千问 3 |
| TRAE 国内个人版 Free | ¥0 | 500 TRAE 积分/月 | TRAE 产品内 | 国际版按独立规则 |
| Qoder CN | 以国内定价为准 | 固定月赠待核；符合条件可日领 100 通用 Credits | Qoder CN 产品 | 国内版活动资格见上文 |
| CodeBuddy（腾讯）◆ | 积分制两档（500/2000） | 补全免费 5000 次/月，会员无限 | 自家 IDE | 官方页金额未列全，TK 复核 |
| 文心快码 | ¥199（旗舰） | Auto-Free「不限量至 2026-12-31」绑旗舰档；免费档只有补全 | 自家 | 「不限量」标题党重灾区 |

### 海外（$ 计价）

| 厂商/套餐 | 月费 | 额度口径 | 编程工具 | 备注 |
|---|---|---|---|---|
| GitHub Copilot Pro / Pro+ / Max | $10 / $39 / $100 | AI Credits 1500 / 7000 / 20000 | VS Code/JetBrains 等 | 老「300 premium requests」口径已作废 |
| Claude Pro | $20（年付 $17） | 黑箱（Settings>Usage 进度条） | Claude Code | 满 7 天 Max/Team 可领 API credits |
| Claude Max 5x / 20x | $100 / $200 | 5× / 20× Pro 用量 | Claude Code | 官方拒公布绝对数 |
| ChatGPT Plus | $20 | Codex 随档 | Codex/Claude 类工具 | — |
| ChatGPT Pro 100 / 200 / 500 ◆ | $100 / $200 / $500 | 5× / 10-20× / 顶级（主打 Codex） | Codex | ⚠️ 10-30 起 $200 档 Codex 用量**砍半**；$500 新档顶配 |
| Cursor X Subscription | Plus $8 / Premium $30 / Super $100 / Ultra $200 | Credit 池周刷新，Grok 系为主 | Cursor IDE | SpaceX 收购后新体系；老攻略全过期 |
| Windsurf Free / Pro / Max ◆ | $0 / $20 / $200 | ~25 / ~500 credits / 重度档；Pro 主打 SWE-1.5 无限 | Windsurf IDE | 被 Devin 收购，定价页已跳转 devin.ai |

### 怎么选（30 秒版）

1. **月预算 ≤¥30**：讯飞或 SCNet 基础版（二选一，SCNet Flash 倍率更狠）
2. **¥100 内要透明**：智谱 Lite（公式公开+闲时五折+Flash 兜底）
3. **要多模型一网打尽**：阿里云百炼 Token Plan ¥139 档（Qwen+GLM+Kimi+MiniMax 四家通享）
4. **Claude/GPT 原生抽 fart**：Claude Max 5x $100 或 ChatGPT Pro 100 $100；重度 Codex 直接看 $500 档
5. **极客低价**：Cursor Plus $8（Grok 生态）
6. **不花钱**：先看 TRAE 国内个人版的每月 500 积分、智谱 Flash 限免和 Copilot Free，按各自规则使用。

## 一句话总结

**要透明买智谱（有公式），要便宜买讯飞/SCNet 基础档（¥30 有官方折算示例），要白嫖先薅各家免费层，翻雷区记住一条：所有"不限量"都问一句"限制条件写在哪一页"。**

---
**核实于 2026-10-27**。来源列表：
- 智谱官方文档（.md 直核）：https://docs.bigmodel.cn/cn/coding-plan/overview ｜ /usage-revision ｜ /faq ｜ /usage-notes
- 讯飞官方文档：<span style="overflow-wrap:anywhere">https://www.xfyun.cn/doc/spark/TokenPlan.html</span> ｜ /CodingPlan.html
- SCNet 官方文档：<span style="overflow-wrap:anywhere">https://www.scnet.cn/ac/openapi/doc/2.0/moduleapi/plans/token-plan.html</span>
- 讯飞 3.9 翻车复盘：https://post.smzdm.com/p/a4q5znk8 ｜ 新浪财经实测：http://finance.sina.com.cn/wm/2026-04-20/doc-inhvcewk6911910.shtml
- Copilot AI Credits：https://docs.github.com/en/copilot/get-started/plans-for-github-copilot
- Cursor/X Subscription：https://cursor.com/pricing ｜ https://x.ai/news/x-subscription
- Kimi 会员权益：https://www.kimi.com/code/docs/kimi-code/membership.html
- 文心快码价格与 Auto-Free：https://cloud.baidu.com/article/8412345（官方域）
- Trae 国内价目：https://www.trae.cn/pricing ｜ 计费争议：https://github.com/Trae-AI/TRAE/issues/2318
- Kimi K3 与多 IP 封号案例（中置信）：linux.do / Telegram 社区帖
