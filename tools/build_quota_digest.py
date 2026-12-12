"""Render the bilingual, searchable quota tables from the public catalogue."""
import html
import json
import re
from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import Decimal

from token_math import CHINA_TIME, entries, free, _active_days

HOST = 'https://tokenmost.com'
FILES = {'zh': 'free-llm-api-summary.html', 'en': 'free-llm-api-summary-en.html'}
HEADERS = {'zh': ('权益', '额度', '类型', '说明'), 'en': ('Offer', 'Allowance', 'Type', 'Details')}
GROUPS = {
    'daily': ('每日额度', 'Daily allowances'),
    'monthly': ('月度额度', 'Monthly allowances'),
    'once': ('新人一次性 / 限时试用', 'Signup offers and limited trials'),
    'zero': ('零价 API 与限免模型', 'Zero-price APIs and model previews'),
    'apply': ('申请制权益', 'Application-based offers'),
}
PERIODS = {'daily': ('/日', '/day'), 'weekly': ('/周', '/week'),
           'monthly': ('/月', '/month'), 'once': ('一次性', 'One-time')}
UNITS = {'tokens': ('Token', 'tokens'), 'requests': ('次请求', 'requests'),
         'credits': ('积分', 'credits'), 'points': ('点', 'points'),
         'neurons': ('Neurons', 'Neurons'), 'images': ('张图', 'images'),
         'hours': ('小时', 'hours'), 'PU': ('PU', 'PU')}
GATES = {'verify': ('需实名', 'Identity verification'), 'card': ('需绑卡', 'Card required'),
         'student': ('需学生认证', 'Student verification'), 'audit': ('需审核', 'Review required'),
         'startup': ('初创资格', 'Startup eligibility'), 'oss': ('开源资格', 'Open-source eligibility'),
         'subscription': ('订阅资格', 'Subscription eligibility')}
API = ('api', 'gateway')
BLOCKED = {'paid_discount', 'warning', 'status', 'price_low', 'pricing_plan', 'subscription_bonus'}


def e(value):
    return html.escape(str(value), quote=True)


def count_label(number, lang):
    scales = ((100_000_000, ' 亿'), (10_000, ' 万')) if lang == 'zh' else ((1_000_000_000, 'B'), (1_000_000, 'M'))
    for scale, label in scales:
        if number >= scale:
            return f'{(Decimal(str(number)) / scale).normalize():f}' + label
    return f'{number:,}'


def effective_end(deal):
    dates = (deal.get('deadline'), (deal.get('calendar_window') or {}).get('observed_through'))
    ends = []
    for value in filter(None, dates):
        if re.fullmatch(r'\d{4}-\d\d-\d\d', value):
            value = (date.fromisoformat(value) + timedelta(days=1)).isoformat() + 'T00:00:00+08:00'
        if re.match(r'^\d{4}-\d\d-\d\dT', value):
            end = datetime.fromisoformat(value.replace('Z', '+00:00'))
            ends.append(end if end.tzinfo else end.replace(tzinfo=CHINA_TIME))
    return min(ends).isoformat() if ends else ''


def get_groups(deals, now):
    grouped = defaultdict(list)
    for deal in deals:
        if (deal.get('published') is False or deal.get('verify_status') != 'verified'
                or deal.get('type') in BLOCKED or deal.get('category') in ('freecloud', 'intel_source')
                or deal.get('quota_paid') or deal.get('quota_upper_bound') or not _active_days(deal, now)):
            continue
        end = effective_end(deal)
        if end and now >= datetime.fromisoformat(end):
            continue
        kind = deal.get('type')
        if deal.get('gate') in ('audit', 'startup', 'oss'):
            grouped['apply'].append((deal, entries(deal)))
            continue
        if not free(deal) and not deal.get('quota_conditional'):
            continue
        periods = defaultdict(list)
        for quota in entries(deal):
            period = quota.get('period') or 'once'
            if period in PERIODS and quota['amount'] > 0:
                group = 'once' if deal.get('quota_introductory') else 'daily' if period == 'weekly' else period
                periods[group].append(quota)
        if not periods:
            if kind == 'free_model' and deal.get('api_via') in API:
                periods['zero'] = []
            elif kind in {'signup_bonus', 'limited_promo'}:
                periods['once'] = []
        for period, quotas in periods.items():
            grouped[period].append((deal, quotas))
    return grouped


def quantity(quotas, deal, lang):
    i = int(lang == 'en')
    if not quotas:
        return deal.get('summary_en' if i else 'summary') or deal.get('value_en' if i else 'value') or deal['value']
    # Count distinct printed denomination/model combinations without adding shared model allowances.
    buckets = defaultdict(list)
    for quota in quotas:
        buckets[(quota['unit'], quota['amount'], quota.get('period') or 'once')].append(quota)
    parts = []
    for (unit, amount, period), items in buckets.items():
        number = count_label(amount,lang) if unit == 'tokens' else f'{amount:,}'
        money = {'CNY': '¥', 'USD': '$'}
        value = money[unit] + number if unit in money else number + ' ' + UNITS.get(unit, (unit, unit))[i]
        if len(items) > 1:
            value += (f' · {len(items)} 项额度' if not i else f' · {len(items)} quota entries')
        if period != 'once':
            value += PERIODS[period][i]
        parts.append(value)
    return ' · '.join(parts)


def row_html(deal, quotas, detail, lang):
    i = int(lang == 'en')
    href = './' + detail(deal)
    sources = deal.get('sources') or []
    official = next((s['url'] for s in sources if s.get('kind') == 'official'
                     and s.get('url', '').startswith('https://')), None)
    if official is None and deal.get('verify_by') == 'manual':
        official = next((s['url'] for s in sources if s.get('url', '').startswith('https://')
                         and s['url'] == deal.get('quota_source_url')), None)
    name = deal['provider']
    label = deal.get('summary_en' if i else 'summary') or ''
    rule = deal.get('rule_en' if i else 'rule') or deal.get('rule') or label
    if not rule:
        rule = (deal.get('value_en') if i else None) or deal['value']
    amount = quantity(quotas, deal, lang)
    weighted = [q for q in quotas if q.get('flash_equivalent') == 3]
    comparison = ''
    if weighted:
        if len(quotas) == 1:
            multiplier = count_label(weighted[0]["amount"] * 3,lang)
            text = f'≈ {multiplier} Flash-equivalent (3×)' if i else f'≈ {multiplier} Flash 等效（3×）'
        else:
            text = ('3× for ' + ', '.join(q['model'] for q in weighted) if i else
                    '以下型号按 3× 折算：' + '、'.join(q['model'] for q in weighted))
        comparison = f'<small>{e(text)}</small>'
    quota_note = next((q.get('note_en' if i else 'note') for q in quotas if q.get('starts_after_days')), None)
    if quota_note:
        rule = quota_note + ' · ' + rule
    models = list(dict.fromkeys(q['model'] for q in quotas if q.get('model')))
    if 1 <= len(models) <= 3 and not all(model in rule for model in models):
        rule = ' · '.join(models) + ' · ' + rule
    api_type = deal.get('api_via')
    kind = {'api': ('API', 'API'), 'gateway': ('API 网关', 'API gateway'),
            'client_only': ('产品内', 'In-app'), 'agent_tool': ('工具', 'Tool')}.get(api_type, ('平台', 'Platform'))[i]
    gate = GATES.get(deal.get('gate'))
    checked = (deal.get('reviewed_at') or deal.get('verified_at') or '')[:10]
    deadline = deal.get('deadline') or ''
    term = ('截止 ' if not i else 'Ends ') + deadline[:10] if re.match(r'^\d{4}-\d\d-\d\d', deadline) else ''
    if 'T' in deadline and term:
        term = ('截止 ' if not i else 'Ends ') + deadline.replace('T', ' ')
    suffix = ' · '.join([value for value in (term, ('核验 ' if not i else 'Checked ') + checked if checked else '') if value])
    source = (f' · <a href="{e(official)}" rel="noopener">{"Official rules" if i else "官方规则"}</a>'
              if official else '')
    limited = ' · ' + gate[i] if gate else ''
    unit = quotas[0]['unit'] if quotas and all(q['unit'] == quotas[0]['unit'] for q in quotas) else ''
    number = quotas[0]['amount'] if unit and len(quotas) == 1 else ''
    description = f'<p>{e(rule)}</p>'
    if len(rule) > (240 if i else 145):
        preview = label or re.split(r'[。；]|\.\s', rule, maxsplit=1)[0]
        if preview and preview != rule:
            more = 'Full terms' if i else '完整规则'
            description = f'<p>{e(preview)}</p><details><summary>{more}</summary><p>{e(rule)}</p></details>'
    return (f'<tr data-ends="{e(effective_end(deal))}"><th scope="row"><a href="{e(href)}">{e(name)}</a></th>'
            f'<td class="qt-amount" data-unit="{e(unit)}" data-amount="{e(number)}">{e(amount)}{comparison}</td>'
            f'<td>{e(kind + limited)}</td><td>{description}<small>{e(suffix)}{source}</small></td></tr>')


def write_quota_digest(root, deals, detail, now):
    groups = get_groups(deals, now)
    md = ['# AI 免费额度速查', '', '以下按发放周期列出已核验权益与原始单位。', '']
    for key, labels in GROUPS.items():
        group = groups[key]
        if not group:
            continue
        md.extend([f'## {labels[0]}', '', '| 权益 | 额度 | 核验日期 |', '| --- | --- | --- |'])
        for deal, quotas in group:
            amount = quantity(quotas, deal, 'zh').replace('|', '／')
            checked = (deal.get('reviewed_at') or deal.get('verified_at') or '')[:10]
            md.append(f'| [{deal["provider"]}]({HOST}/{detail(deal)}) | {amount} | {checked} |')
        md.append('')
    md.extend([f'来源 [TokenMost]({HOST}/{FILES["zh"]}) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)'])
    (root / 'free-llm-api-summary.md').write_text('\n'.join(md) + '\n', encoding='utf-8')

    for lang, filename in FILES.items():
        en = lang == 'en'
        alt = FILES['zh' if en else 'en']
        title = 'Free AI quota tables' if en else 'AI 免费额度速查'
        desc = ('Compare daily and monthly allowances, signup grants and zero-price APIs. Check eligibility, dates and official rules.'
                if en else '按发放周期查询 AI 免费额度。每日、每月、首领和零价 API 各有一张表，列出原始额度、领取条件、截止和官方规则。')
        search = 'Search offers, models or rules' if en else '搜索权益、模型或规则'
        nav = (
            ('./en.html' if en else './', 'TokenMost'),
            ('./free-ai-api.html', 'API comparison' if en else '免费 API 对比'),
            ('./platform/', 'Platforms' if en else '平台目录'),
            ('./en.html#api-guides' if en else './guides/', 'Developer guides' if en else '领取攻略'),
            ('./' + alt, '中文' if en else 'English'),
        )
        links = ''.join(f'<a{(" class=brand" if i == 0 else "")} href="{e(href)}">{e(label)}</a>'
                        for i, (href, label) in enumerate(nav))
        sort = ''.join(f'<th scope="col"><button type="button" data-qt-sort="{i}" disabled>{e(h)}</button></th>'
                       for i, h in enumerate(HEADERS[lang]))
        sections, jumps = [], []
        for key, labels in GROUPS.items():
            if not groups[key]:
                continue
            heading = labels[en]
            jumps.append(f'<a href="#g-{key}">{e(heading)}</a>')
            rows = ''.join(row_html(d, q, detail, lang) for d, q in
                           sorted(groups[key], key=lambda row: row[0]['provider'].casefold()))
            sections.append(f'<section data-quota-group><h2 id="g-{key}">{e(heading)}</h2>'
                            '<div class="qt-panel"><table aria-labelledby="g-' + key + '">'
                            f'<thead><tr>{sort}</tr></thead><tbody>{rows}</tbody></table>'
                            '<p class="qt-count" data-qt-count hidden></p></div></section>')
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'name': title,
                         'url': f'{HOST}/{filename}', 'inLanguage': lang}, ensure_ascii=False).replace('<', r'\u003c')
        lang_tag = 'en' if en else 'zh-CN'
        rss = 'Verified offers RSS' if en else '订阅已核验免费权益'
        search_mark = ('<div class="qt-toolbar" hidden data-qt-controls>'
                       f'<label for="qt-search">{e(search)}</label><input id="qt-search" type="search" placeholder="{e(search)}">'
                       '<output id="qt-result" role="status"></output></div>')
        none = 'No matching offers. Try a different search.' if en else '没有匹配的权益，试试其他关键词。'
        share = 'Share this page' if en else '分享本页'
        note = ('Each row uses the publisher’s original unit. Credits, currency and tokens are listed separately. Zero-priced APIs may still have usage or eligibility limits.'
                if en else '表格使用平台原始单位。积分、金额和 Token 各按原值展示。零价 API 仍可能有调用限额、资格或活动期限。')
        math_title = 'Free DS V4.1 Flash-equivalent usage over 30 days' if en else '未来 30 天 · 免费 DS V4.1 Flash 等效用量'
        math_note = ('High-use comparison: DS V4.1 Flash is 1×; verified non-Flash flagships use 3×. Native quotas already include one share, so add only two extra shares. Credits and vouchers use published billing or price references. Shared pools count once.'
                     if en else '高位估算以 DS V4.1 Flash 为 1×，已确认的非 Flash 旗舰按 3×。原始额度已含一份，只加旗舰额外两份。积分和赠金按官方扣费或价格参考换算，同一额度池计一次。')
        math_breakdown = ('Native allowances · credit and voucher estimates · extra flagship value' if en
                          else '已核原始额度 · 积分与赠金折算 · 旗舰净增')
        credit_label = 'Credits and vouchers' if en else '积分与赠金折算'
        native_label = 'Verified native' if en else '已核原始额度'
        extra_label = 'Flagship 3× adjustment' if en else '旗舰 3× 净增'
        ledger = (f'<section class="qt-ledger" id="flash-equivalent" hidden><h2>{e(math_title)}</h2>'
                  f'<p class="qt-total" data-qt-total aria-label="{e(math_breakdown)}"></p>'
                  f'<dl><div><dt>{e(native_label)}</dt><dd data-qt-value="native"></dd></div>'
                  f'<div><dt>{e(credit_label)}</dt><dd data-qt-value="credit"></dd></div>'
                  f'<div><dt>{e(extra_label)}</dt><dd data-qt-value="extra"></dd></div></dl><p>{e(math_note)}</p></section>')
        doc = f"""<!doctype html>
<html lang="{lang_tag}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · TokenMost</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{HOST}/{filename}">
<link rel="alternate" hreflang="zh-CN" href="{HOST}/{FILES['zh']}"><link rel="alternate" hreflang="en" href="{HOST}/{FILES['en']}">
<meta property="og:title" content="{e(title)} · TokenMost"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{HOST}/{filename}">
<meta property="og:type" content="website"><meta property="og:image" content="{HOST}/og-image.png">
<meta name="twitter:card" content="summary_large_image"><link rel="alternate" type="application/rss+xml" title="{e(rss)}" href="{HOST}/verified.xml">
<link rel="stylesheet" href="./assets/discovery.css"><link rel="stylesheet" href="./assets/quota-tables.css">
<script defer src="./assets/engagement.js"></script><script defer src="./assets/token-math.js?v=20261205-flash-equivalent"></script><script defer src="./assets/quota-tables.js"></script>
<script type="application/ld+json">{ld}</script></head>
<body data-surface="digest"><header><nav aria-label="{'Main navigation' if en else '主导航'}">{links}</nav></header>
<main><h1>{e(title)}</h1><p class="intro">{e(desc)}</p>{ledger}
<div class="qt-jump">{''.join(jumps)}</div>{search_mark}
<p id="qt-empty" hidden>{e(none)}</p>{''.join(sections)}
<p class="qt-note">{e(note)}</p></main>
<footer><a href="{HOST}/verified.xml">{e(rss)}</a><button type="button" data-share-page hidden>{e(share)}</button><span role="status" data-share-status></span></footer></body></html>
"""
        (root / filename).write_text(doc, encoding='utf-8')
