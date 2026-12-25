# 外链批次回执 2026-12-24（第六批：轮查 17 发 + 新投 3 PR，steven2358 因通道全关淘汰）

> 口径：backlinks-1000 授权边界全程遵守——不买链、不群发、不新开账号、不付费、不代解验证码、不催审、不动旧 PR；凭据走 `git credential fill`（token 只在进程内，未落盘未回显）；账号 KJAI123（noreply 邮箱），每仓单提交，PR/issue 均含披露行（I maintain TokenMost）与核验日期（2026-12-24）。
> 投前复核：逐仓三查（CONTRIBUTING 全文 + PR 模板 + 近期被合并 PR 的 diff 形态）+ README tokenmost 查重（四仓均 0 命中）+ involves:KJAI123 查重（四仓均 0）+ 上游 HEAD 提交前后一致性校验（submit.py 内建 assert）。
> 站点存活：tokenmost.com / en.html 均 HTTP 200（2026-12-24 patrol 实测）；deals.json 同日实抓：273 published / 222 verified（最新核验批 2026-12-24）。文案数字仅在正文用「270+ published entries as of 2026-12-24」，未写「每日核验/过期自动下架」类未证表述；条目行不带数字。

## 一、轮查结果（12-24 实测，对 12-23 台账口径的修正）

**状态变化 1 处：**
- **DobroslavRadosavljevic/awesome-startup-deals #17：open → ❌ closed 未合并**（2026-12-18 23:11 UTC，落在 12-16 与 12-23 两次轮查之间故漏记）。维护者留言：*「the linked ledger focuses on general API quotas, trials and discounts. A dedicated directory of startup credit programs with founder eligibility would fit the Deal Aggregators section.」*——口径不符婉拒（与 #8 FreeToken 同型）。按纪律不重投；closed 不收录累计 **6 发**。

**其余在途全部干净（0 新评论 0 新 review 0 CI 拒绝）：**

| 仓 | 编号 | 状态（12-24） | 备注 |
|---|---|---|---|
| mahonzhan/awesome-coding-plan | #44 | 🔄 open | 0 评论 0 review（41 天） |
| mehmetkahya0/AI-Catalog | #205 | 🔄 open | 2 评论+1 review 均为 12-01 及以前；维护者终审婉拒口径未变，留置不催 |
| mdruhulkuddus/awesome-free-ai-tools | #83 | 🔄 open | 0/0 |
| 12britz/awesome-free-models | #98 | 🔄 open | 0/0 |
| ShaikhWarsi/free-ai-tools | #136 | 🔄 open | 0/0 |
| best-of-ai/ai-directories | #527 | 🔄 open | 0/0 |
| mahseema/awesome-ai-tools | #2827 | 🔄 open | 0/0（仓停滞，慢周期预期） |
| hilmanski/freeStuffDev | #2333 | 🔄 open | 0/0 |
| chid/awesome-free-ai | #19 | 🔄 open | 0/0 |
| ai-for-developers/awesome-ai-coding-tools | #1594 | 🔄 open | 0/0 |
| howardpen9/awesome-ai-api-proxy | #312 | 🔄 open | mergeable=true / **mergeable_state=behind**（base 有新提交，PR 落后；CI「Validate PR」仍未被维护者放行） |
| taishi-i/awesome-ChatGPT-repositories | #451 | 🔄 open | base=develop，mergeable_state=**clean**；develop raw JSON `free-ai-tokens` 0 命中（**尚未合并**）；下次周度再生成约 12-28 为验收点 |
| WangRongsheng/awesome-LLM-resources | #450 | 🔄 open | mergeable=true / clean，慢队列正常 |
| pnnnhan99/awesome-free-dev-tools | #99 | 🔄 open | mergeable 暂态 null/unknown（GitHub 未算完），0/0 |
| panxunying/ai-coding-welfare | #63 | 🔄 open（Issue） | 0 评论 |
| ruanyf/weekly | #14427 | 🔄 open（Issue） | 0 评论（按期选稿机制） |

**在途口径修正**：12-23 台账「18 发」实为 17 发口径混入已关闭的 #17（12-18 关）与已合并 #80；12-24 实测在途 **16 发**（14 PR + 2 Issue），加本轮新投 3 PR = **19 发**。

**已收录 6 处 live 存活核查（本轮全部复抓 raw，均 ✅）：**

| 收录位 | 证据 |
|---|---|
| IrtezaAsadRizvi/ai-megalist #81 | raw README 行在（`tools/tokenmost.md` 链接）；tools/tokenmost.md 200（3,282 字节，tokenmost.com 5 处） |
| dalisoft/awesome-ai-coding #171 | raw **master** 分支 README 行在（`TokenMost → https://tokenmost.com/en.html`）。⚠️ 该仓默认分支是 **master 非 main**（12-24 起轮查脚本用 main 抓会 404，已修正）；仓 12-24 04:53 UTC 仍有 push |
| cssmagic/Awesome-AI #80 | README.md 与 README.zh.md 双语行均在（tokenmost.com 直链） |
| jiuyuan233/wool-gathering #1 | KJAI123/tokenmost 与 KJAI123/free-ai-tokens 两行在——**经受住每日自动更新冲刷** |
| Darkmintis/NoCost #56 | raw tools.json `url: https://tokenmost.com/en.html` 在位 |
| DMS-Menula/developer-starter-pack-2027 #64 | raw README 行在（en.html 直链+核验日期描述） |

**live_verified = 6 处维持。**

## 二、候选侦察（新关键词族 8 组 + 复评往轮暂缓 9 仓）

搜索词：`awesome ai deals in:name` / `free ai freebies in:name` / `ai starter credits` / `awesome ai resources list` / `free ai quota` / `AI 薅羊毛` / `free llm credits list` / `awesome ai tools 2026` / `awesome generative ai` / `awesome ai lists` / `free ai tools curated list` / `AI 免费额度 清单` / `awesome 免费` / `topic:awesome topic:ai pushed:>2026-12-01` / `awesome free ai website` / `ai deals tracker list` / `awesome ai catalog`。
候选池 ~30 仓，深 vetting 10 仓（repo 元数据 + 近 30 天合并 + CONTRIBUTING/CLAUDE.md/PR 模板 + README 节结构 + 查重），短名单 4，实投 3。

### 入选 4 仓三查记录

| 仓 | 三查结论 |
|---|---|
| eudk/awesome-ai-tools（628★） | CONTRIBUTING 严格（8-22 词中性句、禁 superlative/价格/用户数/free 宣称、字母序、单仓单 PR、要独立证据）；PR 模板在 `.github/pull_request_template.md`；**当日（12-24）有人工合并 #1214**（README-only +3 行）；README 无自动再生成标记；Model comparison & pricing 节先例=Price Per Token/HandyAI/AI Models Catalog（比价/计数站）——落点合身 |
| dukeluo/awesome-awesome-ai（140★） | CONTRIBUTING+PR 模板齐全；**近 30 天 2 合并（外部作者）**、12-20 刚做「Last audited」；AI Directories 节按**星数降序**插入（12920→5146→4579→我方 5★ 末位如实）；早期仓走 criterion 4 例外条款（PR 正文主动披露 5★）；README 无自动再生成 |
| dr-mushtaq/Awesome-AI-Tools-Resources（10★） | CONTRIBUTING 宽松（fork→加行→PR，15-20 词描述+Tags）；**近 30 天 35 合并（外部作者，12-24 当日仍在并）**；Important Github Repo 节先例=Awesome AI Startups（#202 同款目录引用）；README-only 表格行形态 |
| steven2358/awesome-generative-ai（12,920★） | CONTRIBUTING 明文「11-20 起 PR 限协作者」→改走 issue 通道；**实测 POST /issues 返回 404**（最小 payload 重试同样 404；配额充足 4939 剩余；仓内最后一个外部 issue 停在 11-20 11:27，此后无人成功开过 issue）；discussions=false——**三条通道全关，淘汰**（未做任何代发/绕行尝试） |

### 淘汰名单（本轮新判定，防重复调研）

| 候选 | 判定 | 原因 |
|---|---|---|
| xioanchin/awesome-launch-platforms（5★，JSON 真源、12-23 一天并 9 个、队列仅 1） | ❌ 硬门槛不满足 | CONTRIBUTING 要求条目平台「**clear way to submit products**」；tokenmost.com 无投稿通道（无 submit 页/无邮箱/无 issue 通道，页脚仅交流群+RSS+数据开源）——情报站非收稿目录，伪造 submit_url 违反诚实原则，弃投 |
| Sagargupta16/awesome-mcp-servers（847★，30 天 34 合并） | ❌ 口径 | 全仓 MCP server 条目+Tutorials 节为 MCP 教程；TokenMost 非 MCP，无落点 |
| Zijian-Ni/awesome-ai-agents-2026（262★） | ❌ 口径+形态 | 近期合并全为维护者自并（站点构建 PR）；1.2MB README 为站点生成型；条目=agents/模型 |
| Kashan-2912/awesome-free-ai-credits（0★） | ⏸ 零合并暂缓 | 主题 100% 对口且 CONTRIBUTING 正规，但 0 closed PR、无合并记录可证「接受投稿」 |
| RomeroYang/free-llm-api-deals（13★） | ⏸ 零合并暂缓 | 0 PR；仓自维护型 |
| alexxcastle/awesome-free-ai-deals（0★）/ yanstu/awesome-free-ai-cloud-deals（0★，条目指向 shop.coolhs.com 自家博客）/ gaohuazi/awesome-ai-free-deals（0★，每日自动更新） | ⏸ 零合并暂缓 / ❌ | 同上规则；yanstu 另有落点不明 |
| 289847729/free-ai-tokens（9★）等同名系 | ❌ 避嫌 | 与我方数据集仓同名，实为第三方竞品追踪仓，不可投也不可混淆 |
| haiying-ai/ai-freebie-radar（10★）/ qunqin24/Pulse（712★）/ dengdeng00001/ai-quota-tracker | ❌ 口径 | 自身是追踪产品/工具，非收稿清单 |
| 往轮暂缓复核（9 仓） | ⏸ 维持 | avinash201199/awesome-startup-credits（最新合并仍 10-29）、wsxiaoys/awesome-ai-coding（push 03-02）、0voice/awesome-ai-tools（04-18）、filipecalegario/awesome-vibe-coding（04-16）、aishwaryanr/awesome-generative-ai-guide（30.7k★ push 12-20 但零合并）、submitaitools/Free-AI-Directories（0/4）等——全部无新人工合并信号 |

**宁缺毋滥率：候选池 ~30 → 提交 3，第 5 发无合格候选（如实留空）。**

## 三、本轮提交（3 PR，全部披露维护者身份；每仓一提交；作者 noreply 邮箱）

| # | 仓 | PR | 落点 | diff | 状态 |
|---|---|---|---|---|---|
| 1 | eudk/awesome-ai-tools（628★） | [#1240](https://github.com/eudk/awesome-ai-tools/pull/1240) | Foundation Models & APIs › Model comparison & pricing 节末（Price Per Token 行后，字母序 T 收尾）；条目=tokenmost.com/**en.html** | README.md **+1/−0**（commit 8ce863b3） | 🔄 open，mergeable=clean；PR 模板全填（关系=creator、独立证据=cssmagic #80 / dalisoft #171 收录行 + free-ai-tokens 数据集日更） |
| 2 | dukeluo/awesome-awesome-ai（140★） | [#26](https://github.com/dukeluo/awesome-awesome-ai/pull/26) | AI Directories 表末行（星数降序最后位；条目=KJAI123/tokenmost 仓 + stars/last-commit 双徽章） | README.md **+1/−0**（commit 55749750） | 🔄 open，mergeable_state=unstable（CodeRabbit CI in progress，机器人摘要评论 1 条，无人工反馈）；PR 模板六项 checklist 全勾+早期仓（5★）主动披露，走 criterion 4 例外条款 |
| 3 | dr-mushtaq/Awesome-AI-Tools-Resources（10★） | [#207](https://github.com/dr-mushtaq/Awesome-AI-Tools-Resources/pull/207) | Important Github Repo 表（Awesome AI Startups 行后，#202 目录引用同款先例；条目=KJAI123/tokenmost 仓，描述内嵌 en.html 直链） | README.md **+1/−0**（commit 2ceb6b6） | 🔄 open，mergeable=clean |

**文案四版独立改写**（无群发同句）：
1. eudk：`Directory of AI credit and discount offers from official providers, marking each entry with the date it was last checked.`（20 词中性句，合规其 8-22 词规则，无 free 宣称）
2. dukeluo：`Source code of TokenMost (tokenmost.com), a directory tracking AI credit and discount offers across providers, each entry marked with its latest check date.`
3. dr-mushtaq：`Source code of TokenMost (https://tokenmost.com/en.html), an AI credit and discount tracker with a last-checked date on every entry; open data as deals.json / llms.txt / RSS`
4. steven（已淘汰未发出）：`Tracks which AI provider credit and discount offers are currently live, with official links and last-checked dates.`

正文数字口径统一：`270+ published entries as of 2026-12-24`（deals.json 12-24 实抓 273 published / 222 verified，带日期口径防腐坏）；「每条附官方来源与核验日期」保守句式沿用。

**steven2358 投放尝试记录**：r4_steven.py 完整 issue 文案已备（含 More lists 粘贴行+Discoveries 备选+披露），POST 实测 404 两次，确认通道不可用后停止，未尝试任何绕行（不加号、不邮件——邮件亦被维护者明文排除）。

## 四、工程坑沉淀（本轮）

1. **github.com `.diff` 端点**：`/pulls/N.diff` 406（无 UA）/302（重定向），正解=`https://patch-diff.githubusercontent.com/raw/<owner>/<repo>/pull/<N>.diff` + `-L`。
2. **dalisoft/awesome-ai-coding 默认分支是 master**——轮查 raw 路径写 main 会 404（本轮已现场修正并复核收录位）。凡旧收录位轮查，分支名以 API `default_branch` 为准，勿假设 main。
3. **Issue 创建 404 ≠ issues 关闭**：`has_issues:true` 且 1413 open 仍可能对外 404（interaction 限制类）。判定通道可用性要以「实测 POST + 最近外部 issue 时间」双证据。
4. submit.py 直接复用 12-20 版时 WORKROOT 目录不存在会 FileNotFoundError——clone 前需 makedirs（已修）。

## 五、下轮待办

1. **在途轮查口径 19 发**（16 存量 + 新 3）；重点：**#451 合并后**的 develop/main JSON grep `free-ai-tokens` + 周度再生成（约 12-28）后 README grep `tokenmost`（#370 教训最终验收）；#1240（该仓当日合并节奏，或最快出结果）；#26 的 CodeRabbit 结论与维护者态度；#207（35 合并/30 天，快）；#312 的 base 落后是否被维护者处理。
2. 三个新收录位例行抽查继续（NoCost/starterpack/cssmagic）；dalisoft 仓收录位轮查记住 master 分支。
3. 30 天无信号池：#99（至 1-19）、#63、#2827 维持不催审。
4. 第 5 发缺口：xioanchin 若日后出现「目录类收稿」以外口径（如普通资源节）或 tokenmost 上线公开投稿通道，可重启评估；Kashan/alexxcastle/RomeroYang 若出现首个合并记录即升级为候选。
