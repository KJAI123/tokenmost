
---

## 主会话追加（12:2x）：CCode 用量积分折扣入库 + Manus 置顶

老板 12-08 令：「manus的折扣链接置顶一下，然后就是ccode的折扣信息收录一下」。

### CCode 折扣（新记录 ccode-usage-credits-discount，type=paid_discount）

依据 https://ccode.si/pricing （2026-12-08 curl 直取，93KB，未登录未购买），页面原文：

- 首屏：`Usage credits: 80% off GPT, 50% off Claude`
- 用量积分区：`80% off GPT` `And 50% off Claude. Pay as you go on top of Starter or Pro.`
- `Buy usage credits / Usage credit prices / $10 of usage credits：GPT $50 · Claude $20 · Other models $10`
- 限购：`$5–$1k at a time` · `$50 a week` · `Kept after your plan`
- 套餐外倍率行：`Claude Up to $35 a month · Pro`；`DeepSeek at peak 2× · Mon–Fri 09:00–12:00 and 14:00–18:00 Beijing time · Free Starter Pro`；`Kimi K3.1 Pro 3× · Growing demand · Free`
- 升级保留：`Free plan after upgrading Kept, with its own limits · Starter Pro`

记录口径：中文「牌价 2 折/5 折」对英文「80% off/50% off」，用具体数字（$10 抵 $50/$20）避免折数歧义；DeepSeek 2× 仅限所注时段，Kimi 3× 页面未限定时段（官方注记「需求增长」），照页面原文记录。

### Manus 置顶（首页「置顶优惠与邀请链接」）

- 机制：首页 `assets/workbench.js` 的 `pinnedInvites()` 按 `pinned_invite_rank` 升序渲染；原实现只放行 `type=coupon` 或 `invite_bonus`，Manus（free_tier、via=invite）进不来。
- 改动：①放宽准入为「任何带 `pinned_invite_rank>0` 的已发布、https、active 条目」（标签逻辑不变：via=invite 仍显示「邀请链接」，出口保持 `nofollow sponsored`）；②`manus-free-credits` 加 `pinned_invite_rank: 1`；③排名顺移保住测试锁定的编辑意图（`tools/test_claim_window.js` 断言小浣熊在 autoclaw 之前）：小浣熊 1→2、autoclaw 2→3；④index.html / en.html 的 workbench.js 版本参数 20261201-sensetime-pin → 20261208-manus-pin。
- 闸门：`ELECTRON_RUN_AS_NODE ZCode tools/test_token_math.js`（含 claim-window 子测试）通过；`ZCode --check assets/workbench.js` 通过；source_audit --against HEAD 无丢失信源。
