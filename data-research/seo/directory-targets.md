# 目录站提交清单（Wave 4 适配版：AI 工具目录 + 中文 AI 导航站）

> 方法论来源：Illyism/seo-skills directory-submissions 技能（5 波次 50+ 站）。
> tokenmost 是内容情报站（非 MCP/软件），适配规则：Wave 1 软件评测站部分适用、Wave 2 MCP 注册表不适用、**Wave 4 AI 工具目录为主战场**、Wave 3 发布平台酌情。
> 提交状态：⬜待提交 / 🔄已提交待审 / ✅已收录 / ❌被拒（附原因）
> 幂等规则：提交前先查本表避免重复；每次提交后记录日期与状态。

## Wave 4-A：国际 AI 工具目录（英文文案用 submission-manifest.json 的 en 字段）

| 目录站 | 提交入口 | DR | 状态 | 提交日期 | 备注 |
|---|---|---|---|---|---|
| SmartBizTools（已收录，12-07 补登） | smartbiztools.io/ai-tools/tokenmost/ | — | ✅ 已收录 | 11-22 | 收录页 12-07 实测 200、外链 rel=noopener noreferrer（非 nofollow）；由 controller 线落地（TM-NEXT-SMARTBIZ，回执在 backlinks-1000/outputs/smartbiztools-controller-readback）。12-06 周报写「疑似下架」不成立：引荐为 0 是流量问题，不是下架 |
| 爱自由 aiziyou.ai（已收录，12-07 补登） | aiziyou.ai/tool/tokenmost/ | — | ✅ 已收录 | 11-25 | 收录页 12-07 实测 200、外链 rel=noopener noreferrer；由 controller 线落地（TM-NL-07，回执在 backlinks-1000/outputs/aiziyou-20261125-readback）。同上，未下架 |
| AI Agents Directory | aiagentsdirectory.com/submit-agent | 75 | ⬜ | | 邮箱登录制（Sign in to submit，邮箱 magic-link 流程）→ 不开账号绕过 2026-12-05；免费位存在但需注册后提交 |
| Supertools | 邮件 support@therundown.ai subject「Tool Submission」（supertools.therundown.ai/submit 重定向 www.therundown.ai/submit，官方规则=name/URL/category/一句话描述 邮件投稿） | 72 | ⬜ | | 材料就绪 2026-12-04：submission-queue/supertools-therundown-2026-12-04/（email-draft 可直发；Newsletter Feature=付费推广不投） |
| Insidr.ai | insidr.ai/submit-tools（免费表单） | 71 | 🔄 | 2026-12-04 | 已提交待编辑审核（回执 RECEIVED·SUBMITTED，utm_source=insidr，邮箱 hello@tokenmost.com）；本轮排查：toolify 已全付费 $99、easywithai $125、dokeyai 免费档需页脚加合作方互链（涉及生产站改动需老板定夺）、ai-bot.cn 仅微信/付费/邮箱、aidirectori.es 登录制 |
| aidirectori.es | 待查提交页 | 71 | ⬜ | | |
| AItrendytools | aitrendytools.com/submit-a-tool（免费审 2-3 天） | 69 | ⬜ | | 需 Google 登录后才出提交表单 → 不开账号绕过 2026-12-05 | |
| DokeyAI | 待查提交页 | 62 | ⬜ | | |
| Easy With AI | 待查提交页 | 60 | ⬜ | | |

## Wave 4-B：中文 AI 导航站（主战场，中文文案）

| 导航站 | 提交入口 | 状态 | 提交日期 | 备注 |
|---|---|---|---|---|
| AI工具集 ai-bot.cn | ai-bot.cn 提交入口（底部「提交收录」） | ⬜ | | 国内最大 AI 导航之一 |
| AI导航集 | 待查 | ⬜ | | |
| toolify.ai | toolify.ai/submit | ⬜ | | 中英双语流量 |
| AINN | 待查 | ⬜ | | |
| 爱Navigation | 待查 | ⬜ | | |
| AI 工具箱 nav | 待查 | ⬜ | | |
| 未来智库/AIhub 等长尾 | 逐个搜「AI导航站 提交收录」 | ⬜ | | 批量处理 |

## Wave 1 适配（少量适用）

| 目录站 | 适用性 | 状态 | 备注 |
|---|---|---|---|
| AlternativeTo | ⬜ | 免费收录但需注册账号 | 2026-12-05 路径调研（TM16-c）：浏览器直核 alternativeto.net/about/submit/ 撞 Cloudflare 安全验证按协议停手；公开检索口径=登录后用户菜单「Suggest new application」或 alternativeto.net/manage-item 表单，邮箱验证必做、表单六卡七星标必填+tags（submitator.com 口径）；⚠️ 二手口径（noonlaunch 2026-10）称新账号需满 7 天才能提交——未直核（站点墙后），若启用需提前注册等 7 天（涉新账号须老板批准）；定位=TokenMost 作为手动查价/Newsletter 的替代条目 |
| SaaSHub / LibHunt | saashub.com/services/submit（无需登录） | ⬜ | | 提交入口页脚；2026-12-05 表单直达：URL 步骤通过、name/tagline/contact_email 已填，卡在 Categories/Competitors 的 react-select 异步下拉永挂 Loading（类目必填 3+）→ 提交未完成留待重试；注意其规则禁 UTM（Tracking parameters reserved for premium listings），须用裸 URL；**12-06 复核：下拉不是故障——新开标签页里类目接口 1.4 秒返回、选项正常，此前失败是因为复用了被 Chrome 冻结的久置后台标签页（页内请求挂起）；真正阻塞=tokenmost.com 无 MX 记录，hello@tokenmost.com 收不到信，而 SaaSHub 把「审核通知 + 条目管理权限」都发到联系邮箱，竞品推荐也要邮箱验证后才生效 → 等老板定可收信邮箱后再提交，勿用收不到信的地址占免费队列** |
| Product Hunt | ⬜ | 需打磨 | 2026-12-05 路径调研（TM16-c）：浏览器直核 producthunt.com/posts/new 与 help.producthunt.com 均撞 Cloudflare 安全验证按协议停手；公开检索口径=提交需登录 maker 账号，posts/new 起步（名称/一句话 tagline「说结果不说功能」/站点链接/maker 首评当 pitch/Gallery 首图放 demo 而非 logo），建议提前 3+ 周排期并先建 Coming Soon 页（carbonapps 2026 playbook 与 supademo 检查单口径）；Launch 前先备齐 OG 图+截图（skill 规则 7）；tokenmost 现无 PH 账号，涉注册须老板批准 |
| Hacker News Show HN | ⬜ | 谨慎 | 标题需极简事实型，社区反感营销 |

## 提交文案（直接复制）

**tagline（40字符内）**
> AI token 折扣码与免费额度情报站

**短描述（60字内）**
> TokenMost 每日人工核验 AI 平台免费额度与折扣码，覆盖国产与海外大模型，一键接入代码复制即用。

**标准描述（160字内）**
> TokenMost 每日人工核验各 AI 平台的免费额度、折扣码与试用活动。覆盖国产与海外大模型官方、聚合平台、算力服务，一键接入代码即复制即用。数据均标注核实日期与来源链接。

## 提交注意事项（摘自 skill 10 条硬规则）

1. 联系方式用 hello@tokenmost.com（品牌邮箱），不留个人电话
2. 文案禁用破折号/emoji/炒作词（unleash/revolutionary 等），事实性描述否则编辑拒
3. 提交前检查是否有蜜罐字段（隐藏输入/"Leave this empty"）
4. 及时处理验证邮件（magic link/验证码），避免卡在未验证
5. 素材齐备再批量提交：favicon/OG图/3张截图（<300KB）——**待主会话产出**

**单独判定（不进上表）**

- APIRank（apiranking.com）：❌ 不适配，不提交——TM20 于 12-06 判定其收录对象是被评级的 Claude/GPT/Gemini API 中转站，TokenMost 是情报聚合站而非中转站（TM17 12-04 的候选建议至此作废）。
- freellmapihub.com（pacocartones/free-llm-api-hub）：❌ 不适配，不提交——纯 provider 数据集，inclusion-criteria 要求 docs_url 为 provider 官方页，聚合站无类目（TM20 12-06）。
