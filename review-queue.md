# 人工复核队列（sync.py 每次运行自动重算；人工修复对应条目后自动消失）

机器每天按官方页原文核验一次（有 `evidence` 原文句看句子在不在，没有的看数字锚点）。机器判断不了或判断为「已变」的都在这里：待复核、即将超期、证据不足、到期人工复看、来源失联、RSS 草稿。
处理方式：打开官方页核对 → 改 deals.json 对应条目（更新 value → 把原文句写进 `evidence: [{"url","quote"}]` → `verify_status:"verified"`；不实 → 归档并保留证据）。

- **待复核** `moss-api-quickstart`（MOSS API）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「Input (cache miss) CNY 0.48 / 1M tokens 9.60 credits / 1M to」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `100milionseek-free-daily`（100milionseek）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「Each account gets 100000000 tokens per UTC day」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `cheapllm-beta-free`（cheapllm.shop）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「Free accounts get 25000 input and 2000 output tokens per hou」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `ccode-free-monthly`（CCode）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「Seven open models, no card.」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `xinghuo-signup`（讯飞星火）：源 xfyun-spark-docs 页面于 2026-12-10 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `google-ai-studio`（Google AI Studio）：源 gemini-pricing 页面于 2026-12-11 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `google-student`（Google AI Studio）：源 gemini-students 页面于 2026-12-11 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `groq-free`（Groq）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「openai/gpt-oss-120b 30 1K 8K 200K」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **疑似已变** `siliconflow-freemodels`：原文证据句未在源页出现：「Hunyuan-MT-7B tencent/Hunyuan-MT-7B 免费 免费 - 百度 PaddleOCR-VL-」 → 复看官方页；下次核验仍对不上会自动降为待复核
- **待复核** `sensenova-lite`（商汤日日新）：每日核验未通过（连续 2 次）：https://www.sensenova.cn/token-plan：锚点未命中 1/2（6.8） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `deep-minimax-mplan`（MiniMax）：源 quota-review-9ee8e8cdb5 页面于 2026-12-05 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `deep-xunfei-39-crash`（讯飞星辰 MaaS）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `deep-intern-inkpoint`（书生·端砚（上海AI实验室））：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **疑似已变** `cline-pass-deepseek`：原文证据句未在源页出现：「ClinePass costs $9.99/month. Additional processing fees may 」 → 复看官方页；下次核验仍对不上会自动降为待复核
- **疑似已变** `cline-free-tier`：原文证据句未在源页出现：「Cline is free for individual developers. Pay only for AI inf」 → 复看官方页；下次核验仍对不上会自动降为待复核
- **待复核** `anti-charge-checklist`（防扣费四条（全网通用））：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `trae-free-tier`（Trae）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「新用户注册福利 一次性赠送 1500 积分」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `comet-free`（Perplexity Comet）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `qwen-app-5h-limit`（千问）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `poe-daily-points`（Poe）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `doubao-pro-invite`（豆包电脑版）：源 doubao-original-trial 页面于 2026-12-11 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `perplexity-education-pro`（Perplexity）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `vultr-trial-250`（Vultr）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `tencent-ima-daily`（腾讯 ima）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `minimax-code-daily-400`（MiniMax Code）：源 quota-review-dec05-minimax-code-daily-400 页面于 2026-12-11 变更（连续 2 次观测一致） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `wps-lingxi-daily`（WPS 灵犀）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `ace-music-daily-20`（ACE Music）：超过 14 天未被任何数据源自动续期（源失联或未配置监控） → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **待复核** `ccode-usage-credits-discount`（CCode）：每日核验未通过（连续 2 次）：原文证据句未在源页出现：「Free $ 0 per month $10 of usage a month Seven open models No」 → 核实后更新 value/notes、把官方原文句写进 `evidence`，再改 `verify_status:"verified"`
- **源失联** `linuxdo-rss`：连续 104 次失败（HTTPError: HTTP Error 403: Forbidden）→ 检查 URL 是否失效，或从 tools/sources.json 移除
- **源失联** `quota-review-dec05-runway-free-125`：连续 22 次失败（HTTPError: HTTP Error 403: Forbidden）→ 检查 URL 是否失效，或从 tools/sources.json 移除
- **源失联** `terms-96612fe5b9e2`：连续 42 次失败（HTTPError: HTTP Error 403: Forbidden）→ 检查 URL 是否失效，或从 tools/sources.json 移除
- **领取入口需检查** ace-music-daily-20：连续 17 次未确认可达（http_error）；权益保持原核验状态
- **领取入口需检查** digitalplat-dpdns-free：连续 17 次未确认可达（access_limited）；权益保持原核验状态
- **领取入口需检查** oracle-cloud-always-free：连续 17 次未确认可达（access_limited）；权益保持原核验状态
- **领取入口需检查** comet-free：连续 17 次未确认可达（access_limited）；权益保持原核验状态
- **领取入口需检查** perplexity-education-pro：连续 17 次未确认可达（access_limited）；权益保持原核验状态
- **领取入口需检查** vultr-trial-250：连续 17 次未确认可达（access_limited）；权益保持原核验状态
- **待补证据** `deepseek-offpeak`：https://api-docs.deepseek.com/zh-cn/quick_start/pricing：条目没有可用数字锚点 → 打开官方页核对，把原文句写进 `evidence: [{"url","quote"}]`；不实就改值或归档
- **待补证据** `deep-trae-cn-pricing`：源页都抓不到（HTTPError: HTTP Error 403: Forbidden） → 打开官方页核对，把原文句写进 `evidence: [{"url","quote"}]`；不实就改值或归档
- **待补证据** `deepseek-server-search-billing`：https://api-docs.deepseek.com/zh-cn/quick_start/pricing：条目没有可用数字锚点 → 打开官方页核对，把原文句写进 `evidence: [{"url","quote"}]`；不实就改值或归档
