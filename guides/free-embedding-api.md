<!-- desc: Verified free embedding and rerank options for RAG: SiliconFlow zero-price BGE models, IBM watsonx and Vercel monthly quotas, Cohere trial keys — plus why OpenCode's free chat list is not free embeddings — each with a verification date. -->
# Free Embedding APIs for RAG: Verified Zero-Cost Options (December 2026)

Building a RAG pipeline or a site-search feature means calling embedding and rerank models on every single request. Each call is cheap, but the volume makes it a stubborn line item — and unlike chat models, this is exactly the category where providers keep genuine zero-cost options open. The list below sorts the current options into four shapes, each with its verification date.

## 1. Long-term zero-price models

SiliconFlow lists a full row of ¥0 models on its price page (verified 2026-12-05): BGE embedding and rerank — the two workhorses of a RAG stack — plus Hunyuan-MT-7B for translation, PaddleOCR-VL-1.5 for document parsing, SenseVoiceSmall for speech-to-text, and Kolors for image generation. The official rule: pick the exact model currently marked free on the price table, and expect rate limits at both the model and account level. Zero price is not zero limit.

## 2. A boundary check: OpenCode's free list is chat models, not embeddings

OpenCode Console keeps a limited-time free roster of chat and decision models (rules re-checked 2026-12-10) — but it is not an embedding list. The official docs are explicit: embedding models are pay-as-you-go ("Embedding models charge for input tokens only"), they "never appear in /models, and the free tier doesn't include them", and the paid Go subscription "includes some of them" — with embedding prices published per 1M tokens on the same page. The roster itself drifts weekly (Flint 1.1 Free replaced Flint 40B and Muse Ember 1.1 Free appeared within two days of our December 10 check; SiliconFlow's Xing4.0-29B went offline December 4, verified 2026-12-05) — so treat the [official pricing page](https://opencode.ai/docs/console/models/#pricing) as the only current list and link it instead of hardcoding IDs.

## 3. Monthly quota tiers

IBM watsonx Lite includes 300,000 foundation-model inference tokens per month, capped at two requests per second (verified 2026-11-23). Vercel AI Gateway gives every team a monthly allowance of free inference credits covering Free Tier models only — no BYOK, over-limit returns 429, and if you hit customer_verification_required, the team must add a valid payment method before the free quota resumes (verified 2026-11-24; the official page stopped publishing the dollar amount, so treat the console figure as authoritative). Cohere trial keys allow up to 1,000 API calls per month, evaluation use only (verified 2026-11-25) — not production-grade, but enough to benchmark embedding options.

## 4. Rate-limited prototyping tiers

NVIDIA API Catalog offers free prototype inference with no fixed monthly token grant — throughput is account- and model-limited; one account measured about 40 requests per minute (verified 2026-11-21). Fine for development, not something you can convert into a guaranteed monthly volume.

## One cautionary tale

Together AI's free trial credits are gone: the official docs now say "no free trials" with a $5 minimum top-up, and previously free models return "out of credits" (verified 2026-10-27). Free tiers shrink. Whatever you pick here, re-verify weekly — that habit is the whole point of a verification date.

Current chat-model free tiers and the full verified list live on [TokenMost](https://tokenmost.com/en.html), updated daily with source links and verification dates.
