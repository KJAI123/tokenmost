# 人工复核证据（2026-12-14，华为信源补充批）

老板令：补充华为的信源、全部信源更新。本批做三件事：
1. 新增「华为 DevEco Code」条目（官方页直核）；
2. 给 huawei-codearts-daily 补官方定价页原文证据句；
3. 全量 sync（179 个监控源 + 已核验条目当日续期）另跑，结果见 sync 运行日志与 auto-sync 提交。

## 核查结论：DevEco Code「每天送 5 亿 DeepSeek」不成立

- 官方「配置Models」文档（developer.huawei.com，更新时间 2026-11-11）原文：**「DevEco Code当前内置GLM-5.1和GLM-5.3模型，单账号默认每分钟50次请求，登录后即可使用，无需额外配置。」**——内置免费模型是 GLM-5.1 / GLM-5.3，不是 DeepSeek；限制是每分钟 50 次，没有「每天 5 亿 Token」的任何表述。
- DeepSeek 在官方文档里属于「第三方模型」：需要自备 API Key，经 Provider 配置或 deveco.jsonc 文件接入，非白送。
- 「每天白送 5 亿 Token」来自社区文章（博客园 2026-12-12 等），发文者自己也写明「5 亿是现在的社区口径，厂商随时可能调整」。按「不采信二手信息直接立 verified」的规矩，本站不收录 5 亿口径，条目 value/rule 全部按官方原文。

## 新增：华为 DevEco Code（huawei-deveco-code）

- 来源（全部 official）：
  - 产品页 https://developer.huawei.com/consumer/cn/deveco-studio/ （「DevEco Code 开箱即用的 HarmonyOS 应用开发专属 AI Agent…」；安装指令 npm install -g @deveco/deveco-code@stable）
  - 配置Models https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-model （内置模型、50 次/分钟、第三方模型接入方式、UI 检查 Qwen3-VL）
  - 快速入门 https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-deveco-code-install （npm 分发、Windows/macOS/鸿蒙电脑运行环境）
- 页面原文（页面为 JS 壳，静态抓取只有壳文本；以下文字来自浏览器渲染后的正文，证据句带 via:browser，机器静态对不上时只判不了、不降级）：
  - > DevEco Code当前内置GLM-5.1和GLM-5.3模型，单账号默认每分钟50次请求，登录后即可使用，无需额外配置。
  - > DevEco Code 开箱即用的 HarmonyOS 应用开发专属 AI Agent，覆盖代码生成、问题修复、编译构建、功能验证等开发旅程，通过自然语言快速开发 HarmonyOS 应用。
- 处置：verified（manual，2026-12-14）。未登录、未安装、未调用。

## 补证据：华为云码道体验版（huawei-codearts-daily）

- 来源：https://codearts.huaweicloud.com/pricing （静态可抓）
- 页面原文：
  - > 体验版 包含： 每日赠送积分：50 积分 主流模型可用，旗舰模型限次体验
- 处置：补 evidence 原文句；verified_at 由当日 sync 按源续期（源 codearts-current-pricing 已开 auto_verify，锚点=50 积分等，今日已续）。

## 其余华为条目

- officeace-daily-100（华为果办）：evidence 2026-12-12 在，由当日 sync 按原文句续期。
- codearts-skill-1000（Skill 创新赛签到）：已 expired（赛事页口径），保持。
- 监控源：华为 4 个 watch 源都在（codearts 定价、果办活动页+计费文档、码道赛事页），无需新增。

抓取方式：官方页直取（curl/urllib，UA tokenmost-ops-verify）+ 老板 Chrome 的 Kimi WebBridge 只读渲染华为文档 SPA。未登录任何账号，未点击领取，未调用任何模型 API。生成时间 2026-12-14（北京时间）。

## 同日全量更新中发现并修正的三条（1/2 告警清零）

- **clixad-free**：官方 docs/models 页（12-13 更新）把免费池提到 300,000 credits/天（原 60,000），免费模型 3→4（Gemini 3.8 Flash 同池免费，两款 Gemini 至 2027-01-15）；页面从 /free-ai-models-for-coding/ 搬到 /docs/models/（308）。value/rule/额度池按原文改写，quota_revision 留痕，新 URL 进 sources、旧地址保留。
- **experiential-core-free**：额度实质不变（10 RPM / 250K TPM 每核心模型、每天共享 1M Token），页面措辞变了——证据句更新为「Free limits 10 RPM and 250K TPM per core model, with 1M tokens/day shared across GPT-6 Luna, DeepSeek V4.1 Flash 1017 and Clef.」，value 补模型名。
- **deep-trae-intl-pricing**：价格口径不变（Free $0 / Pro $20 / Pro+ $60 / Ultra $200、年付省 17%，浏览器渲染复核一致）；官方页对脚本抓取变成 408 字壳页，全部证据句转 via:browser（机器对不上只判不了、不降级），页面把 TraeWork 改称 Trae。
