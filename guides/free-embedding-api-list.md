<!-- desc: 免费 embedding API 清单：硅基流动 BGE 向量/重排长期零价、IBM watsonx/Vercel/Cohere 月度额度、NVIDIA 按限流原型——四种「免费」形态逐条带核实日期，附 OpenCode 限免清单（聊天向）的适用边界。 -->
# 免费 embedding 模型 API 有哪些？RAG 向量与重排的白嫖清单（每条带核实日期）

做 RAG、做站内搜索，embedding 和 rerank 是每次请求都要调的基础件——单次便宜、架不住量大，长期累积下来是账单里最顽固的一块。好消息是这类「基础件」恰好是免费层最丰富的品类：向量、重排、文档解析、语音转写，都有平台长期挂零价。坏消息是「免费」的形态五花八门：有长期零价的型号、有按月给量的试用档、有纯按限流的原型通道，还有说撤就撤的限时清单。这篇按四种形态盘一遍，每条都标核实日期，最后给一个复查纪律。

## 一、长期零价层：直接标 ¥0 的型号

硅基流动的价表里有一整排零价模型（12-05 核验）：BGE 系的向量与重排是 RAG 场景的核心——embedding 负责把文本变向量，rerank 负责召回后的精排，两步都能白嫖；此外 Hunyuan-MT-7B（翻译）、PaddleOCR-VL-1.5（文档解析）、SenseVoiceSmall（语音转写）、Kolors（生图）也在零价清单。规则页口径：按官方价表选择当前标为免费的精确型号，资源和额度按模型及账户限流。注意「零价」不等于「无限」——限流在模型和账户两个维度都存在，压并发前先看价表脚注。

## 二、限时免费清单的边界：OpenCode 限免是聊天，不是向量

OpenCode Console 的限时免费名单（12-10 复核）是一批**聊天与决策模型**，不是 embedding——官方文档原话：embedding 按量计费（「Embedding models charge for input tokens only」）、它们「never appear in /models, and the free tier doesn't include them」、付费 Go 套餐「includes some of them」。现值名单不硬编码，直接看[官方价格表](https://opencode.ai/docs/console/models/#pricing)：两天内 Flint 40B 已被 Flint 1.1 Free 替换、新增 Muse Ember 1.1 Free（12-10 复核），硅基流动的 Xing4.0-29B 也是 12-04 下线先例（12-05 核验）。这类清单的正确用法是「用到就查一遍官方文档的 Free 模型 ID」，别把型号写死进配置。

## 三、按月给量层：月度额度制

IBM watsonx Lite 免费档给基础模型推理每月 30 万 Token，限 2 次推理请求/秒，工具算力和文档额度另计（11-23 核验）。Vercel AI Gateway 每个 Vercel 团队的免费档每月含一定量推理额度，仅限 Free Tier 模型、按模型限流、超限返回 429；两个坑写在规则里：免费档不支持 BYOK（自带 Key 不行），以及出现 customer_verification_required 时团队必须添加有效支付方式才能继续用免费额度（11-24 口径；官方页 12-08 起不再标注 $5 的具体数额，额度以控制台实测为准）。Cohere 试用密钥每月最多 1,000 次 API 调用，仅用于评估 Key，分钟限速按模型和端点区分（11-25 口径）——1,000 次做生产不够，做向量方案的评估对比刚好。

## 四、纯限流层：无固定量、按账号速率

NVIDIA API Catalog 走免费原型推理路线：无固定 Token/月赠额，按账号速率限流，本轮账号实测最高 40 请求/分钟，实际按模型和账号限制（11-21 口径）。这类通道的正确预期是「原型与开发可用、生产别指望」，不能按 RPM 推算保证月量——官方规则原话就是这么写的。

## 五、负例与复查纪律

免费层会收缩：Together AI 官方文档口径已是 no free trials、最低 $5 起充，此前免费模型报 out of credits（10-27 核验）——曾经的大额试用平台，现在只按量计费。把三条纪律带走：①零价清单按周复查，型号下架先例（Xing4.0-29B）已出现；②「免费」分四种形态（长期零价/限时清单/按月给量/纯限流），选型时先对形态再对额度；③凡是「要绑卡才能解锁免费」的入口，默认按 Vercel 那条规则页读一遍再决定。

向量与重排只是 RAG 的基础件，对话与生成层的免费额度清单见站内持续更新的[免费 AI API 汇总页](https://tokenmost.com/free-ai-api.html)；硅基流动零价清单的实时状态在[硅基流动平台页](https://tokenmost.com/platform/%E7%A1%85%E5%9F%BA%E6%B5%81%E5%8A%A8.html)；OpenCode 限时免费型号的现行列表在 [OpenCode 平台页](https://tokenmost.com/platform/opencode.html)。
