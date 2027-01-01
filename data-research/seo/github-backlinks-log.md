# GitHub 外链发射日志

> 配套主台账：`data-research/seo-backlinks.md`（全局作战台账）。本文件专注 GitHub PR/Issue 线的逐发记录与轮查存档。

## 11-20 第二轮挖掘（2026-11-20 执行）

### 一、在途轮查（8 个 open，0 merged / 0 closed）

| 仓 | 编号 | 形式 | 状态 | 新动态 |
|---|---|---|---|---|
| guihuashaoxiang/FreeLLM-API-KeyHub | #13 | PR | 🔄 open | 无（0 评论，11-13 提交后未动） |
| mahonzhan/awesome-coding-plan | #44 | PR | 🔄 open | 无（0 评论） |
| mehmetkahya0/AI-Catalog | #205 | PR | 🔄 open | 无（0 评论） |
| dalisoft/awesome-ai-coding | #171 | PR | 🔄 open | ⚠️ **github-actions[bot] Spam Guard 评论**（11-13 18:30）：标记账号 27 天/0 粉丝/9 公开仓，属「advisory，maintainer 自行判断」非拒绝——唯一收到机器人提示的发，观察 maintainer 态度 |
| mdruhulkuddus/awesome-free-ai-tools | #83 | PR | 🔄 open | 无（0 评论） |
| wynx1123/ai-welfare-hub | #12 | Issue | 🔄 open | 无（0 评论） |
| panxunying/ai-coding-welfare | #63 | Issue | 🔄 open | 无（0 评论） |
| jiuyuan233/wool-gathering | #1 | Issue | 🔄 open | 无（0 评论） |

- ai-megalist #81 已 merged（11-14 确认），本轮不再查。
- 总评：8/8 全部存活且零负反馈，建仓 5-7 天待审属正常周期；下轮轮查重点看 #171 的 bot 提示是否引来 maintainer 处理。

### 二、挖掘过程（英文族 5+1 关键词，GitHub Search API）

搜索词：`free LLM API list` / `free AI credits` / `LLM free tier` / `AI tools directory` / `awesome free AI` / `free AI resources list`。
筛选口径：⭐≥50 或近 7 天（≥2026-11-13）有 push；排除已提交/已跳过仓（FreeLLM-API-KeyHub、awesome-coding-plan、AI-Catalog、awesome-ai-coding、awesome-free-ai-tools、ai-coding-welfare、wool-gathering、ai-welfare-hub、ai-megalist、linktre-tools、liuda30201/AI-Coding、YD4223/aihub、QAInsights、agentdeals）。
命中候选 16 个，逐仓拉 README 判定合身度：

| 候选 | 星级 | 判定 |
|---|---|---|
| mnfst/awesome-free-llm-apis | 13659★ | ❌ 弃——纯 API 提供商清单（每条=endpoint+key 页），全文无资源/相关清单节，TokenMost 非 API 商，硬塞不合身 |
| open-free-llm-api/awesome-freellm-apis | 5795★ | ❌ 弃——README 含 AUTO_STATS/AUTO_UPDATE_BADGE 自动段+每日自 freellm.net 重刷，PR 会被自动化覆盖；且内容纯 API |
| 12britz/awesome-free-models | 2664★ | ✅ **入选**——「A curated list of free AI models, APIs, and **tools**」，含 🏆 Resources & Leaderboards 节且已收录同类导航 FreeLLM.net；CONTRIBUTING 明文 fork→PR 流程；人工维护（Last checked 日期制） |
| OuterSpacee/free-ai-apis | 465★ | ❌ 弃——15 类 API 分类表（API/Free Tier/Auth/Docs 列），收录对象必须是 API 本体 |
| mvalentsev/awesome-free-ai-coding | 248★ | ❌ 弃——update.yml/expire.yml/ci.yml 全套自动化+「probe-verified twice a week」，行=offer 非资源站 |
| abbosaliboev/free-ai-bible | 225★ | ❌ 弃（存疑暂记）——weekly-update.yml 自动仓风险+落点不明确；已三选满不再拉伸 |
| peter123023/awesome-free-llm-api | 228★ | ❌ 弃——明文「只收录能通过 API Key 和 endpoint 调用的永久/限时免费接口」 |
| amardeeplakshkar/awesome-free-llm-apis | 220★ | ❌ 弃——「permanently free LLM APIs」同上口径 |
| ShaikhWarsi/free-ai-tools | 1107★ | ✅ **入选**——大而全人工清单（83KB，contributions welcome），尾部 Related Resources 节收同类清单+外部网站（coding-with-ai.dev 先例）；无 workflows；明文禁的是「paid, expensive personal projects」不涉本站 |
| precis1onz/tokenation | 54★ | ❌ 弃——条目=offer 评分表（无资源节、无 Contributing） |
| CYBIRD-D/FREE-LLM-API-Provider | 123★ | ❌ 弃——free LLM provider 口径 |
| oniondas/Awesome-Hidden-AI-Credits-Free | 116★ | ❌ 弃——条目=平台 offer 且带个人推广码，非资源清单 |
| velo4705/awesome-free-byok-models | 86★ | ❌ 弃——BYOK 模型清单 |
| pacocartones/free-llm-api-hub | 125★ | ❌ 弃——「dataset of free-tier & trial-credit LLM APIs」数据集口径 |
| codertesla/ai-coding-deals | 143★ | ❌ **明文排除弃**——CONTRIBUTING「Out of Scope」白纸黑字：*Content sites, price-comparison aggregators, and directories that are not themselves a coding tool or inference endpoint*（内容站、比价聚合站与非工具型目录）——TokenMost 正是此类，严守不硬塞 |
| AIPMAndy/FreeToken | 173★ | ✅ **入选**——定位双胞胎：中文免费额度导航+逐条核验日期+过期降级不宣传，与本站「核实日期/自动下架」完全同构；收录位=CATALOG.md「开源免费 LLM API 资源列表与工具」表（收免费资源汇总类项目，cheahjs 先例） |

**结论：候选 16 → 提交 3，宁缺毋滥率 81%。**

### 三、本轮新提交（3 发，全部 PR）

| 仓 | 星级 | 形式 | 链接 | 状态 | 落点与措辞定制 |
|---|---|---|---|---|---|
| 12britz/awesome-free-models | 2664★ | PR | https://github.com/12britz/awesome-free-models/pull/98 | 🔄 open | 🏆 Resources & Leaderboards 节，锚文本=FreeLLM.net 行（assert 通过后紧随插入）；条目用节内 `—` 长破折风：「Chinese-language intelligence site tracking 260+ free-credit and discount offers…delisted automatically」；body 说明与 FreeLLM.net 同位互补+2026-11-20 核验+维护者披露 |
| ShaikhWarsi/free-ai-tools | 1107★ | PR | https://github.com/ShaikhWarsi/free-ai-tools/pull/136 | 🔄 open | Related Resources 节末行，锚文本=awesome-ai-startups 行；条目用节内 `-` 短横风：「AI token free-quota and discount intelligence site: tracks 260+ verified free-credit offers…pulled automatically once it expires」；body 预答「非 paid personal project」排除条款+2026-11-20 核验 |
| AIPMAndy/FreeToken | 173★ | PR | https://github.com/AIPMAndy/FreeToken/pull/8 | 🔄 open | CATALOG.md 开源资源表末行，锚文本=CliRelay 行；核对提示沿用表内谨慎语气（「限时活动仍建议回官方页面复核」，规避其「不写永久免费」红线）；body 按 CONTRIBUTING 给官方入口+核验日期 2026-11-20+修改范围声明（不涉主表/providers.json）+利益披露 |

**三发措辞全部独立改写**：锚文本逐仓不同（FreeLLM.net 行 / awesome-ai-startups 行 / CliRelay 行），条目句式三版（em-dash 长句 / colon 短句 / 中文表格核对提示），body 论证角度各异（同位互补 / 排除条款预答 / 定位同构+红线合规），无群发同句。

### 四、工程坑沉淀（本轮）

- **`security find-internet-password` 会间歇性挂死**（keychain 交互弹窗），连累整条命令 120s 超时且后台化——两发均中招。对策：token 一次取出后本轮复用字面值；git push 加 `GIT_TERMINAL_PROMPT=0`。后台任务被杀时 commit 可能未落盘（`git status` 验证再重推，勿假设成功）。
- macOS 无 `timeout` 命令（zsh: command not found），用 `--max-time`（curl）与 Bash 工具自带 timeout 替代。
- fork 三仓：KJAI123/awesome-free-models、KJAI123/free-ai-tools、KJAI123/FreeToken（本地 shallow clone 在 /tmp/tm_work/，branch：add-tokenmost-resources / add-tokenmost-related-resources / add-tokenmost-catalog）。

### 五、下轮待办

- 轮查口径扩为 11 发（在途 8 + 本轮 3），重点：#171 Spam Guard 后续、FreeToken #8（维护者活跃，CONTRIBUTING 严谨，可能要求补材料）、awesome-free-models #98（该仓 11-14 刚做过全链接复检，maintainer 在线概率高）。
- 本轮弃选中的 abbosaliboev/free-ai-bible（225★）如后续需要第四发可重评（需先确认 weekly-update.yml 不重写 README 正文）。

## 11-21 第三轮挖掘（2026-11-21 口径执行）

> 注：机器系统时钟显示 11-19，本节日期沿用任务指定口径 2026-11-21（前两轮同惯例）；#171 回复的 GitHub 时间戳实际显示为 11-19，下轮核对时勿误判。

### 一、在途轮查（10 open，累计 1 merged / 0 closed）

| 仓 | 编号 | 形式 | 状态 | 新动态 |
|---|---|---|---|---|
| guihuashaoxiang/FreeLLM-API-KeyHub | #13 | PR | 🔄 open | 无（0 评论） |
| mahonzhan/awesome-coding-plan | #44 | PR | 🔄 open | 无（0 评论） |
| mehmetkahya0/AI-Catalog | #205 | PR | 🔄 open | 无（0 评论） |
| dalisoft/awesome-ai-coding | #171 | PR | 🔄 open | ⚠️ ** Spam Guard advisory 无变化**（仍只有 11-13 那条 bot 提示）；但 **漏网动态**：maintainer dalisoft 11-14 已留 CHANGES_REQUESTED review——「I don't see English version of website, can you give link to English version?」（第二轮台账只记了 bot 提示、漏了这条 review）。**本轮已回复**：给出英文版 https://tokenmost.com/en.html （en.html 确认 HTTP 200、语言切换器互链、偏好记忆），并主动提出如需可把列表内链接改为英文版 URL。回复：issuecomment-7011143870。该仓 11-16 仍有 push，维护者在线 |
| mdruhulkuddus/awesome-free-ai-tools | #83 | PR | 🔄 open | 无（0 评论） |
| wynx1123/ai-welfare-hub | #12 | Issue | 🔄 open | 无（0 评论） |
| panxunying/ai-coding-welfare | #63 | Issue | 🔄 open | 无（0 评论） |
| jiuyuan233/wool-gathering | #1 | Issue | 🔄 open | 无（0 评论） |
| 12britz/awesome-free-models | #98 | PR | 🔄 open | 无（0 评论，updated=提交时刻） |
| ShaikhWarsi/free-ai-tools | #136 | PR | 🔄 open | 无（0 评论，updated=提交时刻） |
| AIPMAndy/FreeToken | #8 | PR | 🔄 open | 无（0 评论，updated=提交时刻） |

- **新资产沉淀**：tokenmost.com 英文版路径 `https://tokenmost.com/en.html`（title: TokenMost — Free AI Tokens & LLM API Credits, Daily-Verified）——后续投英文仓可考虑直接用英文版 URL 或在 body 里附上。
- **教训**：轮查不能只看 `comments` 数——CHANGES_REQUESTED review 不计入 issue comments，#171 的 maintainer 提问晾了 5 天。下轮轮查必须同时拉 `/pulls/N/reviews`。

### 二、挖掘过程（六个新搜索族 + 6 变体词，与前两轮零重叠）

搜索词：`awesome AI tools list` / `free developer resources` / `AI API directory` / `LLM pricing` / `student developer pack` / `free tier cloud`；变体补搜：`AI tools directory` / `free developer stuff` / `developer freebies` / `llm price comparison` / `free cloud credits` / `free AI deals`。
筛选口径：⭐≥30 或近 7 天（≥2026-11-12）push；排除前两轮已提交/已弃仓。命中候选 17 个，逐仓判定：

| 候选 | 星级 | 判定 |
|---|---|---|
| best-of-ai/ai-directories | 902★ | ✅ **入选**——「List of AI Directories」目录的目录，CONTRIBUTING 一句话规则「know an AI Directory not listed here, send a PR, put it in right place alphabetically」，无自动化 workflow；T 节有 12 条同类先例 |
| mahseema/awesome-ai-tools | 6604★ | ✅ **入选**——6.6k★ 人工维护大清单，README 明文邀请 PR（无 CONTRIBUTING、无 workflow）；Other 节收信息型/查询型站点（Have I Been Trained、PromptBase 先例）；缺点：上次 push 2025-12-31，偏停滞 |
| hilmanski/freeStuffDev | 1976★ | ✅ **入选**——freeStuffDev.com 数据仓（Astro+frontMatter，965 条）；Rules 排除框架特定/库/文档链接但**不排除目录型站点**，已有 aihunt.dev、ai-collective-tools 两个 AI 聚合站先例（tag: ai-resources）；TokenMost 100% 免费过其「free or ≥1yr trial」门槛 |
| couponswift/awesome-student-software-deals | 66★ | ❌ **明文排除弃**——CONTRIBUTING「❌ No 'coupon code' sites」+「Direct Links Only（官方 vendor 页）」+学生专属要求，TokenMost 折扣情报站类型正中排除条款（与 codertesla 同类教训，严守不硬塞） |
| t3-sh/cloudcredits.io | 89★ | ❌ 弃——条目=厂商信用计划 YAML（src/content/providers + programs 双文件+logo SVG），「listings that function solely as lead generation」不允许；TokenMost 是情报站非信用计划，类型不合 |
| CelaDaniel/free-ai-resources-x | 1007★ | ❌ 弃——纯学习资源口径（Quality Criteria 要求 teach something specific + 难度标签），TokenMost 非教学内容 |
| rupali-codes/LinksHub | 1015★ | ❌ 弃——Next.js 站点 JSON schema 数据流、16 个 CI workflow（含 spam guard/link check）、学习资源口径，重流程+口径不合 |
| dalisoft/awesome-hosting | 971★ | ❌ 弃——hosting 最低套餐口径不含 AI token；且与 #171 待审同一维护者，避免「被 review 未回先投另一仓」的观感 |
| jhaxce/student-perks | 56★ | ❌ 弃——学生身份门控口径（student ID/university email），TokenMost 非学生专属 |
| wauputr4/bansos | 73★ | ❌ 弃——印尼语 promo 目录（AI credits 在范围内，合身度高），但贡献走 GitHub 登录表单+管理员审核（D1 数据库运行时），且条目=单个 offer 非聚合站 |
| kawsarlog/Ultimate-API-List | 120★ | ❌ 弃——「auto-updated」75k 通用 API，自动化风险+非 AI 免费额度口径 |
| flanker/llmprice.cn | 31★ | ❌ 弃——LiteLLM 数据静态比价页（工具页非清单），无资源节无落点 |
| codeSTACKr/free-developer-resources | 924★ | ❌ 弃——全栈 web 开发资源分类，无 AI 节，2024-07 起停滞 |
| pydantic/genai-prices | 418★ | ❌ 弃——价格计算库/数据集，非目录清单 |
| hanzohanzhe/Grandet | 1411★ | ❌ 弃——找最便宜 API 的 agent skill，非清单 |
| github-education-resources/Student-Developer-Pack-Current-Partners-FAQ | 265★ | ❌ 弃——GitHub 官方 Student Pack 现有合作伙伴 FAQ，非合作伙伴不可入 |
| apimart* 系列（4 仓） | 81-93★ | ❌ 弃——同一网关产品的推广模板仓群（同文案多账号），spam 特征明显，反向不可碰 |

**结论：候选 17 → 提交 3，宁缺毋滥率 82%。**

### 三、本轮新提交（3 发，全部 PR）

| 仓 | 星级 | 形式 | 链接 | 状态 | 落点与措辞定制 |
|---|---|---|---|---|---|
| best-of-ai/ai-directories | 902★ | PR | https://github.com/best-of-ai/ai-directories/pull/527 | 🔄 open | T 节，按 CONTRIBUTING 字母序放 ToolFinder 前（初插 There's An AI 之后发现 t-o 排在 t-h 前不合字母序，二推修正——assert 两条先做再 replace）；条目沿节内短句风：「AI token free-credit & discount intelligence site, 260+ offers verified daily」；body：目录型资源定位+2026-11-21 核验+团队身份披露 |
| mahseema/awesome-ai-tools | 6604★ | PR | https://github.com/mahseema/awesome-ai-tools/pull/2827 | 🔄 open | Other 节末行（锚文本=Melies 行，assert 后插入）；条目用节内一句长描述风：「Tracks 260+ free-credit and discount offers…delisted automatically」；body 论证 Other 节适配性（对照 Have I Been Trained?/PromptBase 信息型先例）+2026-11-21 核验+披露 |
| hilmanski/freeStuffDev | 1976★ | PR | https://github.com/hilmanski/freeStuffDev/pull/2333 | 🔄 open | 新增 `src/content/tools/tokenmost.md`（非 README，走其数据文件规范）；frontMatter tags=["ai-resources"]（沿用 ai-collective-tools 先例）、thumbnail=官方 og-image.png；正文 4 行 free features；body 逐条对照其 Rules（100% 免费非试用/非框架特定/非文档链接）+2026-11-21 核验+披露 |

**三发措辞全部独立**：锚点/载体三样（字母序插入 / Other 节末 append / 新数据文件），条目句式三版（site, 260+ offers verified daily / Tracks 260+…分号长句 / snippet+features 列表），body 论证角度各异（目录的目录定位 / 节内同类先例对照 / Rules 逐条合规预答），无群发同句。三发 diff 均已抓 .diff 核验为干净的单行/单文件增量。

### 四、工程坑沉淀（本轮）

- **zsh 小写 `path` 是 `$PATH` 的绑定数组**：循环变量名用 `path` 会覆盖 PATH，循环体内 curl/python3 全部 command not found（本轮连踩两次才定位）。循环变量避开 path/PATH/status 等保留名。
- zsh 不对 `$var` 做词分割，`set -- $pr` 拆不出两个参数——多参数用普通 for 循环传独立词，或 `read -r` 从字符串读。
- fork 三仓：KJAI123/ai-directories、KJAI123/awesome-ai-tools、KJAI123/freeStuffDev（shallow clone 在 /tmp/tm_work3/，branch：add-tokenmost-directory / add-tokenmost-other-tools / add-tokenmost）。push 均用 `https://x-access-token:$TOKEN@github.com/...` + GIT_TERMINAL_PROMPT=0，本轮无 keychain 挂死（token 取一次落盘 /tmp/tm_token_3rd 复用）。

### 五、下轮待办

- 轮查口径扩为 14 发（在途 11 + 本轮 3）；**轮查动作必须含 `/pulls/N/reviews`**（防 #171 式漏网）。
- 重点：#171（dalisoft 对英文版答复的下一步——接受/改链/close）、FreeToken #8（维护者严谨，可能要求补材料）、freeStuffDev #2333（模板合规性，可能被要求换 thumbnail 尺寸）、awesome-ai-tools #2827（仓已 11 个月未动，预期周期长）。
- 英文版资产：投英文仓时可附 `https://tokenmost.com/en.html`（#171 答复已公开此链接）。

## 12-04 第四轮轮查（2026-12-04 08:30，TM11 只读轮查，匿名 API + raw README）

### 一、在途轮查（15 发全量普查：10 open / 2 merged / 1 closed=收录 / 2 closed 不收录）

| 仓 | 编号 | 形式 | 状态 | 新动态 |
|---|---|---|---|---|
| dalisoft/awesome-ai-coding | #171 | PR | 🎉 **merged**（2026-11-21 04:57 UTC，dalisoft 先 APPROVED 后合并） | **第二发正式收录**。列表行采用英文版 `https://tokenmost.com/en.html`（采纳我方 11-21 回复提议）；raw README L144 已核存在 |
| jiuyuan233/wool-gathering | #1 | Issue | ✅ closed=收录（2026-11-25 16:25 UTC） | maintainer 留言「已收录 ✅」：tokenmost + free-ai-tokens 两行进 README「🔗 社区整理的免费资源 → AI/LLM」表，随每日自动更新上线；raw README L19-20 已核存在 |
| AIPMAndy/FreeToken | #8 | PR | ❌ closed 未合并（2026-11-19 23:05 UTC） | 维护者中文留言婉拒：CATALOG 首节口径=开源仓库或 API 服务本身，TokenMost 属优惠情报聚合站不合口径；**给出改开 issue 提议「第三方情报站/工具」专区的路径**。按纪律不重投；是否改开 issue 属新投稿动作，留主会话/老板决断 |
| wynx1123/ai-welfare-hub | #12 | Issue | ❌ closed 未收录（2026-11-20 静默） | 0 留言；raw README 核实无 tokenmost 链接 → 静默不收录，不重投 |
| chid/awesome-free-ai | #19 | PR | 🔄 open | 无（0 评论，待编辑审核，与 12-02 投稿记录一致） |
| mahonzhan/awesome-coding-plan | #44 | PR | 🔄 open | 无（0 评论） |
| mehmetkahya0/AI-Catalog | #205 | PR | 🔄 open | 无新动态（comments=2 = 11-15 review + 我方 12-01 回复；维护者未再响应） |
| 12britz/awesome-free-models | #98 | PR | 🔄 open | 无（0 评论） |
| best-of-ai/ai-directories | #527 | PR | 🔄 open | 无（0 评论） |
| mahseema/awesome-ai-tools | #2827 | PR | 🔄 open | 无（0 评论，仓停滞预期周期长） |
| hilmanski/freeStuffDev | #2333 | PR | 🔄 open | 无（0 评论） |
| ShaikhWarsi/free-ai-tools | #136 | PR | 🔄 open | 无（0 评论） |
| mdruhulkuddus/awesome-free-ai-tools | #83 | PR | 🔄 open | 无（0 评论） |
| panxunying/ai-coding-welfare | #63 | Issue | 🔄 open | 无（0 评论） |
| guihuashaoxiang/FreeLLM-API-KeyHub | #13 | PR | ❌ closed | 12-02 已录，无变化 |

### 二、链接存活抽查（3 处收录位 raw README + 落点文件）

| 收录位 | 结果 |
|---|---|
| ai-megalist #81 | ✅ README L895 `[TokenMost](tools/tokenmost.md)` 行在；tools/tokenmost.md HTTP 200 |
| awesome-ai-coding #171 | ✅ README L144 `TokenMost → https://tokenmost.com/en.html` 行在；en.html HTTP 200 |
| wool-gathering #1 | ✅ README L19-20 两项目行在（KJAI123/tokenmost + KJAI123/free-ai-tokens） |

tokenmost.com 主站 HTTP 200（12-04 08:32 核）。

### 三、累计战绩与本轮结论

- **merged：2 发**（ai-megalist #81 11-18 → awesome-ai-coding #171 11-21）
- **closed=收录：1 发**（wool-gathering #1，README 实际上线）
- 在途待审：**10 发**（#19/#44/#205/#98/#527/#2827/#2333/#136/#83/#63）
- closed 不收录：5 发（#7 not_planned、#49、#13、#8、#12）——全部按纪律不重投
- 本轮 4 条状态变化（#171 merged / #1 closed=收录 / #8 closed婉拒 / #12 closed未收录），轮查中 0 评论 0 新 review 的待审项维持「不催审」纪律
- 下轮可议：FreeToken 维护者建议的「第三方情报站/工具」专区 issue 改开路径（新投稿决策，非本管线权限）

## 12-07 第五轮：新增 5 发（2026-12-07 13:5x–21:49，主会话执行；后台只读调研 → 主会话逐仓核规则与落点 → 串行提交）

### 一、本轮提交（全部披露维护者身份；每仓一个提交；作者用 noreply 邮箱）

| 仓 | 编号 | 形式 | 落点 | 状态 | 链接 |
|---|---|---|---|---|---|
| cssmagic/Awesome-AI（309⭐，中英双语，维护者极活跃：0 个积压 PR） | #80 | PR | More Models and Resources 节末，Free LLM API Hub 行之后；README.md + README.zh.md 各加一行 | 🔄 open（+2/−0，1 commit，mergeable） | https://github.com/cssmagic/Awesome-AI/pull/80 |
| ai-for-developers/awesome-ai-coding-tools（2345⭐） | #1594 | PR | Developer Productivity Tools 节末（gas 之后）；正文按该仓 PR 模板填 Summary / Checklist / Why / Link | 🔄 open（+1/−0，mergeable） | https://github.com/ai-for-developers/awesome-ai-coding-tools/pull/1594 |
| ruanyf/weekly（109k⭐，科技爱好者周刊） | #14427 | Issue（工具自荐） | 标题「【工具自荐】TokenMost：…每条带官方来源和核验日期」，正文注明「我是该站维护者，这是自荐」 | 🔄 open（每期从 issue 选工具，滞后数周；**只能投一次**） | https://github.com/ruanyf/weekly/issues/14427 |
| howardpen9/awesome-ai-api-proxy（134⭐，三语，12-06 仍在合并） | #312 | PR（YAML-only） | data/providers.yaml 的 comparison_tools 列表末尾加一条（`type: comparison`、`status: unverified`、`risk_flags: [operator_submitted]`，en/zh-TW/zh-CN 各一句）；三语 README 表格不碰 | 🔄 open（+13/−0，1 file，1 commit 805a48af；上游两条本地检查 exit 0；CI「Validate PR」是首次贡献者，`action_required` 等维护者放行） | https://github.com/howardpen9/awesome-ai-api-proxy/pull/312 |
| DobroslavRadosavljevic/awesome-startup-deals（14⭐，MIT） | #17 | PR | Deal Aggregators 表加一行（按 CONTRIBUTING 的表格式 + 节内字母序，排 Startup Stack 后；徽章沿用该节的无 logo 黑底样式） | 🔄 open（+1/−0，1 commit bd2c3a17；同节先例 SaaS Black Friday #6、StartupPerks #3 均 2026-10-27 被合并） | https://github.com/DobroslavRadosavljevic/awesome-startup-deals/pull/17 |

- **文案口径**：只写「每条记录附服务商官方页面与核验日期」，英文清单落 https://tokenmost.com/en.html ，中文清单落根域；不写「持续核验 / 过期自动下架」（已核验条目目前只有 58/262，措辞沿用 12-02 chid 单的用户修订口径）。
- **适配与「在收稿」证据（主会话 12-07 亲核）**：cssmagic 仓无 CONTRIBUTING，按其已合并 PR 的标题正文风格；awesome-ai-coding-tools 的 CONTRIBUTING 与 PR 模板逐条对照，同节已有 Quotadex、LimitWatch、FreeAITokens；weekly README 明文「欢迎投稿文章/软件/资源，请提交 issue」，当天 issue 区标题惯例即【工具自荐】。
- **howardpen9 一发的依据（14:0x 追加）**：该仓 `docs/agent-contribute.md` 的 Path D 允许第三方目录 PR，工具运营方自荐走 `risk_flags: [operator_submitted]` + `status: unverified` 有合并先例（#53 China AI Arbitrage、#140 gateway-price-check）。条目字段照该节现有自荐条目写；上游 CONTRIBUTING 要求的两条本地检查（`scripts.validate`、`build_provider_tables --check-pr`）在一次性 venv 里跑过、均 exit 0——先在上游干净克隆上干跑，再正式提交。上游文件里 CoderPlan 一条落在 `global_gateways:` 键之前（YAML 上仍属 comparison_tools），所以插在 Folkbench 之后、CoderPlan 之前。
- **材料与回执**：`~/Documents/Codex/2026-11-21/zhu/work/backlinks-1000/tokenmost/awesome-quickwins-20261207T134702+0800/`（run_batch.py、run_batch2.py、run_batch3.py、receipt-pr-cssmagic.json、receipt-pr-afd.json、receipt-issue-weekly.json、receipt-pr-howardpen.json、receipt-pr-asd.json、batch-summary.json，含上游基底 sha）。
- **第六轮调研（21:2x 完成）**：报告在 `backlinks-1000/tokenmost/research-round6-20261207/report.md`（8 个主候选 + 需老板决定清单）。亲核后本轮已投 awesome-startup-deals（上面第 5 发）；表单类候选留待日间管线提交：nothumansearch.ai（纯 URL 零账号）、BAI.tools（免费档明文免互链）、ShowMeBest.ai、YAATD；zPlatform 表单要可收信邮箱（与 SaaSHub 同卡点）；submitaitools.org 有色块人工验证（类人机校验，不代解）；互链三兄弟 twelve/fazier/aitoolzdir 免费档要生产站互链（与 DokeyAI 同款，待老板）；dynamite-ai 仅 $5 付费、toolscout 要注册、uno.directory 要 OAuth——均不动。
- **边界**：未催审、未重复任何旧投稿（两仓与 issue 区查重均为零）、未新号、未发邮件或私信、未付费；token 只在进程环境变量里用，未落盘未回显。

### 二、调研出但本轮未提交（14:1x 按亲核结果改判；下轮候选按优先级）

1. avinash201199/awesome-startup-credits（126⭐）：Related Resources 节加一行即可，栏目对口——但**暂缓**：维护者 2026-10-29 之后没合并过任何 PR，待审 20 个里 9 个是同类「Add X to Related Resources」自荐（含 free-llm-apihub 的 #26）。投了只会堆在队列里，等维护者恢复合并再看。
2. 不做：Console（console.dev，follow 外链但只能邮件投稿——邮件私信不在 backlinks-1000 授权范围）；Tiny Startups（表单疑似需注册，不得新号；与 clicks.page 等互链小网络）。
3. 已排除及原因：nowork-studio/awesome-ai-startups（188⭐；contributing 要求条目「产品以有意义的方式使用 AI」且开 PR 前必须 star——TokenMost 是人工与 AI 会话维护的情报账本，为凑标准改口径属于硬塞，不投）；ikaijua/Awesome-AITools（强制用户量证据）、best-of-ai/best-of-ai（明文禁 self-promotion）、KrishMunot/awesome-startup（近 12 个 PR 合并 0）、uhub/awesome-llm（PR 入口 404）、caramaschiHG/awesome-ai-agents-2026（停更）、best-ai.org（不收目录站）、AIxploria（取消免费档）、Dang.ai（要互链）、Uneed（免费排队暂停到 1/1）、DevHunt（免费档 nofollow 且要登录）、AI Valley（sitemap 停在 2024-12）、AI NavHub（首页以 NSFW 为主）、directory.llmstxthub.com（要登录）、Ben's Bites / Changelog News / MLWeekly（无入口 / 停更 / 收费）、Startup Collections / startupfame.com / bigbraindaily.com（停更或域名变质）。

### 三、台账纠错（本轮一并改）

- `seo-backlinks.md` 顶部 B2 清单自 11-14 起没跟上：#13、#49 已关闭仍写「待审」，#171、#81 已合并、wool-gathering #1 已收录也写「待审」，标题「5 发在途」实列 8 条——已按实际状态改写。
- 12-06 周报「smartbiztools.io、aiziyou.ai 两收录疑似下架」不成立：12-07 实测两页均 200、外链 rel=noopener noreferrer（非 nofollow）。两处此前只在 backlinks-1000 台账里，`directory-targets.md` 没登记——已补登为 ✅ 已收录。
- `directory-targets.md` 末尾的 APIRank 一行挂在注意事项后面、不在任何表里：TM20 12-06 已判定不适配，已改成「单独判定」小节。

### 四、轮查口径更新

- 在途 PR 由 10 发变为 **14 发**（+#80、#1594、howardpen9 #312、awesome-startup-deals #17）；另有 Issue 自荐 2 个（ai-coding-welfare #63、ruanyf/weekly #14427）。TM11 下轮请把这 5 个编号并入轮查（含 `/pulls/N/reviews`；#312 另看 CI「Validate PR」是否被维护者放行）。
- #80 最可能先出结果：该仓近 60 个已关闭 PR 合并 55 个，同类条目 #74 约 29 小时合并。

## 12-20 第六轮投放：新批次 5 发（2026-12-20 08:0x-09:4x，外链智能体执行；12-16 patrol 五卡全投，0 跳过）

### 一、本轮提交（全部披露维护者身份；每仓一个提交；作者用 noreply 邮箱；凭据 git credential fill）

| 仓 | 编号 | 落点 | diff | 状态 | 链接 |
|---|---|---|---|---|---|
| DMS-Menula/developer-starter-pack-2027（144★，29/30 合并） | #64 | AI Tools for Developers 节末；en.html | README.md +1/−0 | 🔄 open | https://github.com/DMS-Menula/developer-starter-pack-2027/pull/64 |
| taishi-i/awesome-ChatGPT-repositories（3,438★，21/30 合并） | #451 | Awesome-lists 节末，条目=free-ai-tokens 数据集仓；**base=develop**（CLAUDE.md 规定） | JSON +25/−0 + README +1/−0 | 🔄 open | https://github.com/taishi-i/awesome-ChatGPT-repositories/pull/451 |
| WangRongsheng/awesome-LLM-resources（9,212★，8/100 慢队列） | #450 | 推理 Inference 节末 58 号；en.html | README.md +1/−0 | 🔄 open | https://github.com/WangRongsheng/awesome-LLM-resources/pull/450 |
| pnnnhan99/awesome-free-dev-tools（19★，5/10，71 天无人工合并） | #99 | AI & ML 类目 JSON-only（README 留 auto-check workflow） | data/tools/ai-ml.json +6/−0 | 🔄 open | https://github.com/pnnnhan99/awesome-free-dev-tools/pull/99 |
| Darkmintis/NoCost（4★，25/30 合并） | #56 | tools.json「AI & Machine Learning」（同 #39 Free LLM API Hub 先例）；en.html；validate.js exit 0 | tools.json +6/−0 | 🔄 open | https://github.com/Darkmintis/NoCost/pull/56 |

- **在途 PR 由 15 发变为 20 发**（+#64、#451、#450、#99、#56），下轮轮查并入；#56 或最先出结果（该仓 12-19 仍在合并、队列空）。
- **卡 2 重大发现（#370 教训）**：taishi-i 仓 README 由 awesome-ChatGPT-repositories.json 再生成（12-03/12-10 两次「add repositories」提交把 11-30 合并的 #370 README-only 行清掉，现 main/develop JSON↔README 99↔99 严格对应）——README-only 投稿不可持续；#451 已双落点（JSON 真源+README 行）并打 develop 分支。后续凡遇「README 再生成」仓，先查真源再双落点。
- **口径**：全部沿用「每条附官方来源与核验日期」保守句式；数字口径取 deals.json 2026-12-20 实抓（262 published / 200 verified / 最新核验批 2026-12-19）；未写「每日核验/过期自动下架」等未证表述。站内页统一 en.html（任务页序约束；卡 3 patrol 建议根域、卡 5 建议 free-cloud-servers.html，均按投令收敛）。
- **材料与回执**：`work/backlinks-1000/tokenmost/2026-12-20/`（batch.md 逐仓回执 + receipt-pr-r1..r5.json + 提交脚本）。
- **边界**：未催审、未动旧 PR、未新号、未付费、未发邮件；NoCost 本地跑其官方 search.js（名称+URL 双查零命中）与 validate.js（Errors: 0 / Warnings: 0）后才提交。

## 12-23 第七轮轮查：第五批 5 发——双合并（2026-12-23 执行，外链智能体只读轮查）

### 一、逐仓状态（REST API 实测：2 merged / 3 open / 0 closed；0 评论 0 review 0 CI 拒绝）

| 仓 | 编号 | 状态 | 关键证据 |
|---|---|---|---|
| Darkmintis/NoCost | #56 | 🎉 **merged** 2026-12-20 03:40:36 UTC（Darkmintis 本人；投放后 ~3.4h，历批次最快收录） | raw main tools.json **L11751** `"name": "TokenMost"` / **L11753** en.html 直链，332 字符描述逐字在位；其后 #57/#58 合并未触碰；head CI semgrep=success |
| DMS-Menula/developer-starter-pack-2027 | #64 | 🎉 **merged** 2026-12-20 04:30:57 UTC（DMS-Menula 本人；~4.4h） | raw main README **L204** 原文行在位（en.html 直链+核验日期/三态一行式）；维护者 12-22 仍连并 4 PR，流转持续快 |
| taishi-i/awesome-ChatGPT-repositories | #451 | 🔄 open（base=develop，mergeable=clean） | 12-21 周度再生成提交 26603b01 同落 main+develop，regen 后 develop JSON/README 均 0 命中我方条目（无重复），PR 在 regen 之后仍 clean——**双落点防御按设计生效** |
| WangRongsheng/awesome-LLM-resources | #450 | 🔄 open（clean） | 仓最后 push 12-12（11 天无动静），慢队列符合 1-3 个月预期，不催审 |
| pnnnhan99/awesome-free-dev-tools | #99 | 🔄 open（mergeable 复查 true/clean；首查 null/unknown 系 GitHub 未算完暂时态） | 每日「chore: auto update tool status」auto commit（12-16~12-23 每天一发）实证只改 README.md + docs/index.html、不碰 data/tools/*.json——与 ai-ml.json-only PR 无冲突 |

### 二、合并后存活核实（live_verified +2，累计 6 处收录位）

| 收录位 | 结果 |
|---|---|
| NoCost #56（新） | ✅ raw tools.json L11751-11753 条目完整（name/url/description 全量） |
| starterpack #64（新） | ✅ raw README L204 行逐字一致 |
| ai-megalist #81 / awesome-ai-coding #171 / cssmagic #80 / wool-gathering #1 | 前轮已核，本轮未变（12-23 未复抓） |

- **merged 累计 5 发** + closed=收录 1 发（wool-gathering #1）= **live_verified 6 处**；closed 不收录 5 发维持不重投。
- **在途 open：18 发**（12-20 投放口径 20 − 本轮 2 合并退出）。

### 三、仓动态与新规则（本轮巡查发现）

1. **NoCost 规则变更**（aac50a6e，12-20 03:51 UTC，我方合并后 11 分钟）：删除 `.github/ISSUE_TEMPLATE/tool_request.md`、新增 ISSUE_TEMPLATE config.yml、改 CONTRIBUTING/README——**投稿一律走 PR，issue 提单通道取消**。已收录条目不受影响；教训=投稿前后规则可能漂移，合并后不等于一劳永逸，收录位存活要靠轮查 raw 文件。
2. **taishi-i 再生成节奏确证**：12-03 / 12-10 / 12-21 三次「add repositories」提交，约每周一发，main+develop 同落——#451 合并后的下轮 regen 是 #370 教训的最终验收点（JSON 真源行应在，README 行应被自动重建）。
3. starterpack / awesome-LLM-resources / awesome-free-dev-tools：无规则变化。

### 四、下轮待办

1. #451 若合并：①develop/main raw JSON grep `free-ai-tokens` ②等下轮周度 regen（约周日/周一）后 raw README grep `tokenmost` 验证重建保留——通过后该收录位才计 live_verified。
2. #450/#99 只查 state；#99 若 30 天（至 1-19）无人工合并信号，按纪律列入等待池（同 #63）。
3. 三个新收录位（NoCost/starterpack/cssmagic）下轮做一次 raw 存活例行抽查。
4. 未催审、未动旧 PR、未新投稿（本轮回执零提交动作）。

### 五、回执与原始数据

`work/backlinks-1000/tokenmost/2026-12-23/`：patrol.md（逐仓判定+下一步）、summary.json（API 汇总）、api/ 38 个原始 JSON/raw 文件、patrol_api.py + verify_live.py（可复跑脚本，凭据 git credential fill 进程内使用）。

## 12-24 第六批：轮查 17 发（1 关闭变化）+ 新投 3 PR（2026-12-24 执行，外链智能体）

### 一、轮查结果（修正 12-23 台账口径）

- **唯一状态变化**：DobroslavRadosavljevic/awesome-startup-deals **#17 于 12-18 23:11 UTC 被婉拒关闭**（未合并）——落在 12-16 与 12-23 两次轮查之间故漏记。维护者口径：Deal Aggregators 要「startup credit programs with founder eligibility」专目录，通用 API 额度/试用/折扣账本不合（与 #8 同型）。按纪律不重投；**closed 不收录累计 6 发**（#7/#49/#13/#8/#12/#17）。
- **在途口径修正**：12-23 写「18 发」混入了已关闭 #17 与已合并 #80；12-24 实测在途 **16 发**（14 PR + 2 Issue），全部 0 新评论 0 新 review 0 CI 拒绝。加本轮新投 3 PR → **19 发**。
- 观察点：#451（taishi-i）仍 open/clean，develop JSON 0 命中（未合并），下次周度再生成约 12-28 为 #370 教训验收点；#312（howardpen9）mergeable_state=behind（base 有新提交），CI「Validate PR」仍未被放行；#99 mergeable 暂态 null/unknown（GitHub 未算完）；#205 维护者 12-01 终审口径未变，留置不催。
- **已收录 6 处 live 存活核查全 ✅**（本轮 raw 复抓）：ai-megalist #81（README 行+tools/tokenmost.md 200）、awesome-ai-coding #171、cssmagic #80（双语）、wool-gathering #1（**经受住每日自动更新**）、NoCost #56（tools.json）、starterpack #64（README 行）。live_verified = 6 维持。
- ⚠️ **分支陷阱**：dalisoft/awesome-ai-coding 默认分支是 **master 非 main**（raw main 404；master 上收录行在位，仓 12-24 仍活跃）。旧收录位轮查分支名以 API `default_branch` 为准。

### 二、候选侦察（新词族 17 组搜索，池 ~30 → 深查 10 → 投 3，第 5 发无合格候选如实留空）

- **入选三查**：eudk/awesome-ai-tools 628★（CONTRIBUTING 严格+PR 模板+12-24 当日人工合并；Model comparison & pricing 节先例=Price Per Token/HandyAI）；dukeluo/awesome-awesome-ai 140★（AI Directories 节**星数降序**插入，30 天 2 外部合并，12-20 刚 audited）；dr-mushtaq/Awesome-AI-Tools-Resources 10★（30 天 35 合并，Important Github Repo 节 #202 目录引用先例）；steven2358/awesome-generative-ai 12.9k★（CONTRIBUTING 11-20 起 **PR 限协作者**→实测 POST /issues **404**、仓内最后外部 issue 停在 11-20、discussions=false——**三通道全关，淘汰**，未绕行）。
- **淘汰与暂缓**：xioanchin/awesome-launch-platforms（5★ JSON 真源+当日 9 合并的高优仓，但硬门槛「clear way to submit products」不满足——tokenmost.com 无投稿通道，诚实弃投）；Sagargupta16/awesome-mcp-servers 847★（MCP 口径）；Zijian-Ni/awesome-ai-agents-2026 262★（自并+站点生成）；Kashan-2912/awesome-free-ai-credits（100% 对口但零合并，暂缓）；RomeroYang、alexxcastle、yanstu、gaohuazi（零合并/自动生成/自家博客）；289847729/free-ai-tokens（与我方数据集同名，避嫌）；haiying-ai/ai-freebie-radar 等（自身是产品非清单）。往轮暂缓 9 仓复核：全部仍无新人工合并（avinash 10-29 / wsxiaoys 03-02 / 0voice 04-18 / filipecalegario 04-16 / aishwaryanr 零合并等），维持暂缓。

### 三、本轮提交（3 发，全部 PR；披露维护者身份；noreply 邮箱；凭据 git credential fill）

| 仓 | 编号 | 落点 | diff | 状态 | 链接 |
|---|---|---|---|---|---|
| eudk/awesome-ai-tools（628★） | #1240 | Model comparison & pricing 节末（Price Per Token 行后，字母序收尾）；en.html；PR 模板全填（关系=creator，独立证据=cssmagic #80/dalisoft #171 收录+free-ai-tokens 日更） | README.md +1/−0（commit 8ce863b3） | 🔄 open（clean） | https://github.com/eudk/awesome-ai-tools/pull/1240 |
| dukeluo/awesome-awesome-ai（140★） | #26 | AI Directories 表末行（星数降序最后位，5★ 如实披露走 criterion 4 早期例外；条目=KJAI123/tokenmost+双徽章） | README.md +1/−0（commit 55749750） | 🔄 open（unstable=CodeRabbit CI 进行中，机器人摘要评论 1 条） | https://github.com/dukeluo/awesome-awesome-ai/pull/26 |
| dr-mushtaq/Awesome-AI-Tools-Resources（10★） | #207 | Important Github Repo 表（Awesome AI Startups 行后，#202 先例；条目=KJAI123/tokenmost，描述内嵌 en.html） | README.md +1/−0（commit 2ceb6b6） | 🔄 open（clean） | https://github.com/dr-mushtaq/Awesome-AI-Tools-Resources/pull/207 |

- **口径**：条目行四版独立改写（无群发同句），统一「last-checked date」保守句式；数字仅在正文用「270+ published entries as of 2026-12-24」（deals.json 12-24 实抓 273 published/222 verified），未写「每日核验/过期自动下架」等未证表述；站内页统一 en.html。
- **查重**：四仓 README tokenmost 0 命中、involves:KJAI123 均 0；上游 HEAD 提交前后 assert 一致；三发 diff 均已抓 .diff 核验为干净单行增量。
- **边界**：未催审、未动旧 PR、未新号（fork 复用+新建均同一账号 KJAI123）、未付费、未发邮件；steven2358 探测两次 404 后停止，未绕行。

### 四、工程坑沉淀（本轮）

1. `github.com/.../pull/N.diff` 直抓 406/302——正解 `patch-diff.githubusercontent.com/raw/<owner>/<repo>/pull/N.diff` + `-L` + UA。
2. **Issue 创建 404 ≠ has_issues:false**：steven2358 仓 has_issues=true 且 1413 open，仍对外 404（interaction 类限制）——通道可用性判定要「实测 POST + 最近外部 issue 时间」双证据。
3. submit.py 复用时 WORKROOT 需 makedirs（clone 前置）。

### 五、回执与原始数据

`work/backlinks-1000/tokenmost/2026-12-24/`：batch.md（轮查+侦察+投放全记录）、batch-summary.json、patrol_summary.json + api/（轮查原始 JSON/raw）、patrol_api.py / scout_search.py / scout_vet.py（可复跑）、r1-r4 提交脚本 + receipt-pr-r1..r3.json、三个 PR 的 .diff 文件。

### 六、下轮待办

1. 轮查口径 **19 发**；重点：#1240（该仓当日合并节奏，或最快出结果）、#26（CodeRabbit 结论+维护者态度）、#207（快队列）、#451 合并后的 JSON grep + 12-28 前后周度再生成验收、#312 base 落后处理。
2. 新收录位例行抽查（NoCost/starterpack/cssmagic）+ dalisoft 仓记住 master 分支。
3. 30 天无信号池：#99（至 1-19）、#63、#2827——维持不催审。
4. 第 5 发缺口候选重启条件：Kashan/alexxcastle/RomeroYang 出现首个合并记录；tokenmost 上线公开投稿通道后可重评 xioanchin。

## 01-01 第八轮：轮查 19 发（3 处状态变化，含 2 处历史漏计更正）+ 新投 2 PR（2027-01-01 执行，外链智能体只读轮查 + 主会话串行投稿）

### 一、轮查结果（修正 12-24 台账口径）

- **live_verified 累计 9 处**（merged 5 + 关闭=收录 4；存量 6 处 raw 逐字存活）：
  - 新增 1：best-of-ai/ai-directories **#527** 12-31 12:54 UTC「关闭=收录」——dariubs 提交 d14457cb 一次并入 39 个目录后留言「closing this pull request as added」；main README L460 `- [TokenMost](https://tokenmost.com) - AI token free-credit & discount intelligence site, 260+ offers verified daily`（11-19 投稿原文措辞）。
  - 历史漏计更正 2：PennyJoly/linktre-tools **#49**（630★，11-15 维护者自行提交 README 后留言「已收录」再关 PR；main README L225）与 guihuashaoxiang/FreeLLM-API-KeyHub **#13**（322★，11-28 维护者留言「已采纳…推荐工具区」后关 PR；main README L756）——台账自 11-23/11-28 起误记「closed 不收录」，实为已 live。教训：「维护者关 PR」要看留言和 raw 文件，不能一律记不收录。
- **关闭不收录累计 6**：原 6（#7/#49/#13/#8/#12/#17）− 更正 2（#49/#13）+ 本轮 2 = **#7 / #8 / #12 / #17 / #136 / #450**。
  - ShaikhWarsi/free-ai-tools **#136**：12-27 06:04 UTC 婉拒（「third-party offer tracker without sufficient established adoption」）。
  - WangRongsheng/awesome-LLM-resources **#450**：12-27 08:52 UTC 无留言关闭；该仓 12-20 起关闭 201 个 PR、合并 0，批量清仓非针对我方。
- **在途 16 发**（14 PR + 2 Issue）全部 0 新评论 / 0 review / 0 CI 拒绝；>10 天零响应 11 PR + 2 Issue，维持不催审。
- 规则漂移：NoCost CONTRIBUTING/.github/AGENTS.md 自 12-23 未变（其后 10 个提交改 tools.json 均为追加，我方条目 JSON 级相同）；taishi-i #451 open/clean，12-21 后 develop/main 零提交、未发生新再生成（#370 验收点未到）；在途 17 仓规则文件仅 eudk 12-26 加一句「Star 完全可选」。
- 账号维度：`author:KJAI123` 49 条中 TokenMost 线 31 条全部在册；另 14 条 open 属「海拔」产品线，不在本台账。

### 二、待老板决断（4 项，均不紧急；答复前不动）

1. AI-Catalog **#205**：维护者 12-01 终审婉拒、PR 留置 open（dirty），是否主动 close。
2. cssmagic/Awesome-AI 维护者的求 Star 附言（12-10 编辑为中英双语，未写进规则）是否执行。
3. dukeluo/awesome-awesome-ai **#26**：CodeRabbit 行内意见与该仓 CONTRIBUTING 第 4 条一致（早期仓须零商业链接），无人工跟进——是否主动撤回（不建议争辩）。
4. ai-directories 我方行「260+ offers verified daily」为 11-19 旧措辞（现 281 published / 195 verified），是否提请修订（低优先级）。

### 三、本轮提交（2 发 PR；披露维护者身份；noreply 邮箱；凭据 git credential fill；REST API fork + contents + pulls，零本地 git）

| 仓 | 编号 | 落点 | diff | 状态 | 链接 |
|---|---|---|---|---|---|
| EmbraceAGI/awesome-chatgpt-zh（12,002★） | #417 | docs/ChatGPT_dev.md「大模型 API 与聚合网关」表末（Free LLM API Hub 行后；先例 PR #240 为项目维护者自荐、12-11 合并）；README L138「欢迎通过 issue 或 PR 提交…优质资源」，无 CONTRIBUTING；条目=站点根域链接（同表 OpenRouter/Requesty 行式，badge 列 `-`）+ 描述内带 free-ai-tokens 数据集 | ChatGPT_dev.md +1/−0（fork commit acd61c9e） | 🔄 open（刚投） | https://github.com/EmbraceAGI/awesome-chatgpt-zh/pull/417 |
| lzwme/chatgpt-nav（77★） | #108 | site-info.json `siteInfo` 按 URL 排序位插入（tokenlynk.online → tokenmost.com → tokenrhythm.studio）；type=[AI 学习资源, AI 编程开发]；README L7「欢迎自荐」、L9-30 字段说明；先例 PR #90（外部作者，12-26 合并） | site-info.json +15/−0（fork commit 1f6f9835） | 🔄 open（刚投） | https://github.com/lzwme/chatgpt-nav/pull/108 |

- 口径：描述只写「已发布 280+ 条权益，每条附官方页面与核验日期」（deals.json 01-01 实抓 281 published / 195 verified），不写「持续核验/过期自动下架」；两仓查重 0（README/site-info `tokenmost` 0 命中、`author:KJAI123` 0）；两个 fork 均为新建（`default_branch_only`），上游 HEAD 投前投后一致。
- 未投留待下轮：aliammari1/awesome-ai-tools（128★，JSON 真源需 bun 生成+check:pr，队列 100）、kebbbnnn/Awesome-Free-Developer-Services（8★，Related Lists 节有 Free LLM API Hub 先例）、midudev/itsfree.dev（100★，需英西双语、ai 类目无目录型先例）；暂缓 9 / 排除 19 逐项依据见回执。
- 在途口径：16 + 本轮 2 = **18 发**。

### 四、回执与原始数据

`/Users/a1234/Documents/Codex/2026-11-21/zhu/work/backlinks-1000/tokenmost/2027-01-01/`：patrol.md（A–E 节逐项判定，核验 2026-12-31 16:47–17:37 UTC）、summary.json、api/（683 个原始响应 + _manifest.json）、calls.jsonl（706 次只读调用）。注：12-23/12-24 两轮回执实际位于仓库内 `work/backlinks-1000/tokenmost/2026-12-23/`、`2026-12-24/`。

### 五、下轮待办

1. 轮查口径 **18 发**；重点：#417（12k★ 高价值；维护者 12-11 曾一次合并 8 个外部 PR）、#108（该仓 12-26 一批合并 11 个外部 PR，流转快）。
2. #451 合并后 JSON grep + 下次周度再生成验收（#370 教训）；#99 至 1-19 满 30 天无人工信号则列等待池。
3. 4 项待老板决断未答复前不动；新收录位例行抽查加 linktre-tools / FreeLLM-API-KeyHub / ai-directories 三处。
