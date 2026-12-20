#!/usr/bin/env python3
"""tokenmost 数据校验 + rss.xml 同步生成。用法：python3 tools/check.py"""
import json, sys, datetime, html, re, hashlib
from pathlib import Path
from source_audit import evidence_errors, registry_errors

ROOT = Path(__file__).resolve().parent.parent
LAYERS = {"official_cn": "大模型官方（国内）", "agent": "Agent 平台", "compute": "算力平台",
          "reseller": "Token 中间商", "official_global": "大模型官方（海外）", "intel_source": "情报源",
          "maas": "MaaS 平台（云上托管）", "freecloud": "云服务器羊毛"}
TYPES = {"paid_discount": "付费折扣", "signup_bonus": "注册赠送", "free_tier": "长期免费", "coupon": "折扣码",
         "student": "学生通道", "limited_promo": "限时活动", "price_low": "长期低价",
         "free_model": "免费模型", "pricing_plan": "套餐订阅", "recurring_promo": "长期活动",
         "warning": "避雷", "tool_integration": "工具接入", "invite_bonus": "邀请奖励",
         "subscription_bonus": "订阅赠送", "info": "情报"}

deals = json.loads((ROOT / "deals.json").read_text())
sites = json.loads((ROOT / "sites.json").read_text())
prices = json.loads((ROOT / "prices.json").read_text())
errors, warns = list(evidence_errors(deals)), []
for name in ("tools/sources.json", "tools/harvest_sources.json"):
    errors.extend(registry_errors(json.loads((ROOT / name).read_text())["sources"], name))

# Successful HTTP/image decoding is not enough: cached letter tiles are not logos.
logos = json.loads((ROOT / "assets/logos.json").read_text())
logo_sources = json.loads((ROOT / "assets/logo-sources.json").read_text())
rejected = {row["sha256"] for row in logo_sources.get("rejected_placeholders", [])}
for asset in set(logos.values()):
    if not re.fullmatch(r"assets/logos/[\w.-]+\.(png|svg|ico|webp)", asset):
        errors.append(f"Logo 路径非法: {asset}")
    elif not (ROOT / asset).is_file():
        errors.append(f"Logo 文件缺失: {asset}")
    elif hashlib.sha256((ROOT / asset).read_bytes()).hexdigest() in rejected:
        errors.append(f"Logo 不可使用已识别的灰底字母占位图: {asset}")

# --- deals 校验 ---
ids = [d["id"] for d in deals]
if len(ids) != len(set(ids)):
    errors.append("deal id 重复: " + str([i for i in ids if ids.count(i) > 1]))
all_sites = [s for g in sites for s in g["sites"]]
site_first = {s["name"].split()[0]: s for s in all_sites}
for d in deals:
    for k in ("id", "provider", "category", "type", "value", "url", "verify_status", "verified_at", "difficulty", "published"):
        if k not in d:
            errors.append(f"{d.get('id','?')} 缺字段 {k}")
    if d.get("category") not in LAYERS: errors.append(f"{d['id']} category 非法: {d['category']}")
    # type/via 为自由标识符（主管产线可扩展），只校验格式
    if not re.match(r"^[a-z_]{2,30}$", str(d.get("type", ""))): errors.append(f"{d['id']} type 格式非法: {d['type']}")
    if d.get("via") and not re.match(r"^[a-z_]{2,30}$", str(d["via"])): errors.append(f"{d['id']} via 格式非法: {d['via']}")
    if d.get("api_via") and str(d["api_via"]) not in ("api","client_only","agent_tool","gateway","unknown"):
        errors.append(f"{d['id']} api_via 非法: {d['api_via']} (允许: api/client_only/agent_tool/gateway/unknown)")
    if not re.match(r"^https?://", d.get("url", "")): errors.append(f"{d['id']} url 非 http(s): {d['url']}")
    if "cadence" in d and d["cadence"] not in ("daily", "monthly"):
        errors.append(f"{d['id']} cadence 非法: {d['cadence']}")
    if d.get("coupon") and not d.get("published", True) and not d.get("placeholder"):
        warns.append(f"{d['id']} 有 coupon 且未发布但无 placeholder 标记")
    for k in ("tokens_wan", "cny", "usd", "daily_wan", "daily_calls", "eq_wan"):
        if k in d and (not isinstance(d[k], (int, float)) or d[k] < 0):
            errors.append(f"{d['id']} 收益字段 {k} 非法: {d[k]}")
    if ("daily_wan" in d or "daily_calls" in d) and not d.get("daily_note"):
        warns.append(f"{d['id']} 有日均预估但缺 daily_note 估算口径")
    if "eq_wan" in d and not d.get("eq_note"):
        warns.append(f"{d['id']} 有等效折算但缺 eq_note 依据")
    if "token_quota" in d:
        if not isinstance(d["token_quota"], list):
            errors.append(f"{d['id']} token_quota 必须为数组")
            continue
        for quota in d["token_quota"]:
            if not isinstance(quota, dict):
                errors.append(f"{d['id']} token_quota 项必须为对象")
                continue
            if not isinstance(quota.get("amount"), (int, float)) or quota["amount"] <= 0:
                errors.append(f"{d['id']} 原始额度 amount 必须为正数")
            if quota.get("unit") not in ("tokens", "CNY", "USD", "credits", "points", "requests", "hours", "neurons", "PU"):
                errors.append(f"{d['id']} 额度 unit 非法")
            if quota.get("period") not in ("once", "daily", "monthly", "weekly"):
                errors.append(f"{d['id']} 额度 period 非法")
            if "starts_after_days" in quota and (not isinstance(quota["starts_after_days"], (int, float)) or quota["starts_after_days"] < 0):
                errors.append(f"{d['id']} 延迟发放天数非法")
            for field in ("tokens_per_unit", "equivalent_factor"):
                if field in quota and (not isinstance(quota[field], (int, float)) or quota[field] <= 0):
                    errors.append(f"{d['id']} {field} 必须为正数")
            if "flash_equivalent" in quota and (quota["flash_equivalent"] != 3 or quota.get("unit") != "tokens"
                    or quota.get("convert") is False or not quota.get("model")
                    or "flash" in str(quota["model"]).casefold()
                    or not str(quota.get("flash_equivalent_source", "")).startswith("https://")):
                errors.append(f"{d['id']} 旗舰 3× 等效缺少具名非 Flash Token 额度或来源")
            if quota.get("tokens_per_unit") and not d.get("sources"):
                errors.append(f"{d['id']} 积分折算缺少证据来源")
        if not d.get("quota_reviewed_at"):
            errors.append(f"{d['id']} 缺额度复核日期 quota_reviewed_at")
    if "quota_estimates" in d and (not isinstance(d["quota_estimates"], list) or not d["quota_estimates"]):
        errors.append(f"{d['id']} quota_estimates 必须为非空数组")
    if "daily_estimate" in d and "quota_estimates" in d:
        errors.append(f"{d['id']} 新旧估计字段不可同时设置")
    for estimate in d.get("quota_estimates", [d["daily_estimate"]] if "daily_estimate" in d else []):
        method = estimate.get("method")
        rows = d.get("token_quota", [])
        index = estimate.get("quota_index")
        if not isinstance(index, int) or index < 0 or index >= len(rows) or ("daily_estimate" in d and rows[index].get("period") != "daily"):
            errors.append(f"{d['id']} 估算必须引用有效的原始额度；旧 daily_estimate 仅可引用日额")
        if method not in ("requests", "credit_value", "neurons", "scenario", "model_examples", "model_rates", "model_budget"):
            errors.append(f"{d['id']} 日估算 method 非法")
        if not all(estimate.get(k) for k in ("note", "note_en", "reviewed_at")):
            errors.append(f"{d['id']} 日估算缺假设说明/英文/日期")
        if isinstance(index, int) and 0 <= index < len(rows):
            expected_units = {"requests":("requests",), "credit_value":("credits", "points", "PU"), "neurons":("neurons",), "scenario":("credits", "points", "PU"), "model_examples":("credits", "USD", "CNY"), "model_rates":("credits",), "model_budget":("USD", "CNY")}
            if rows[index].get("unit") not in expected_units.get(method, ()) or rows[index].get("tokens_per_unit"):
                errors.append(f"{d['id']} 日估算方法与原始单位不匹配，或重复估算已有公式额度")
            if (method == "model_budget" or method == "model_examples" and rows[index].get("unit") in ("USD", "CNY")) and rows[index].get("convert") is not False:
                errors.append(f"{d['id']} 模型余额情景必须禁用同笔金额的固定购买力换算")
        if method in ("model_rates", "model_budget"):
            try:
                factors = []
                for key in ("low", "typical", "high"):
                    model = estimate["models"][key]
                    assert model["name"]
                    if method == "model_rates":
                        assert model["input"] > 0 and model["output"] > 0
                        factors.append(1000/(model["input"]*.75+model["output"]*.25))
                    else:
                        assert model["price"] > 0 and estimate["token_scope"] == "input"
                        factors.append(1e6/model["price"])
                assert factors == sorted(factors) and estimate["source_url"]
            except (KeyError, TypeError, AssertionError):
                errors.append(f"{d['id']} 模型价格情景缺少有效数值、范围顺序或官方来源")
        if method in ("scenario", "requests") and (not isinstance(estimate.get("scale", 1), (int, float)) or estimate.get("scale", 1) <= 0):
            errors.append(f"{d['id']} 情景倍率 scale 非法")
        if method == "credit_value":
            values = estimate.get("unit_value", {})
            try:
                if not 0 < values["low"] <= values["typical"] <= values["high"]:
                    raise ValueError()
            except (KeyError, TypeError, ValueError):
                errors.append(f"{d['id']} 积分售价估值区间非法")
            if estimate.get("currency") not in ("USD", "CNY") or not estimate.get("source_url"):
                errors.append(f"{d['id']} 积分售价估算缺币种/公开价格来源")
        if method == "neurons":
            try:
                models = estimate["models"]
                for key in ("low", "typical", "high"):
                    if models[key]["input"] <= 0 or models[key]["output"] <= 0:
                        raise ValueError()
            except (KeyError, TypeError, ValueError):
                errors.append(f"{d['id']} Neurons 模型计费依据非法")
            if not estimate.get("source_url"):
                errors.append(f"{d['id']} Neurons 估算缺官方价格来源")
        if method == "model_examples":
            try:
                factors = []
                for key in ("low", "typical", "high"):
                    model = estimate["models"][key]
                    assert model["credits"] > 0 and model["input_tokens"] > 0 and model["output_tokens"] > 0 and model["name"]
                    factors.append((model["input_tokens"]+model["output_tokens"])/model["credits"])
                assert factors == sorted(factors) and estimate["source_url"]
            except (KeyError, TypeError, AssertionError):
                errors.append(f"{d['id']} 模型计价示例缺少有效数值、顺序或官方来源")
    if "featured_until" in d:
        offer = d.get("subscription_offer", {})
        try:
            datetime.date.fromisoformat(d["featured_until"])
            assert d.get("type") == "pricing_plan" and d.get("quota_paid") is True
            assert offer["currency"] == "USD" and offer["price"] > 0
            multiplier = offer.get("usage_multiplier", [])
            assert (offer.get("monthly_usage_limit", 0) > 0
                    or (len(multiplier) == 2 and all(isinstance(n, (int, float)) and n > 0 for n in multiplier)
                        and multiplier[1] >= multiplier[0]))
            if offer.get("limit_until"):
                datetime.date.fromisoformat(offer["limit_until"])
                assert offer["limit_until"] <= d["featured_until"]
            if offer.get("intro_price"):
                assert 0 < offer["intro_price"] <= offer["price"]
            if "featured_rank" in d:
                assert isinstance(d["featured_rank"], int) and d["featured_rank"] > 0
            assert offer["model"] and d.get("sources")
        except (KeyError, ValueError, TypeError, AssertionError):
            errors.append(f"{d['id']} 补贴推荐缺少有效截止日、订阅门槛或模型用量上限")
    first = d["provider"].split()[0]
    if d["provider"].split()[0] not in site_first:
        warns.append(f"{d['id']} provider「{d['provider']}」无对应导航站点（无 ⚡接入 按钮）")

# --- sites 校验 ---
for g in sites:
    if g["layer"] not in LAYERS: errors.append(f"sites layer 非法: {g['layer']}")
for s in all_sites:
    if not re.match(r"^https?://", s["url"]): errors.append(f"site {s['name']} url 非法")
    api = s.get("api")
    if api:
        for k in ("base_url", "model", "env"):
            if not api.get(k): errors.append(f"site {s['name']} api 缺 {k}")
        if not re.match(r"^https?://", api["base_url"]): errors.append(f"site {s['name']} api.base_url 非法")

# --- prices 校验 ---
for p in prices:
    if p["currency"] not in ("CNY", "USD"): errors.append(f"price {p['model']} currency 非法")
    for k in ("input", "output"):
        if not isinstance(p.get(k), (int, float)) or p[k] < 0: errors.append(f"price {p['model']} {k} 非法")

# --- rss 生成（与 published:true 一一对应）---
def rfc822(iso):
    dt = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return dt.strftime("%a, %d %b %Y 00:00:00 GMT")

items = []
for d in deals:
    if not d.get("published", True): continue
    desc = TYPES.get(d["type"], d["type"])
    if d.get("rule"): desc += " · 规则：" + d["rule"]
    if d.get("deadline"): desc += f" · 截止 {d['deadline']}"
    if d.get("coupon") and not d.get("placeholder"): desc += " · 折扣码见站内卡片"
    desc += "（优惠以官方页面为准）"
    items.append(f"""    <item>
      <title>{html.escape(d['provider'] + "：" + d['value'].split("；")[0].split("——")[0][:60])}</title>
      <link>{html.escape(d['url'])}</link>
      <guid isPermaLink="false">{d['id']}</guid>
      <pubDate>{rfc822(d['verified_at'])}</pubDate>
      <description>{html.escape(desc)}</description>
    </item>""")

latest = max(d["verified_at"] for d in deals if d.get("published", True))
rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>tokenmost.com — AI token 折扣情报</title>
    <link>https://tokenmost.com/</link>
    <description>五层来源 AI token 折扣码与免费额度情报，每日人工核验</description>
    <language>zh-CN</language>
    <lastBuildDate>{rfc822(latest)}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
(ROOT / "rss.xml").write_text(rss)

# 攻略页构建（guides/*.md 存在时）
import subprocess as _sp
_g = ROOT / "tools" / "build_guides.py"
if _g.exists():
    _sp.run([sys.executable, str(_g)],check=True)

pub = sum(1 for d in deals if d.get("published", True))
verified_pub = sum(1 for d in deals if d.get("published", True) and d["verify_status"] == "verified")
api_n = sum(1 for s in all_sites if s.get("api"))
print(f"deals {len(deals)} 条（published {pub}，其中 verified {verified_pub}）| sites {len(all_sites)} 个（api 端点 {api_n}）| prices {len(prices)} 行 | rss items {len(items)}")
# pSEO 平台页+llms.txt 生成（随校验流水线自动产出）
try:
    import build_seo
    build_seo.main()
except Exception as e:
    errors.append(f"build_seo: {e}")
# GEO 事实块：首页/英文页静态已核验额度摘要（AI 爬虫不执行 JS，需静态可读）
try:
    import geo_facts
    geo_facts.main()
except Exception as e:
    errors.append(f"geo_facts: {e}")
# 额度重置监控（whenreset JSON API）：拉最新官方宣布重置，发现更新先写 quota-resets.json
try:
    import reset_watch
    reset_watch.main()
except Exception as e:
    errors.append(f"reset_watch: {e}")
# 额度重置看板（quota-reset.html）：四家最新官方重置 + 下次预计，构建期算天数
try:
    import build_reset_board
    build_reset_board.main()
except Exception as e:
    errors.append(f"build_reset_board: {e}")
for e in errors: print("ERROR:", e)
for w in warns: print("WARN:", w)
sys.exit(1 if errors else 0)
