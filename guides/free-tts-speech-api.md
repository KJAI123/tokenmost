<!-- desc: Verified free TTS and speech APIs: Rime $50 monthly with no card, ElevenLabs 10k credits, Bailian speech buckets, SiliconFlow zero-price SenseVoice, plus DeepSeek's 50% discount anchor — each with a verification date. -->
# Free TTS & Speech APIs: Verified Free Tiers (December 2026)

Voice is the modality where free tiers are surprisingly generous — some providers hand out $50 of monthly usage without asking for a card. The catch is that every voice platform measures "free" differently: monthly credits, character quotas, or zero-price models. Here are the verified options as of December 2026, each with its verification date.

## Monthly credit tiers

Rime's free tier includes **$50 of voice usage per month, no credit card required** (verified 2026-12-05). That is the largest no-card monthly voice allowance we have verified this quarter — enough to prototype a full voice agent before paying anything.

ElevenLabs' free tier includes **10,000 credits per month** for voice generation and related features (verified 2026-12-09). TTS costs 1 credit per character, so that is roughly 10,000 characters (~10 minutes) per month. ElevenLabs remains the quality benchmark for English TTS; the free tier is enough to evaluate voices, it is non-commercial only, and voice cloning is not included.

## Character and hour quotas

Alibaba Cloud Bailian's new-user allowance covers speech in three separate buckets: **36,000 seconds (10 hours) of ASR, 10,000 characters of TTS, and a long-term 30,000 characters/month on the legacy Sambert TTS** (verified 2026-10-27). The Sambert line is the only truly recurring piece — the ASR and TTS buckets are one-time grants, so budget them for a pilot rather than steady-state use.

## Zero-price models

SiliconFlow's price table keeps **SenseVoiceSmall at ¥0** for speech-to-text (verified 2026-12-05), alongside zero-price embedding and OCR models. Zero-price here means rate-limited per account and model, but there is no quota clock to race.

## A discount anchor to keep expectations honest

DeepSeek's speech API is running a limited-time **50% discount: TTS at ¥1.50 per 10,000 billable characters and ASR at ¥0.39 per hour of audio** (verified 2026-12-07). It is not free, but it is a useful anchor: if a platform's paid rate is far above this level, its "free tier" is usually a token gesture rather than usable capacity.

## The recurring caveat

Free voice tiers shrink without notice — Rime itself ran a limited-free STT window that ended on November 19 (verified 2026-11-16, now expired). Re-verify whichever entry you pick against the provider's own pricing page before building anything permanent.

The full verified list — chat, voice, embeddings, OCR — is maintained daily with source links and verification dates on [TokenMost](https://tokenmost.com/en.html).
