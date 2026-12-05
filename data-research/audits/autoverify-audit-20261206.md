# 自动续证资格审计（2026-12-06 00:30 生成，只读）

问题：sources.json 的 watch 源没有一个开 `auto_verify`，sync.py 因此从不续核验戳；已发布条目超过 14 天即降「待复核」。
本次审计 167 个源（关联已发布条目），新抓 2 页，判定锚点阈值 60%。判定只说明「页面静态文本是否仍含条目关键数字」，不代表权益已实领。

## 结论

- 全库待复核 167 条；本次审计覆盖到其中 100 条（其余 67 条没有挂任何监控源）
- **eligible（可开自动续证）**：112 个源 / 119 条条目，其中待复核 78 条
    - 其上当前**已核验**的 51 条：开了自动续证就不会再掉成待复核
    - 待复核里**强证据**（锚点 ≥3 且覆盖 ≥80%）32 条：人工复核一遍即可恢复；**弱证据**（锚点 ≤2 或覆盖 <80%）46 条：必须逐条读页面原文
- changed（页面在但数字对不上，需人工复核）：44 个源 / 43 条
- shell（JS 空壳，静态页不含规则）：10 个源 / 0 条
- fetch-fail（抓不到）：1 个源 / 1 条

处置建议：`eligible` 的源把 `auto_verify` 改 true（sync 在页面哈希不变时续证、连续两次观测到变化仍会降级待复核）。注意 sync 的续证只作用于「仍是 verified」的条目——已经待复核的要人工核实恢复之后，自动续证才接得上。`shell` 的源需要换成静态可读的规则页或走人工 / 接口核验；`changed` 的进复核队列。改不改由主会话与老板定，本脚本不动数据。

## 可开自动续证（112 个源）

| 源 | 页面 | 关联条目（状态 / 命中锚点） | 说明 |
| --- | --- | --- | --- |
| 100milionseek-free-api-rules | https://100milionseek.top/docs | 100milionseek-free-daily（已核验 / 覆盖率 100% / 命中 100, 4.1, 100000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| teleai-xing41-coupon-official | https://www.teleai.com.cn/ | teleai-xing41-preview-1b（待复核 / 覆盖率 100% / 命中 4.1, 10, 10, 1000000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| zhipu-coding-overview | https://docs.bigmodel.cn/cn/coding-plan/overview | deep-zhipu-coding-plan-points（待复核 / 覆盖率 100% / 命中 2,000, 10,000, 12,000, 60,000, 28,000, 140,000） | 锚点平均覆盖率 100%（1 条） |
| zcode-trial-configuration | https://zcode.z.ai/cn/docs/configuration | deep-zhipu-trialplan-r7（已核验 / 覆盖率 100% / 命中 5.4, 300, 5.3, 500, 800, 3000000 tokens, 5000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| autoclaw-m11w3-official | https://autoclaw.zhipuai.cn/blog/news/M11W3/ | autoclaw-m11w3-login（已失效 / 覆盖率 100% / 命中 10,000, 10000 credits） | 锚点平均覆盖率 100%（1 条） |
| microsoft-startups-milestones | https://learn.microsoft.com/en-us/startups/standard-benefits/unlock-more-benefits | azure-startups-5k（待复核 / 覆盖率 100% / 命中 5,000） | 锚点平均覆盖率 100%（1 条） |
| deepseek-pricing | https://api-docs.deepseek.com/zh-cn/quick_start/pricing | deepseek-price（待复核 / 覆盖率 100% / 命中 27）；deepseek-offpeak（待复核）；deepseek-cache（待复核 / 覆盖率 100% / 命中 0.04, 0.02）；deepseek-server-search-billing（待复核） | 锚点平均覆盖率 100%（2 条） |
| zhipu-promotion | https://docs.bigmodel.cn/cn/update/promotion | zhipu-signup（待复核 / 覆盖率 100% / 命中 2,000）；zhipu-pinhaomo（待复核 / 覆盖率 100% / 命中 10） | 锚点平均覆盖率 100%（2 条） |
| bailian-quota | https://help.aliyun.com/zh/model-studio/new-free-quota | deep-bailian-newuser-quota（待复核 / 覆盖率 98% / 命中 100, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens） | 锚点平均覆盖率 98%（1 条） |
| ark-freequota | https://docs.volcengine.com/docs/ark/free-inference-quota | deep-volc-free-quota（已核验 / 覆盖率 100% / 命中 50） | 锚点平均覆盖率 100%（1 条） |
| kimi-trial | https://www.kimi.com/help/kimi-api/api-free-trial | kimi-voucher（待复核 / 覆盖率 100% / 命中 15, 3.1, 15 CNY） | 锚点平均覆盖率 100%（1 条） |
| kimi-pricing | https://platform.kimi.com/docs/pricing/chat | kimi-filefree（待复核 / 覆盖率 100% / 命中 100）；kimi-cache（待复核 / 覆盖率 100% / 命中 3.1） | 锚点平均覆盖率 100%（2 条） |
| qianfan-quota | https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg | qianfan-signup（待复核 / 覆盖率 100% / 命中 17, 100, 4.5, 3.1, 235） | 锚点平均覆盖率 100%（1 条） |
| siliconflow-billing | https://docs.siliconflow.com/cn/faqs/billing-rules | siliconflow-signup（待复核 / 覆盖率 100% / 命中 16, 16, 16 CNY） | 锚点平均覆盖率 100%（1 条） |
| siliconflow-referral | https://www.siliconflow.cn/developer-talk/od7wj9rr23p95uhihmhrombp | siliconflow-referral（已核验 / 覆盖率 100% / 命中 16）；siliconflow-signup（待复核 / 覆盖率 100% / 命中 16, 16, 16 CNY） | 锚点平均覆盖率 100%（2 条） |
| minimax-pricing | https://platform.minimax.cn/docs/pricing/overview.md | minimax-m3-half（待复核 / 覆盖率 100% / 命中 2.1, 8.4, 3.1）；minimax-h3-image-4k-half-price（待复核 / 覆盖率 100% / 命中 1660） | 锚点平均覆盖率 100%（2 条） |
| groq-limits | https://console.groq.com/docs/rate-limits | groq-free（已核验 / 覆盖率 67% / 命中 120, 20） | 锚点平均覆盖率 67%（1 条） |
| github-pack | https://education.github.com/pack | github-student-pack（已核验 / 覆盖率 100% / 命中 100, 12, 365, 100 USD） | 锚点平均覆盖率 100%（1 条） |
| azure-students | https://azure.microsoft.com/en-us/free/students | azure-student（待复核 / 覆盖率 100% / 命中 100, 12） | 锚点平均覆盖率 100%（1 条） |
| sambanova-limits | https://docs.sambanova.ai/docs/en/models/rate-limits | sambanova-free（待复核 / 覆盖率 100% / 命中 120, 20, 200000 tokens） | 锚点平均覆盖率 100%（1 条） |
| ohmygpt-pricing | https://www.ohmygpt.com/pricing | ohmygpt-referral（待复核 / 覆盖率 100% / 命中 20, 4.7, 20 USD） | 锚点平均覆盖率 100%（1 条） |
| autodl-coupon | https://www.autodl.com/docs/coupon/ | autodl-student（已核验 / 覆盖率 100% / 命中 30） | 锚点平均覆盖率 100%（1 条） |
| gpushare-coupon | https://gpushare.com/docs/free_ride/coupon | gpushare-invite（已核验 / 覆盖率 100% / 命中 20, 10, 10 CNY）；gpushare-nov（待复核 / 覆盖率 100% / 命中 20, 30, 50 CNY） | 锚点平均覆盖率 100%（2 条） |
| dify-pricing | https://dify.ai/pricing | dify-selfhost（待复核 / 覆盖率 100% / 命中 200, 200 credits） | 锚点平均覆盖率 100%（1 条） |
| bigmodel-pricing | https://docs.bigmodel.cn/cn/guide/start/pricing.md | zhipu-flash-free（待复核）；deep-zhipu-flash-correction-r7（待复核 / 覆盖率 100% / 命中 5.3, 0.8, 2.8, 0.23） | 锚点平均覆盖率 100%（1 条） |
| xfyun-coding-plan | https://www.xfyun.cn/doc/spark/CodingPlan.html | xfyun-offpeak（待复核 / 覆盖率 100% / 命中 0.8）；deep-xunfei-coding-plan（待复核 / 覆盖率 100% / 命中 199, 999）；deep-xunfei-claude-code（待复核） | 锚点平均覆盖率 100%（2 条） |
| copilot-plans | https://docs.github.com/en/copilot/get-started/plans | deep-copilot-ai-credits（待复核 / 覆盖率 100% / 命中 0.01, 1500, 15 USD） | 锚点平均覆盖率 100%（1 条） |
| opendesign-go-referral | https://go.open-design.ai/ | opendesign-reset-card-invite（待复核 / 覆盖率 100% / 命中 10, 220, 220 USD） | 锚点平均覆盖率 100%（1 条） |
| cloudflare-ai-free-policy | https://developers.cloudflare.com/workers-ai/platform/pricing/ | cloudflare-workers-ai-free（已核验 / 覆盖率 100% / 命中 10,000, 10000 neurons） | 锚点平均覆盖率 100%（1 条） |
| rovo-dev-credit-policy | https://support.atlassian.com/rovo/docs/view-your-rovo-dev-credit-usage/ | atlassian-rovo-dev-free（待复核 / 覆盖率 100% / 命中 350, 350 credits） | 锚点平均覆盖率 100%（1 条） |
| copilot-free-policy | https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing | github-copilot-free（待复核 / 覆盖率 100% / 命中 2,000, 2000 requests） | 锚点平均覆盖率 100%（1 条） |
| rime-credit-policy | https://www.rime.ai/pricing | rime-monthly-50usd（已核验 / 覆盖率 100% / 命中 50, 50 USD）；rime-stt-free-nov19（已失效 / 覆盖率 50% / 命中 19） | 锚点平均覆盖率 75%（2 条） |
| livekit-inference-credit-policy | https://docs.livekit.io/deploy/admin/quotas-and-limits/ | livekit-monthly-2.5usd（已核验 / 覆盖率 100% / 命中 2.50, 2.5 USD） | 锚点平均覆盖率 100%（1 条） |
| elevenlabs-free-credit-policy | https://elevenlabs.io/pricing | elevenlabs-free-10k（已核验 / 覆盖率 100% / 命中 10,000, 10000 credits） | 锚点平均覆盖率 100%（1 条） |
| zed-student-credit-policy | https://zed.dev/education | zed-student-10usd（已核验 / 覆盖率 100% / 命中 12, 10, 10 USD） | 锚点平均覆盖率 100%（1 条） |
| qiniu-conatus-rule | https://www.qiniu.com/ai/free-models/conatus-2026 | qiniu-conatus-1e8（待复核 / 覆盖率 100% / 命中 12, 31, 23, 59, 100000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| qoder-international-credit-estimates | https://docs.qoder.com/account/pricing | deep-qoder-daily-credits（待复核 / 覆盖率 100% / 命中 100, 100 credits） | 锚点平均覆盖率 100%（1 条） |
| workbuddy-global-credit-estimates | https://www.workbuddy.ai/docs/workbuddy/pricing | workbuddy-intl-free（待复核 / 覆盖率 100% / 命中 100, 30, 100 credits, 30 credits）；workbuddy-intl-pro（待复核 / 覆盖率 100% / 命中 10, 2,000, 2000 credits, 50 credits） | 锚点平均覆盖率 100%（2 条） |
| longcat-current-changelog | https://longcat.chat/platform/docs/change-log | longcat-2.5-free-2w（待复核 / 覆盖率 100% / 命中 2.5, 11, 09） | 锚点平均覆盖率 100%（1 条） |
| codearts-current-pricing | https://codearts.huaweicloud.com/pricing | huawei-codearts-daily（已核验 / 覆盖率 100% / 命中 50, 50 credits）；codearts-skill-1000（已核验 / 覆盖率 100% / 命中 100, 100 credits） | 锚点平均覆盖率 100%（2 条） |
| opencode-go-limits | https://opencode.ai/console/go | opencode-go-deepseek（待复核 / 覆盖率 89% / 命中 10, 5.3, 200, 400, 500, 1,000, 11, 20） | 锚点平均覆盖率 89%（1 条） |
| opencode-free-pricing | https://opencode.ai/docs/console/models/ | opencode-zen-free（已核验 / 覆盖率 100% / 命中 11, 4.1, 2.6） | 锚点平均覆盖率 100%（1 条） |
| serv00-free-hosting-offer | https://www.serv00.com/ | serv00-free-hosting（待复核 / 覆盖率 100% / 命中 512, 100） | 锚点平均覆盖率 100%（1 条） |
| qoder-daily-eligibility | https://docs.qoder.com/events/100credits | deep-qoder-daily-credits（待复核 / 覆盖率 100% / 命中 100, 100 credits） | 锚点平均覆盖率 100%（1 条） |
| qoder-offpeak-discounts | https://docs.qoder.com/events/offpeakrate | qoder-qwen-offpeak-discount（待复核 / 覆盖率 100% / 命中 3.8, 0.2, 0.04）；qoder-ultimate-offpeak-november（已失效 / 覆盖率 83% / 命中 0.4, 2026, 30, 08, 00） | 锚点平均覆盖率 92%（2 条） |
| ctyun-free-model-packs | https://www.ctyun.cn/document/11061839/11100599 | ecloud-tianyi-25m（待复核 / 覆盖率 67% / 命中 50, 14） | 锚点平均覆盖率 67%（1 条） |
| ctyun-tokenhub-changelog | https://www.ctyun.cn/document/11061839/00000000 | ecloud-tianyi-25m（待复核 / 覆盖率 100% / 命中 50, 14, 500000 tokens） | 锚点平均覆盖率 100%（1 条） |
| tencenthub-deepseek-search-fees | https://cloud.tencent.com/announce/detail/2538 | tencenthub-deepseek-search-billing（待复核 / 覆盖率 100% / 命中 100, 500）；tencenthub-signup（待复核 / 覆盖率 57% / 命中 100, 50, 100, 2026） | 锚点平均覆盖率 79%（2 条） |
| quota-review-e7d6f7b366 | https://docs.trae.cn/ide_plans-and-billing | trae-free-tier（已核验 / 覆盖率 100% / 命中 500, 1,500, 100, 500 credits, 1500 credits, 100 credits）；trae-code-fission（待复核 / 覆盖率 80% / 命中 1,500, 500, 500, 500 credits） | 锚点平均覆盖率 90%（2 条） |
| quota-review-fdc5b81806 | https://docs.trae.cn/ide_invite-new-users-to-earn-credits-for-traecode | trae-code-fission（待复核 / 覆盖率 60% / 命中 500, 500, 500 credits） | 锚点平均覆盖率 60%（1 条） |
| quota-review-8c83a2fdbd | https://www.codebuddy.cn/docs/ide/Account/pricing | deep-codebuddy-free-kimi（待复核 / 覆盖率 100% / 命中 500, 500 credits）；workbuddy-free（待复核 / 覆盖率 100% / 命中 500, 500 credits） | 锚点平均覆盖率 100%（2 条） |
| quota-review-773bf623cf | https://clixad.io/free-ai-models-for-coding/ | clixad-free（已核验 / 覆盖率 100% / 命中 60000, 60000 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-fc936a6181 | https://freepi.ai/credits | freepi-terminal-free（待复核 / 覆盖率 100% / 命中 5000, 5000 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-99b6e53c88 | https://activity.huaweicloud.com/officeace.html | officeace-daily-100（已核验 / 覆盖率 100% / 命中 300, 50, 300 credits, 50 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-1d8ff6c5b9 | https://adp.tencent.com/pricing/home | tencent-adp-15k（已核验 / 覆盖率 100% / 命中 15,000, 15, 15000 PU） | 锚点平均覆盖率 100%（1 条） |
| quota-review-992d4df445 | https://support.atlassian.com/subscriptions-and-billing/docs/how-billing-works-for-rovo-dev-standard/ | atlassian-rovo-dev-free（待复核 / 覆盖率 100% / 命中 350, 350 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-a03104fba0 | https://docs.cohere.com/docs/rate-limits | cohere-trial（待复核 / 覆盖率 100% / 命中 1,000, 1000 requests） | 锚点平均覆盖率 100%（1 条） |
| quota-review-ad5c4917e9 | https://docs.qoder.cn/product-overview/billing-description | deep-qoder-cn-free（待复核 / 覆盖率 100% / 命中 300, 300 credits） | 锚点平均覆盖率 100%（1 条） |
| qoder-cn-task-rewards | https://docs.qoder.cn/events/task-rewards | qoder-cn-new-user-task-rewards（待复核 / 覆盖率 100% / 命中 10, 18） | 锚点平均覆盖率 100%（1 条） |
| meoo-official-pricing | https://docs.meoo.com/pricing | miao-wu-daily-2000（待复核 / 覆盖率 100% / 命中 5,000, 500, 5000 credits, 500 credits） | 锚点平均覆盖率 100%（1 条） |
| fastgpt-official-pricing | https://fastgpt.cn/price | fastgpt-free（待复核 / 覆盖率 100% / 命中 100, 10, 100 credits） | 锚点平均覆盖率 100%（1 条） |
| cline-pass-official | https://cline.bot/cline-pass | cline-pass-deepseek（已核验 / 覆盖率 100% / 命中 9.99） | 锚点平均覆盖率 100%（1 条） |
| autoclaw-m11w4-login-terms | https://autoclaw.z.ai/en/blog/news/M11W4/ | autoclaw-m11w4-login（已失效 / 覆盖率 75% / 命中 23, 29, 5000） | 锚点平均覆盖率 75%（1 条） |
| zhipu-hangzhou-personal-discount-terms | https://docs.bigmodel.cn/cn/coding-plan/hangzhou-rules | zhipu-hangzhou-personal-discount（待复核 / 覆盖率 100% / 命中 44, 51） | 锚点平均覆盖率 100%（1 条） |
| workbuddy-free-terms | https://www.workbuddy.cn/docs/workbuddy/Pricing | workbuddy-free（待复核 / 覆盖率 100% / 命中 500, 500 credits） | 锚点平均覆盖率 100%（1 条） |
| edgeone-makers-free-quotas | https://pages.edgeone.ai/document/limits-and-quotas | edgeone-makers-50w（已核验 / 覆盖率 100% / 命中 50, 500000 tokens） | 锚点平均覆盖率 100%（1 条） |
| scaleway-generative-new-customer | https://www.scaleway.com/en/generative-apis/ | scaleway-generative-welcome（已核验 / 覆盖率 100% / 命中 100, 1000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| openrouter-free-rate-policy | https://openrouter.ai/docs/api_reference/limits | openrouter-free（待复核 / 覆盖率 100% / 命中 12, 50 requests）；ernie-5.5-flash-free（待复核 / 覆盖率 67% / 命中 50, 50 requests） | 锚点平均覆盖率 83%（2 条） |
| vikasit-nova-free-policy | https://vikasit.ai/inference | vikasit-nova-free（已核验 / 覆盖率 100% / 命中 200, 2000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-243b294eb5e1 | https://www.gongjiyun.com/activities/rfiuwpe9liory1kc25jcoxv2ntg | gongji-subsidy（待复核 / 覆盖率 100% / 命中 50, 1,500） | 锚点平均覆盖率 100%（1 条） |
| terms-d04d024154b8 | https://docs.siliconflow.cn/docs/userguide/faqs/rate-limit-and-upgradation | siliconflow-freemodels（已核验 / 覆盖率 100% / 命中 1.5） | 锚点平均覆盖率 100%（1 条） |
| terms-76fbe324d496 | https://openrouter.ai/collections/free-models | openrouter-boost（已核验 / 覆盖率 100% / 命中 50, 1,000, 20, 10） | 锚点平均覆盖率 100%（1 条） |
| terms-6b43c566b2b6 | https://help.aliyun.com/zh/model-studio/model-pricing | deep-bailian-pricing（待复核）；deep-bailian-newuser-quota（待复核 / 覆盖率 100% / 命中 55, 100, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens, 1000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-34ab7e03b2e1 | https://www.scnet.cn/ac/openapi/doc/2.0/moduleapi/plans/token-plan.html | deep-scnet-token-plan（待复核 / 覆盖率 100% / 命中 30, 60,000, 60000 credits）；deep-scnet-deepseek-price（待复核 / 覆盖率 67% / 命中 4.1, 0.13） | 锚点平均覆盖率 83%（2 条） |
| terms-b01ee3d5fe45 | https://www.xfyun.cn/doc/spark/TokenPlan.html | deep-xunfei-token-plan（待复核 / 覆盖率 100% / 命中 200） | 锚点平均覆盖率 100%（1 条） |
| terms-c1e212e4d26b | https://docs.bigmodel.cn/cn/coding-plan/faq | deep-zhipu-trial-card（待复核 / 覆盖率 100% / 命中 2,000, 5.4, 5.3, 5.3, 2000 credits） | 锚点平均覆盖率 100%（1 条） |
| terms-96612fe5b9e2 | https://www.trae.cn/pricing | deep-trae-cn-pricing（待复核 / 覆盖率 100% / 命中 49, 99, 239, 699） | 锚点平均覆盖率 100%（1 条） |
| terms-8f53c2809275 | https://help.aliyun.com/zh/lingma/account-and-subscription | deep-qoder-cn-paid（待复核 / 覆盖率 100% / 命中 59, 2,000, 169, 6,000） | 锚点平均覆盖率 100%（1 条） |
| terms-66da71cbf7b8 | https://cloud.luchentech.com/doc/docs/welfare/invitation-bonus | deep-luchentech-welfare（待复核 / 覆盖率 100% / 命中 10, 10, 50） | 锚点平均覆盖率 100%（1 条） |
| terms-b23f724e0ad5 | https://colossalai.org/zh-Hans/docs/get_started/bonus | deep-luchentech-opensource（待复核 / 覆盖率 100% / 命中 50, 500） | 锚点平均覆盖率 100%（1 条） |
| terms-30a2f70dbd33 | https://cursor.com/pricing | deep-cursor-x-subscription（待复核 / 覆盖率 100% / 命中 30, 100, 200） | 锚点平均覆盖率 100%（1 条） |
| terms-4159ec1ffae5 | https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers | deep-anthropic-sub-credits-r4（已核验 / 覆盖率 100% / 命中 100, 200, 20, 100, 500） | 锚点平均覆盖率 100%（1 条） |
| terms-781d2cbaf910 | https://mimo.mi.com/docs/zh-CN/quick-start/promotions/new%20user | xiaomi-mimo-free5（待复核 / 覆盖率 100% / 命中 40） | 锚点平均覆盖率 100%（1 条） |
| terms-3723305051e2 | https://mimo.mi.com/docs/zh-CN/quick-start/promotions/refer | xiaomi-mimo-refer（待复核 / 覆盖率 100% / 命中 10, 10 CNY） | 锚点平均覆盖率 100%（1 条） |
| terms-636c922deff1 | https://aws.amazon.com/startups/credits/ | aws-activate（待复核 / 覆盖率 100% / 命中 200,000） | 锚点平均覆盖率 100%（1 条） |
| terms-c661f469c0a8 | https://cloud.google.com/startup/ai | google-startups（待复核 / 覆盖率 100% / 命中 350,000） | 锚点平均覆盖率 100%（1 条） |
| terms-d960ef54a8b5 | https://mimo.mi.com/docs/zh-CN/price/token-plan | xiaomi-mimo-tokenplan（待复核 / 覆盖率 100% / 命中 39, 41, 4100000000 credits） | 锚点平均覆盖率 100%（1 条） |
| terms-d97a4d3ab98a | https://www.ibm.com/products/watsonx-ai/pricing | ibm-watsonx-lite（已核验 / 覆盖率 100% / 命中 30, 300000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-05d714583bb6 | https://www.ibm.com/docs/en/watsonx/saas?topic=cloud-watsonxai-runtime-plans | ibm-watsonx-lite（已核验 / 覆盖率 100% / 命中 30, 300000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-84b7197e9afe | https://free.ai/developer/ | freeai-selfhosted-chat（已核验 / 覆盖率 100% / 命中 30000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-dbd4189b5f3e | https://free.ai/tokens/ | freeai-selfhosted-chat（已核验 / 覆盖率 100% / 命中 30000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-a43eab397933 | https://www.cleanapis.com/pricing | cleanapis-free-chat（已核验 / 覆盖率 100% / 命中 50, 500000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-0955fe129523 | https://dreamprompting.com/api-docs?lang=en | dreamprompting-free（已核验 / 覆盖率 100% / 命中 24, 50, 500000 tokens） | 锚点平均覆盖率 100%（1 条） |
| terms-f36b673693af | https://regolo.ai/pricing/ | regolo-core-trial（待复核 / 覆盖率 67% / 命中 30, 100） | 锚点平均覆盖率 67%（1 条） |
| xfyun-spark-nov17 | https://www.xfyun.cn/activities/promotion | xfyun-spark-x26-nov17（已核验 / 覆盖率 100% / 命中 2.6, 10, 1000000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-codearts-skill-1000 | https://support.huaweicloud.com/offers-codeartsagent/codeartsagent_offers_0008.html | codearts-skill-1000（已核验 / 覆盖率 100% / 命中 100, 100 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-astudio-daily-100 | https://agent.xfyun.cn/studio-guide/pricing | astudio-daily-100（已核验 / 覆盖率 100% / 命中 100, 1,000, 100 credits, 1000 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-qoder-cn-daily-credits | https://docs.qoder.cn/zh/events/100credits | qoder-cn-daily-credits（已核验 / 覆盖率 100% / 命中 100, 100 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-officeace-daily-100 | https://support.huaweicloud.com/price-officeace/officeace_05_0001.html | officeace-daily-100（已核验 / 覆盖率 100% / 命中 300, 50, 300 credits, 50 credits） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-aliyun-yungongkaiwu-student | https://help.aliyun.com/zh/model-studio/introduction-to-yungongkaiwu | aliyun-yungongkaiwu-student（已核验 / 覆盖率 100% / 命中 300, 300 CNY） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-telnyx-25usd | https://support-v2.telnyx.com/en/articles/14327893-telnyx-pretrial-accounts | telnyx-25usd（已核验 / 覆盖率 100% / 命中 25, 25 USD） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-wx-miniprogram-growth-1b | https://docs.cloudbase.net/ai/ai-inspire-plan | wx-miniprogram-growth-1b（已核验 / 覆盖率 100% / 命中 10, 10, 1000000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-scnet-double11-100m | https://www.scnet.cn/home/subject/double11/index.html | scnet-double11-100m（已核验 / 覆盖率 100% / 命中 30, 100000000 tokens） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-qianfan-new-20cny | https://cloud.baidu.com/doc/qianfan/index.html | qianfan-new-20cny（已核验 / 覆盖率 100% / 命中 20, 20 CNY） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-zed-pro-trial-5usd | https://zed.dev/pricing | zed-pro-trial-5usd（已核验 / 覆盖率 100% / 命中 14） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-vmodel-new-10usd | https://vmodel.ai/docs/api/pricing.html | vmodel-new-10usd（已核验 / 覆盖率 100% / 命中 10, 10 USD） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-reducto-free-150usd | https://reducto.ai/pricing | reducto-free-150usd（已核验 / 覆盖率 100% / 命中 150, 150 USD） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-nous-portal-free-models | https://portal.nousresearch.com/ | nous-portal-free-models（已核验 / 覆盖率 100% / 命中 4.5, 3.7） | 锚点平均覆盖率 100%（1 条） |
| quota-review-dec05-qiniu-nemotron-ultra-free | https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq?category=kb | qiniu-nemotron-ultra-free（已核验 / 覆盖率 100% / 命中 550） | 锚点平均覆盖率 100%（1 条） |
| siliconflow-zero-pricing | https://www.siliconflow.cn/pricing | siliconflow-freemodels（已核验 / 覆盖率 100% / 命中 1.5） | 锚点平均覆盖率 100%（1 条） |
| siliconflow-zero-retirement | https://api-docs.siliconflow.cn/docs/release-notes/overview | siliconflow-freemodels（已核验 / 覆盖率 100% / 命中 1.5） | 锚点平均覆盖率 100%（1 条） |
| ark-free-trial-only-mode | https://console.volcengine.com/ark/region%3Acn-beijing/docs/free-tokens-only-mode | deep-volc-free-quota（已核验 / 覆盖率 100% / 命中 50） | 锚点平均覆盖率 100%（1 条） |

## 需人工复核（44 个源）

| 源 | 页面 | 关联条目（状态 / 命中锚点） | 说明 |
| --- | --- | --- | --- |
| tokenhub-newuser | https://cloud.tencent.com/document/product/1823/130053 | tencenthub-signup（待复核 / 覆盖率 29% / 命中 50, 12） | 锚点平均覆盖率仅 29%（规则可能已变） |
| gemini-students | https://gemini.google/students | google-student（待复核 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| anthropic-pricing | https://platform.claude.com/docs/en/about-claude/pricing | anthropic-credits（待复核） | 关联条目没有可用锚点 |
| aihubmix-pricing | https://aihubmix.com/pricing | aihubmix-free（待复核） | 关联条目没有可用锚点 |
| dmxapi-home | https://dmxapi.com/shouye.html | dmxapi-discount（已核验） | 关联条目没有可用锚点 |
| nvidia-build | https://build.nvidia.com | nvidia-nim（待复核） | 关联条目没有可用锚点 |
| xfyun-spark-docs | https://www.xfyun.cn/doc/spark/HTTP%E8%B0%83%E7%94%A8%E6%96%87%E6%A1%A3.html | xinghuo-signup（待复核） | 关联条目没有可用锚点 |
| scnet-activity | https://www.scnet.cn/home/subject/center/index.html | scnet-coupon（已失效 / 覆盖率 50% / 命中 500, 2027.01） | 锚点平均覆盖率仅 50%（规则可能已变） |
| ark-collab | https://docs.volcengine.com/docs/ark/collaboration-reward-program | deep-volc-collab-reward（待复核） | 关联条目没有可用锚点 |
| kilo-gateway-free-policy | https://kilo.ai/docs/gateway/models-and-providers | kilo-gateway-auto-free（待复核） | 关联条目没有可用锚点 |
| llm7-free-policy | https://docs.llm7.io/ | llm7-free-token（待复核） | 关联条目没有可用锚点 |
| hf-inference-credit-policy | https://huggingface.co/docs/inference-providers/pricing | huggingface-inference-free-credits（已失效） | 关联条目没有可用锚点 |
| vercel-gateway-free-policy | https://vercel.com/docs/ai-gateway/pricing | vercel-ai-gateway-free-credits（待复核） | 关联条目没有可用锚点 |
| qiniu-kimi-free-faq | https://developer.qiniu.com/aitokenapi/kb/13462/aitoken-use-faq | qiniu-kimi-k3-free（待复核） | 关联条目没有可用锚点 |
| antigravity-cli-plans | https://antigravity.google/docs/plans | google-antigravity-cli-free（待复核） | 关联条目没有可用锚点 |
| workbuddy-cn-credit-estimates | https://cloud.tencent.com/document/product/1831/134333 | workbuddy-free（待复核 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| minimax-credit-pack-estimates | https://platform.minimaxi.com/subscribe/token-plan | minimax-code-daily-400（已核验 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| monkeycode-nov11-quota | https://monkeycode.docs.baizhi.cloud/node/01a012e5-d949-76db-96d0-b9cf63283026 | monkeycode-daily（已核验 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| opencode-go-terms | https://opencode.ai/docs/console/go/ | opencode-go-deepseek（待复核 / 覆盖率 44% / 命中 10, 5.3, 11, 20） | 锚点平均覆盖率仅 44%（规则可能已变） |
| doubao-campaign-terms | https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/incentive-campaign-rules/f7f2c423-c770-44e7-9be4-bd67a28f074e.html | doubao-daily-quota（待复核 / 覆盖率 0% / 命中 ）；doubao-pro-invite（待复核 / 覆盖率 100% / 命中 30） | 锚点平均覆盖率仅 50%（规则可能已变） |
| serv00-registration-review | https://www.serv00.com/register-account/ | serv00-free-hosting（待复核 / 覆盖率 50% / 命中 100） | 锚点平均覆盖率仅 50%（规则可能已变） |
| serv00-hosting-terms | https://www.serv00.com/terms-of-service/ | serv00-free-hosting（待复核 / 覆盖率 50% / 命中 100） | 锚点平均覆盖率仅 50%（规则可能已变） |
| qoder-efficient-zero-credits | https://docs.qoder.com/events/efficientunlimited | qoder-efficient-zero-credits（待复核） | 关联条目没有可用锚点 |
| quota-review-9ee8e8cdb5 | https://www.minimax.cn/m-plan | deep-minimax-mplan（待复核 / 覆盖率 14% / 命中 30）；minimax-code-daily-400（已核验 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 7%（规则可能已变） |
| nace-drex-official-pricing | https://console.nace.ai/docs/drex/reference/pricing | drex-monthly-5usd（已核验） | 关联条目没有可用锚点 |
| devin-official-pricing | https://devin.ai/pricing | deep-windsurf-devin（已核验） | 关联条目没有可用锚点 |
| sensenova-free-beta | https://www.sensenova.cn/token-plan | sensenova-lite（待复核） | 关联条目没有可用锚点 |
| adp-new-plan-pu-value | https://cloud.tencent.com/document/product/1759/139268 | tencent-adp-15k（已核验 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| freellmapi-readme-review | https://raw.githubusercontent.com/tashfeenahmed/freellmapi/main/README.md | freellmapi-router（待复核） | 关联条目没有可用锚点 |
| terms-b8b3332e58ef | https://docs.mistral.ai/admin/billing-usage/usage-limits | mistral-free（待复核） | 关联条目没有可用锚点 |
| terms-e3fe6a2f00be | https://www.kimi.com/code/docs/kimi-code/membership | deep-kimi-membership（待复核） | 关联条目没有可用锚点 |
| terms-1a386ba36183 | https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work | deep-claude-pro-max（待复核） | 关联条目没有可用锚点 |
| terms-91a87cbc733f | https://www.cerebras.ai/inference | deep-cerebras-free-trial（待复核） | 关联条目没有可用锚点 |
| terms-7614ee811dba | https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview | deep-volc-coding-plan（待复核） | 关联条目没有可用锚点 |
| terms-0042922bca76 | https://marketplace.visualstudio.com/items?itemName=aminer.codegeex | deep-codegeex-free（待复核） | 关联条目没有可用锚点 |
| terms-f61234c4ee64 | https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan | deep-anthropic-code-limits-r4（待复核） | 关联条目没有可用锚点 |
| terms-d38148a9e35d | https://help.aliyun.com/zh/lingma/qoder-cn-update-log | deep-lingma-qoder-merge-r7（待复核） | 关联条目没有可用锚点 |
| terms-698d61a536ce | https://cline.bot/pricing | cline-free-tier（待复核） | 关联条目没有可用锚点 |
| terms-df3a4348f9a8 | https://autoclaw.zhipuai.cn/blog/news/autoclaw-invite-code-guide/ | autoclaw-invite-fission（待复核 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| terms-995624e07852 | https://zcode.z.ai/cn/docs/welcome | zcode-idle-tasks（待复核） | 关联条目没有可用锚点 |
| terms-2e4ddb13448d | https://www.experientiallabs.ai/pricing | experiential-core-free（待复核 / 覆盖率 50% / 命中 100） | 锚点平均覆盖率仅 50%（规则可能已变） |
| openai-sharing-token-groups | https://help.openai.com/en/articles/10306912-sharing-feedback-evaluation-and-fine-tuning-data-and-api-inputs-and-outputs-with-openai | openai-api-data-sharing-tokens（已核验） | 关联条目没有可用锚点 |
| quota-review-dec05-minimax-code-daily-400 | https://code.minimax.cn/features/ai-game-builder | minimax-code-daily-400（已核验 / 覆盖率 0% / 命中 ） | 锚点平均覆盖率仅 0%（规则可能已变） |
| quota-review-dec05-deep-sensenova-xiaohuanxiong | https://doc.xiaohuanxiong.com/zh-hans/saas-user/user_manual/office_app/points_rules.html | deep-sensenova-xiaohuanxiong（已核验 / 覆盖率 50% / 命中 3000, 300 credits） | 锚点平均覆盖率仅 50%（规则可能已变） |

## JS 空壳页（10 个源）

| 源 | 页面 | 关联条目（状态 / 命中锚点） | 说明 |
| --- | --- | --- | --- |
| gemini-pricing | https://ai.google.dev/gemini-api/docs/pricing |  | 正文仅 60 字（JS 空壳，规则不在静态 HTML 里） |
| lightning-studio-free-policy | https://studio.lightning.ai/pricing/ |  | 正文仅 67 字（JS 空壳，规则不在静态 HTML 里） |
| intern-inkstone-models | https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=1 |  | 正文仅 21 字（JS 空壳，规则不在静态 HTML 里） |
| intern-inkstone-pricing | https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=3&dockey=04-model-limits-and-pricing.md |  | 正文仅 21 字（JS 空壳，规则不在静态 HTML 里） |
| doubao-current-campaign | https://www.doubao.com/pc/agent-explore?enter_method=fixed_entry |  | 正文仅 2 字（JS 空壳，规则不在静态 HTML 里） |
| doubao-original-trial | https://www.doubao.com/pc/desktop-fission/pro-trial/invited?inviteCode=72Se9znu18 |  | 正文仅 2 字（JS 空壳，规则不在静态 HTML 里） |
| electronhub-free-policy | https://www.electronhub.ai/pricing |  | 正文仅 183 字（JS 空壳，规则不在静态 HTML 里） |
| quota-review-01a1cbcb87 | https://catpaw.meituan.com/ |  | 正文仅 24 字（JS 空壳，规则不在静态 HTML 里） |
| tokenrouter-ds41free-model | https://www.tokenrouter.com/models/deepseek/deepseek-v4.1-flash-1017-free |  | 正文仅 66 字（JS 空壳，规则不在静态 HTML 里） |
| quota-review-dec05-somark-oxr-free-api | https://somark.cn/oxr |  | 正文仅 26 字（JS 空壳，规则不在静态 HTML 里） |

## 抓取失败（1 个源）

| 源 | 页面 | 关联条目（状态 / 命中锚点） | 说明 |
| --- | --- | --- | --- |
| quota-review-dec05-runway-free-125 | https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details | runway-free-125（已核验） | HTTP 403 |

