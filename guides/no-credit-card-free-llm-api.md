<!-- desc: Five verified free LLM APIs that need no credit card: BlockRun, cheapllm.shop, CCode Free, Rime and Telnyx, with a comparison table and FAQ. -->
<!-- faq: Is there a free LLM API without a credit card? ::: Yes — every entry in this guide was verified with no card required: BlockRun needs no signup at all, cheapllm.shop issues a key at signup without a card, CCode Free logs in with GitHub, and Rime's $50 monthly voice allowance plus Telnyx's $25 Pretrial credit both state no card required. Each entry carries its verification date. ||| Do I still need an API key? ::: Depends on the provider. BlockRun works from the browser with no key at all; cheapllm.shop issues a free key at signup; CCode Free logs in with GitHub; Rime and Telnyx issue keys after registration. None of the five requires a payment card. ||| Which free LLM APIs work without sign-up? ::: BlockRun — its live directory serves nine free models straight from the browser with no registration, no key and no wallet, rate-limited per IP. ||| What happens when the free quota runs out? ::: It depends on the provider. cheapllm.shop metered use bills at $0.06 input / $0.50 output per million tokens (December 9 pricing); CCode Free stops until the next window refills — $2 per 5 hours, $5 per week and $10 per month are three windows over one $10 pool; Rime's allowance renews monthly and does not roll over; BlockRun free models stay rate-limited per IP. Check the overage behavior before relying on any free tier. -->
# Free LLM API Without a Credit Card: 5 Verified Entry Points

Most "free AI API" pages end with the same catch: add a card, start a trial, remember to cancel. The five entry points below are different — none of them asks for a payment method. Everything here was re-checked against the providers' own pages between 7 and 10 December 2026, and each item carries its verification date. A comparison table and a short FAQ sit at the bottom.

## The list at a glance

| Provider | Free shape | Card required | API key | Verified |
| --- | --- | --- | --- | --- |
| BlockRun | 9 free models, browser-only | No | No | 2026-12-07 |
| cheapllm.shop | 25,000 in + 2,000 out tokens/hour, plus a free Qwen model with no hourly cap | No | Yes, free at signup | 2026-12-12 |
| CCode Free | $10 shared credits/month, 7 models | No | Yes, via GitHub login | 2026-12-07 |
| Rime | $50 voice usage/month | No | Yes | 2026-12-09 |
| Telnyx Pretrial | $25 one-time AI trial credit | No | Yes | 2026-12-05 |

## 1. BlockRun — nine free models, no key, no wallet

BlockRun keeps a live directory of nine free models that you can call straight from the browser. No registration, no API key, no wallet. The trade-offs: free models are rate-limited per IP, congestion or upstream degradation affects availability, and the live free list does not include DeepSeek right now. (Verified 2026-12-07.)

Good for: quick questions, comparing model behavior, one-off tasks where signup friction matters more than throughput.

## 2. cheapllm.shop free tier — DeepSeek V4.1 Flash, key without a card

cheapllm.shop issues an API key at signup with no card required. Its Beta has ended: free accounts get 25,000 input and 2,000 output tokens per hour on DeepSeek V4.1 Flash 1017 (the docs cut the output cap from 5,000 on December 12), and a second model, qwen4-35b-a3b, is free with no hourly limit and does not draw on that allowance. The docs promise a permanent floor of at least 5,000 input + 1,000 output tokens per rolling hour. Free requests are for your own use only — no reselling and no shared proxy. Paid overage is metered at the rates that took effect 9 December 2026 — $0.06 input, $0.011 cached input and $0.50 output per million tokens ($0.05 / $0.009 / $0.42 applied 8 December and earlier) — while the rolling-hour free floor above stays in place. Details: [official docs](https://cheapllm.shop/docs) · [TokenMost's verified deal page](../platform/cheapllm.shop.html). (Verified 2026-12-07; allowance re-checked against the official docs 2026-12-12; prices re-checked 2026-12-09.)

Good for: light personal scripts that need a DeepSeek-class model and can live within an hourly allowance.

## 3. CCode Free — $10 per month across 7 models, GitHub login

CCode Free gives each account a shared $10 monthly allowance spanning 7 models, unlocked by GitHub login without a card. Read the quota fine print: the $2 per 5 hours, $5 per week and $10 per month figures are three windows over the same pool, not three separate budgets — whichever window empties first stops the service until it refills. Actual consumption depends on the model in use and cache hit rate. (Verified 2026-12-07.)

Good for: steady daily coding or chat usage where the monthly allowance matters more than burst speed.

## 4. Rime — $50 of voice usage every month, no card

Rime's free plan gives **$50 of usage every month** across Prism, Mist v3, Coda v2 and Rime STT, with no card required; the allowance renews monthly and does not roll over (re-verified 2026-12-09). It is the largest no-card monthly voice allowance we have verified — enough to prototype a full voice agent. Note the separate STT free-promotion window ended on November 19; the $50 monthly plan tier is the current standing offer.

Good for: voice agents and speech prototypes that need real monthly capacity.

## 5. Telnyx Pretrial — $25 one-time AI trial credit

Telnyx's Pretrial flow grants a **one-time $25 AI trial credit** once the account qualifies (verified 2026-12-05). The credit covers Telnyx's supported AI products; upgrading to a full account replaces it with a $5 all-product credit instead of stacking. One-time by design — treat it as an evaluation budget.

Good for: benchmarking a paid platform's inference and voice stack before committing.

## How to pick

- Need zero setup right now: BlockRun, and accept IP-based rate limits.
- Need an API key for a script, card-free: the cheapllm.shop free tier, and watch the hourly input and output limits.
- Need a predictable monthly budget across several models: CCode Free, and watch the 5-hour window before the monthly one.
- Building voice agents: Rime's $50/month is the largest standing no-card allowance we have verified.
- Evaluating a paid platform's stack: Telnyx Pretrial's one-time $25.

## FAQ

**Is there a free LLM API without a credit card?**
Yes — every entry in this guide was verified with no card required: BlockRun needs no signup at all, cheapllm.shop issues a key at signup without a card, CCode Free logs in with GitHub, and Rime's $50 monthly voice allowance plus Telnyx's $25 Pretrial credit both state no card required. Each entry carries its verification date.

**Do I still need an API key?**
Depends on the provider. BlockRun works from the browser with no key at all; cheapllm.shop issues a free key at signup; CCode Free logs in with GitHub; Rime and Telnyx issue keys after registration. None of the five requires a payment card.

**Which free LLM APIs work without sign-up?**
BlockRun — its live directory serves nine free models straight from the browser with no registration, no key and no wallet, rate-limited per IP.

**What happens when the free quota runs out?**
It depends on the provider. cheapllm.shop metered use bills at $0.06 input / $0.50 output per million tokens (December 9 pricing); CCode Free stops until the next window refills — $2 per 5 hours, $5 per week and $10 per month are three windows over one $10 pool; Rime's allowance renews monthly and does not roll over; BlockRun free models stay rate-limited per IP. Check the overage behavior before relying on any free tier.

Two habits keep these "free" claims honest. First, check the verification date — tier rules on these platforms change weekly, and a deal verified three weeks ago may already be gone. Second, read the overage behavior before relying on any free tier: some providers reject requests when the allowance runs out, others bill quietly; the difference is a free safety fuse versus a surprise invoice.

TokenMost maintains a continuously verified ledger of free AI token offers from official platforms, aggregators and resellers — each entry with a source link and a verification date, expired items delisted automatically: [tokenmost.com/en.html](https://tokenmost.com/en.html).
