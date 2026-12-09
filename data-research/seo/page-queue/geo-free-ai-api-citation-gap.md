# GEO 引用缺口与改进建议：免费 AI API 额度对比（2026-12-04）

> 样本问题：「哪个平台的免费token最多 免费AI API额度对比」（知乎题库高关注同簇）
> 检查方式：WebBridge 匿名态实测（研究只读；样本回答只作引用缺口证据，不当事实传播、数字不外传）
> 结论：tokenmost.com 未被引用；建议文件归 page-queue，上线需主会话审核

## 一、引擎实测结果（2026-12-04）

- **Perplexity**：query URL 跳 /search/new 后命中 Cloudflare「正在进行安全验证」页——按硬协议停手未绕过，记录为该引擎本机暂不可测。
- **秘塔 metaso.cn**（匿名可答，chat/2128807034744832001）：回答全文 **未出现 tokenmost.com**；页面三处核查均 False。其实际引用的来源标题：APIRank《AI API Token 价格对比与深度测评》、《网传免费TOKEN》、《有哪些可以用的免费AI-API》、《各平台AI API免费额度及对比分析》、《全网免费 AI API 汇总，这篇文章拯救你的钱包》、《免费Token薅羊毛攻略：各平台额度汇总（2026完整版）》——来源 URL 未挂 DOM，仅标题入证。

## 二、站内可引用性基础（只读评估）

| 项 | 状态 | 证据 |
|---|---|---|
| llms.txt | ✅ 已有 | https://tokenmost.com/llms.txt 返回站点简介（但未列深页清单） |
| robots.txt AI 爬虫 | ✅ 无拦截 | 仅 Sitemap 行，GPTBot/PerplexityBot/ClaudeBot 默认放行 |
| free-ai-api.html JSON-LD | ❌ 缺失 | 全文 0 个 @type |
| H1 搜索词形态 | ✅ 「免费 AI API 额度对比」 | 与样本问题同簇 |

## 三、改进建议（按优先级，供主会话审核）

1. **free-ai-api.html 补 JSON-LD**（缺口最硬）：FAQPage（3-5 问：哪个平台免费 token 最多/哪些 API 不用注册/额度核实日期口径）+ ItemList（列出各平台条目与 verified_at）。AI 引擎抽「答案块+结构化数据」优先级最高。
2. **答案块前置**：free-ai-api.html 顶部加 50-60 字直答段，句式「截至 2026-12-04 核验，固定赠送额度最高的平台是 X（数值），免注册可用的是 Y」，每条数据随 verified_at 日期——引擎直引短答案。
3. **llms.txt 加深页清单**：现有简介下补 `## Pages` 段，映射查询→页面（免费 API 对比→free-ai-api.html、云服务器→free-cloud-servers.html、攻略→guides/），让吃 llms.txt 的引擎能落到深页。
4. **外链引证链路（慢变量）**：秘塔当前引用的都是聚合源（APIRank、薅羊毛汇总文、GitHub 清单类）。tokenmost 要被引，先进入这些源：APIRank 提交页待查、GitHub awesome 清单 PR（TM11 在跑 #19/#44/#205 等）、目录提交（TM12 Insidr 已提，待回执）。建议下轮 TM16 轮换 a 时把 **APIRank** 列入候选。

## 四、下轮轮换建议

换「免费云服务器对比」簇问题重测（例：「2026 免费云服务器 哪家 免费额度对比」），并复测 Perplexity 是否仍墙。

> 主会话审核：✅ 部分落地（12-10）——显性时效声明已加 free-ai-api.html 顶部；清单长文形态由 free-token-list.html 承接（12-09 秘塔实测的第 5 轮建议并入 llms.txt 映射）
