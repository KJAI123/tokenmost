# 公网 IP 标注（2026-12-14，服务器羊毛页）

老板令：服务器羊毛页增加「是否带公网 IP」。21 条在架 freecloud 条目逐条标注 `net` 字段，聚合页（free-cloud-servers.html）新增「公网 IP」列、直答段加公网 IP 计数、FAQ 补一条公网 IP 避雷说明。

## 口径

| 标注 | 含义 | 条数 |
|---|---|---|
| 🌐 独立公网 IP | 官方明确 VM 网络含公网 IPv4 | 2 |
| 🔌 端口/域名发布 | 无独立 IP，经端口转发或平台域名公网可达 | 8 |
| 💸 公网 IP 另付 | 机器免费但公网 IP 是单独计费资源 | 2 |
| 🚫 无公网入口 | 平台内运行/开发环境，无对外入口 | 3 |
| 🔗 平台 API（无主机） | 平台 API 服务，无自部署主机 | 1 |
| 🏷️ 域名服务（无主机） | 免费域名，无主机概念 | 3 |
| 未标注 | 官方页反爬/失效未核 | 2（vultr 官网 403；codehost 官网 403） |

## 关键依据（官方页原文）

- **Oracle = 独立公网 IP**：docs.oracle.com Always Free Resources 页——「Networking: Includes one VNIC with **one public IP address** and up to 50 Mbps network bandwidth via the internet.」（证据句已入条目 evidence）
- **AWS = 独立公网 IP**：aws.amazon.com What's New（2024-02）——「AWS Free Tier now includes **750 hours of free Public IPv4 addresses**, as charges for Public IPv4 begin」（首 12 个月、自动分配公网地址；证据句已入条目 evidence）
- **GCP = 公网 IP 另付**：cloud.google.com 网络定价页——「在 标准虚拟机实例 上使用的静态和临时 IP 地址 **US$0.005 / 1 hour**」，免费层对「已分配但未使用」的静态 IP 只有每月 0–1 小时减免；免费层文档只承诺 e2-micro 工时/磁盘/出网三项，不含外部 IP 减免（证据句已入条目 evidence）
- **Azure = 公网 IP 另付**：azure.com 免费服务清单（12 个月/永久免费两组）无 Public IP 条目；IP 定价页将公共 IP 列为按 SKU 计费的付费资源。$200 赠金期内可抵扣

## 端口/域名发布（8 条）

InstaBox（16 个发布端口走平台公网 HTTPS）、Serv00（共享主机可开 3 个 TCP/UDP 端口）、GitHub Codespaces（官方端口转发）、Hugging Face Spaces（*.hf.space）、Modal（web endpoint）、e2b（沙盒公网 URL）、Daytona（预览 URL）、Cloudflare Workers（*.workers.dev/自定义域名）——均为平台入口公网可达，机器本身无独立公网 IP。

## 其余

- 无公网入口：AgentScope（平台内跑 Agent）、Simular Box（经平台/MCP 连接的云电脑）、Lightning AI（开发环境）
- 平台 API：AMD Token Factory（OpenAI/Anthropic 兼容端点，无自部署主机）
- 域名服务：Northwest / DNSHE / DigitalPlat（免费域名，无主机概念）
- Vultr（$250 试用，待复核）：官网 vultr.com 对脚本 403、浏览器渲染也未能取到定价正文——按规矩不标注，页面显示「未标注」；恢复后补
- CodeHost（已失效）：官网 403，不标注

抓取方式：官方页直取（urllib/curl，UA tokenmost-ops-verify）+ 老板 Chrome 的 Kimi WebBridge 只读渲染 JS 壳页（AWS 免费页/GCP/Vultr）。未登录、未领取、未调用。生成时间 2026-12-14（北京时间）。
