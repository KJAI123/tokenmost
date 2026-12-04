# Supertools（therundown.ai）投稿材料包（2026-12-04，TM20）

> 目标：Supertools 目录（The Rundown AI 旗下，DR 72）。状态：材料就绪，未提交（提交动作归 TM12/TM16）。
> 幂等核查：github-backlinks-log.md 四轮在途/已投清单无此站；directory-targets.md Supertools 行 ⬜ 无提交记录 ✓

## 一、提交入口调研（2026-12-04 实测）

- `supertools.therundown.ai/submit` 实际重定向到 **`www.therundown.ai/submit`**（「Submit your AI tool」统一页），两条路：
  1. **Recommend a Tool（官方规则原文，12-04 页面实测）**：「Email **support@therundown.ai** with your tool's name, URL, category, and a one-sentence description, and our team will review it for inclusion in Supertools.」——四要素邮件投稿，免费，团队人工审。
  2. Newsletter Feature / Advertise with The Rundown：付费推广位，按硬协议（无支付）**不投**。
- Terms & Conditions 链接 = therundown.ai/terms-privacy（站点通用条款，无投稿专属限制）；页内邮件表单（Email Address + Subscribe）为订阅捕获，非投稿表单。
- 无蜜罐字段、无反向链接要求、无登录墙（邮件直投）。

## 二、四要素（email-draft.md 为可直发版本）

| 要素 | 值 |
|---|---|
| Name | TokenMost |
| URL | `https://tokenmost.com/?utm_source=supertools`（UTM 沿用 Insidr 先例惯例） |
| Category | Free AI Resources（备选 AI Tools） |
| One-sentence description | TokenMost daily-verifies free AI token quotas, discount campaigns and trials from official sources, and every entry carries a source link and a verification date, with expired offers delisted automatically. |

措辞纪律：披露式开头（I run TokenMost...）；无破折号/emoji/炒作词（unleash/revolutionary 等）；事实句式；联系邮箱 hello@tokenmost.com。

## 三、合身度评估

- Supertools 收录对象=AI 工具站（含资源/目录型先例），TokenMost 为免费情报站，免费无墙，符合「Recommend a Tool」无门槛口径。
- 风险：Rundown 团队审稿量大、回复周期未知；邮件可能进列表跟进而非即时收录。属正常周期，不催审。
- 后续（TM12/TM16 执行时）：从 hello@tokenmost.com 发送 email-draft.md 原文；回执/收录后 directory-targets.md 状态 ⬜→🔄/✅ 并记日期；收录页若被 TM13 轮查需纳入。

## 四、证据清单

- 2026-12-04 supertools.therundown.ai/submit → www.therundown.ai/submit 重定向与规则原文（浏览器实测，autoclaw-tm20）
- directory-targets.md Wave 4-A Supertools 行（DR 72，⬜）
- submission-manifest.json（zh 字段；en 描述本包独立产出，en manifest 字段仍归主会话）
