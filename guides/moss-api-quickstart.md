<!-- desc: Set up the MOSS API with the OpenAI SDK, check Nex-N2.6 chat prices, and find the vision endpoints currently listed as zero-credit beta. -->
# MOSS API Quickstart: Base URL, Nex-N2.6 Pricing, and Free Vision Beta

MOSS uses `https://api.mosi.cn/v1` as the base URL for OpenAI-compatible chat. The quickstart uses `nex-n2.6`, a metered model that accepts text, images and video and returns text. Two separate vision endpoints are listed at zero credits during beta. TokenMost checked the provider’s public documentation on 8 December 2026.

## Set up Nex-N2.6 chat

1. Sign into the MOSS console and create an API key. Store it in an environment variable such as `MOSS_API_KEY`.
2. Set the OpenAI SDK base URL to `https://api.mosi.cn/v1`. Set the model to `nex-n2.6` and call the SDK’s chat completions method (`POST /v1/chat/completions`).
3. Check charges before sending requests. Per million tokens, the official rates are **¥0.48 uncached input**, **¥0.138 cached input**, and **¥1.68 output**.

[English quickstart](https://platform.moss.cn/en/docs/getting-started/quickstart/) · [Model catalogue and pricing](https://platform.moss.cn/en/docs/models)

## Which MOSS APIs are free?

The model catalogue marks **MOSS-VL-1.0** and **MOSS-VL-Realtime-1.0** at zero credits during beta. Use `POST /v1/responses` for an image or video with a text instruction, or connect to `/v1/realtime` over WebSocket for realtime vision. Both require a key. The public catalogue gives no fixed allowance or end date, and account eligibility by country remains unverified.

[API reference](https://platform.moss.cn/en/docs/reference/) · [MOSS offers on TokenMost](https://tokenmost.com/platform/moss-api.html#deal-moss-api-vision-beta)
