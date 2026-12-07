"""Build public browsing and subscription entry points from the catalogue used by build_seo."""
import html
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from email.utils import format_datetime
from urllib.parse import quote
from xml.etree import ElementTree as ET
from token_math import entries, free, _active_days, _quota_clock
from build_quota_digest import write_quota_digest

HOST = 'https://tokenmost.com'
esc = html.escape
NAV = (
    '<nav aria-label="主导航"><a class="brand" href="{prefix}">TokenMost</a>'
    '<a href="{prefix}free-ai-api.html">免费 API 对比</a>'
    '<a href="{prefix}free-llm-api-summary.html">月度汇总</a>'
    '<a href="{prefix}platform/">平台目录</a>'
    '<a href="{prefix}guides/">领取攻略</a></nav>'
)


def page(title, desc, url, body, surface, *, verified_feed='/verified.xml', nav_prefix='/',
         engagement_src='../assets/engagement.js', stylesheet_href='../assets/discovery.css'):
    canonical = HOST + url
    nav = NAV.format(prefix=nav_prefix)
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · TokenMost</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)} · TokenMost"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:type" content="website"><meta property="og:image" content="{HOST}/og-image.png">
<meta name="twitter:card" content="summary_large_image"><link rel="alternate" type="application/rss+xml" title="已核验免费权益" href="{verified_feed}">
<link rel="stylesheet" href="{esc(stylesheet_href)}"><script defer src="{esc(engagement_src)}"></script></head>
<body data-surface="{surface}"><header>{nav}</header><main><h1>{esc(title)}</h1><p class="intro">{esc(desc)}</p>{body}</main>
<footer><a href="{verified_feed}">订阅免费权益 RSS</a><button type="button" data-share-page hidden>分享本页</button><span role="status" data-share-status></span></footer></body></html>
'''


def write_discovery(root, pages, guides, deals, slugify, layers):
    by_layer = defaultdict(list)
    for p in sorted(pages, key=lambda v:v['name'].casefold()):
        by_layer[p['category']].append(p)
    sections = []
    for layer, members in by_layer.items():
        items = ''.join(f'<li><a href="./{quote(m["slug"])}.html">{esc(m["name"])}</a><small>{m["verified"]} 条已核验 / 共 {m["n"]} 条</small></li>' for m in members)
        sections.append(f'<section><h2>{esc(layers.get(layer,"云服务与工具"))}</h2><ul class="grid">{items}</ul></section>')
    # TM-R07：平台目录导航与正文入口用相对前缀——官网 /platform/ 与 GitHub Pages /tokenmost/platform/ 都落回本站根内
    (root/'platform/index.html').write_text(page('AI 平台免费额度目录','按平台查当前额度、核验日期和官方领取入口。','/platform/','<p><a href="../free-llm-api-summary.html">本月免费额度汇总</a> · <a href="../free-cloud-servers.html">免费云服务器与开发资源</a></p>'+''.join(sections),'directory',
        verified_feed='../verified.xml', nav_prefix='../'))
    links = ''.join(f'<li><a href="{quote(g["id"])}.html">{esc(g["title"])}</a></li>' for g in guides)
    # TM-R05：攻略目录导航用相对前缀——官网 /guides/ 与 GitHub Pages /tokenmost/guides/ 两种宿主都落回本站根内
    (root/'guides/index.html').write_text(page('AI 免费额度领取攻略','从注册、接入到检查用量，按你正在使用的平台选择教程。','/guides/',f'<ul class="guides">{links}</ul>','directory',
        verified_feed='../verified.xml', nav_prefix='../'))

    eligible = [d for d in deals if free(d) and d.get('verify_status')=='verified' and _active_days(d)
                and d.get('gate')!='student' and d.get('type') not in ('student','paid_discount')]
    def detail(d):
        return 'platform/'+quote(slugify(d.get('group') or d['provider']))+'.html#deal-'+quote(d['id'])
    native, others, one_time, conditional = [], [], [], []
    included = {}
    # 各栏按「30 天可用量」从高到低排（daily×30、weekly×30/7、monthly/once×1），同量按平台名。
    # 有条件领取：官方规则含实名、绑卡等前置条件（gate=verify/card）的权益单独成栏，不混进常规免费层。
    GATE_LABEL = {'verify': '实名认证', 'card': '绑定银行卡'}
    for d in eligible:
        gate = d.get('gate')
        gated = gate in GATE_LABEL
        for q in entries(d):
            if q.get('starts_after_days'):
                continue
            unit = q['unit']
            period = q.get('period')
            volume = q['amount'] * {'once': 1, 'daily': 30, 'weekly': 30/7, 'monthly': 1}.get(period, 0)
            order = (-volume, d['provider'])
            if period == 'once':
                if (unit != 'tokens' or q.get('convert') is False or q['amount'] < 1000000
                        or d.get('api_via') not in ('api', 'gateway')):
                    continue
                dest = conditional if gated else one_time
            elif period in ('daily', 'weekly', 'monthly'):
                if unit == 'tokens':
                    dest = conditional if gated else native
                elif unit in ('requests', 'neurons') and d.get('api_via') in ('api', 'gateway') and d.get('sources'):
                    dest = conditional if gated else others
                    # 次数与算力不是同一计量，栏内先按单位分组再按量排
                    order = ({'requests': 0, 'neurons': 1}[unit],) + order
                else:
                    continue
            else:
                continue
            quantity = f'{q["amount"]:,}' + {'tokens':' Token','requests':' 次','neurons':' Neurons'}[unit]
            period = {'once':'一次性','daily':'天','weekly':'周','monthly':'月'}[period]
            note = d.get('rule') or d.get('value','')
            included[d['id']] = d
            dest.append((order,f'<article><h3><a href="{esc(detail(d))}">{esc(d["provider"])}</a></h3>'
                         f'<p class="quota">{quantity} / {period}</p><p>{esc(q.get("model",""))}</p>'
                         f'<p>{esc(note)}</p><small>核验 {esc(d["verified_at"][:10])}'
                         + (f' · 前置条件：{GATE_LABEL[gate]}' if gated else '')
                         + (f' · 截止 {esc(d["deadline"][:10])}' if d.get('deadline') else '') + '</small>'
                         f'<p><a class="claim" data-claim href="{esc(d["url"])}" rel="noopener nofollow">查看领取入口 ↗</a></p></article>'))
    def cards(rows):
        return '<div class="cards">'+''.join(card for _,card in sorted(rows))+'</div>'
    # 没有卡片的栏不输出空标题
    body = ''
    if native:
        body += f'<section><h2>按 Token 发放</h2>{cards(native)}</section>'
    if others:
        body += f'<section><h2>按调用次数或算力发放</h2>{cards(others)}</section>'
    if conditional:
        body += ('<section><h2>有条件领取</h2>'
                 '<p class="intro">以下权益的官方规则含前置条件（如实名认证、绑卡），满足条件后才可领取或提到更高额度；卡片额度为官方原值，条件写在规则里。</p>'
                 f'{cards(conditional)}</section>')
    if one_time:
        body = ('<p><a href="#one-time-api-offers">查看一次性 API 资源包</a></p>' + body
                + f'<section id="one-time-api-offers"><h2>一次性 API 资源包</h2>{cards(one_time)}</section>')
    # GEO：先给结论——由本页卡片数据算出「日额度 / 一次性额度最大的是谁」，卡片页才有可被整段引用的答案块
    import geo_facts
    rows = [r for r in (geo_facts.row_of(d) for d in included.values()) if r]
    if rows:
        body = ('<section><h2>免费 token 哪家给得最多？</h2>'
                f'<p class="intro">{esc(geo_facts.lead(rows, geo_facts.today().isoformat(), True))}</p>'
                '<p class="intro">下面各栏按 30 天可用量从高到低排列：日额度 × 30、周额度 × 30/7，月额度与一次性额度按单次计。'
                '卡片额度均为官方原值，附核验日期；含实名、绑卡等前置条件的权益单列在「有条件领取」。</p></section>' + body)
    # TM17（12-04）建议采纳：对比页补 FAQPage + ItemList 结构化数据（答案与页面可见内容一致，日期取自已核验记录）
    # 日期取记录自身的 verified_at：BlockRun、cheapllm 这类按次/按小时计的条目不进卡片（included 里没有），要回到 eligible 里找
    verified_by_id = {d['id']: d for d in eligible if d.get('verify_status') == 'verified'}

    def _vdate(deal_id):
        row = included.get(deal_id) or verified_by_id.get(deal_id)
        return (row.get('verified_at') or '')[:10] if row else ''
    faq_cmp = [
        ('哪个平台的免费 token 额度最大？',
         re.sub(r'<[^>]+>', '', geo_facts.lead(rows, geo_facts.today().isoformat(), True)) + '完整清单见本页各栏，逐条附核验日期。'),
        ('有哪些不用注册、不用 API Key 就能试的免费模型？',
         f'BlockRun 的实时目录提供 9 款免费模型，无需注册、Key 或绑卡，按 IP 限速（核验 {_vdate("blockrun-free-models") or "2026-12-07"}）。'),
        ('哪些免费 API 注册时不要求绑卡？',
         f'cheapllm.shop 注册即取 Key、免绑卡，Beta 已结束，免费账号每小时分别限制输入和输出 Token（核验 {_vdate("cheapllm-beta-free") or "2026-12-07"}）；'
         f'CCode Free 用 GitHub 登录、免绑卡（核验 {_vdate("ccode-free-monthly") or "2026-12-07"}）。'),
        ('「有条件领取」栏是什么意思？',
         '这些权益的官方规则含实名认证或绑卡等前置条件，满足后才可领取或提到更高额度；卡片额度为官方原值，条件写在规则里。'),
    ]
    ld_cmp = {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq_cmp],
    }
    items_cmp = [{'@type': 'ListItem', 'position': i + 1,
                  'name': f'{r["provider"]} {r["native"]}', 'url': f'{HOST}/platform/{quote(r["slug"])}.html#deal-{r["id"]}'}
                 for i, r in enumerate(rows)]
    body += ('\n<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'ItemList',
             'name': '已核验免费 API 额度', 'itemListElement': items_cmp}, ensure_ascii=False).replace('<', r'\u003c') + '</script>'
             '\n<script type="application/ld+json">' + json.dumps(ld_cmp, ensure_ascii=False).replace('<', r'\u003c') + '</script>')
    (root/'free-ai-api.html').write_text(page(
        '免费 AI API 额度对比',
        '比较各平台的免费 AI API 周期额度（按 30 天可用量从高到低）、有条件领取的权益和一次性资源包，核对适用模型、账号条件与领取入口。EdgeOne 单列内置模型权益。',
        '/free-ai-api.html', body, 'comparison', verified_feed=f'{HOST}/verified.xml', nav_prefix='./',
        engagement_src='./assets/engagement.js', stylesheet_href='./assets/discovery.css',
    ))
    write_quota_digest(root, deals, detail, _quota_clock())

    rss = ET.Element('rss', version='2.0')
    channel = ET.SubElement(rss,'channel')
    for name,value in [('title','TokenMost · 已核验免费权益'),('link',HOST+'/free-ai-api.html'),('description','按最近核验时间排序，保留原始额度与官方领取入口。'),('language','zh-CN')]:
        ET.SubElement(channel,name).text=value
    for d in sorted((d for d in eligible if d.get('type') not in ('info','tool_integration') and entries(d)),key=lambda row:(row['verified_at'],row['id']),reverse=True)[:40]:
        item=ET.SubElement(channel,'item')
        ET.SubElement(item,'title').text=d['provider']+' · '+d['value']
        ET.SubElement(item,'link').text=HOST+'/'+detail(d).replace('#','?utm_source=verified_rss#',1)
        ET.SubElement(item,'guid',isPermaLink='false').text='tokenmost:'+d['id']
        timestamp=datetime.fromisoformat(d['verified_at'].replace('Z','+00:00'))
        ET.SubElement(item,'pubDate').text=format_datetime(timestamp.replace(tzinfo=timestamp.tzinfo or timezone.utc))
        ET.SubElement(item,'description').text=esc(d.get('rule') or d['value'])+' · <a href="'+esc(d['url'])+'">官方入口</a>'
    (root/'verified.xml').write_bytes(ET.tostring(rss,encoding='utf-8',xml_declaration=True))
