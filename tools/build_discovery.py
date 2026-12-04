"""Build public browsing and subscription entry points from the catalogue used by build_seo."""
import html
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from email.utils import format_datetime
from urllib.parse import quote
from xml.etree import ElementTree as ET
from token_math import entries, free, _active_days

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


DIGEST_FILE = 'free-llm-api-summary.html'
DIGEST_STYLE = """<style>
.digest{margin-top:8px}.digest .lead{font-size:1.05rem}.digest .stats{display:flex;flex-wrap:wrap;gap:8px 26px;margin:14px 0 6px;padding:12px 16px;border:1px solid #c9d9eb;border-radius:10px;background:#fff}
.digest .stats b{font-size:1.3rem;color:#095a9c;font-variant-numeric:tabular-nums}.digest .stats span{display:block;font-size:.85rem;color:#4d627d}
.digest .tw{overflow-x:auto}.digest table{width:100%;border-collapse:collapse;margin:8px 0 4px;background:#fff;border:1px solid #cddbed;border-radius:12px;overflow:hidden;font-size:.94rem}
.digest th,.digest td{padding:9px 12px;border-bottom:1px solid #dbe5f2;text-align:left;vertical-align:top}.digest th{background:#eef4fb;font-weight:650;white-space:nowrap}.digest tr:last-child td{border-bottom:0}
.digest .num{font-weight:700;color:#095a9c;font-variant-numeric:tabular-nums;white-space:nowrap}.digest td time{white-space:nowrap}.digest details{border:1px solid #c9d9eb;border-radius:10px;background:#fff;padding:10px 14px;margin-bottom:8px}.digest summary{font-weight:700;cursor:pointer}.digest details p{margin:8px 0 0;color:#4d627d}
@media (max-width:640px){.digest table{font-size:.85rem}.digest th,.digest td{padding:7px 8px}}
</style>"""
DIGEST_GATE = {'verify': '实名认证', 'card': '绑定银行卡', 'subscription': '订阅用户'}


def write_digest(root, deals, slugify, rows, detail):
    """月度汇总页：搜索排名页都是「2026 大模型 API 免费额度汇总」这类标题，也是 AI 引擎最爱整段引用的形态。
    与对比页同一份卡片数据（rows），按发放周期分节：表格 + 每节一句结论 + 问答；表里一律官方原值，每行带核验日期。"""
    import json
    import geo_facts
    from build_seo import fmt_deadline
    from token_math import quota as token_quota
    t = geo_facts.today()
    y, mo = t.year, t.month
    label = f'{y} 年 {mo} 月'

    def qty(r, prose=False):
        """表格里写「10 亿 Token（一次性）」；句子里写「一次性 10 亿 Token」，避免嵌套括号。"""
        a, u, p = r['q']['amount'], r['unit'], r['period']
        n = geo_facts.fmt_wan(a / 1e4) if u == 'tokens' else f'{a:,}'
        unit = {'tokens': 'Token', 'requests': '次请求', 'neurons': 'Neurons'}[u]
        per = {'daily': '/天', 'weekly': '/周', 'monthly': '/月', 'once': ''}[p]
        if p == 'once':
            return f'一次性 {n} {unit}' if prose else f'{n} {unit}（一次性）'
        return f'{n} {unit}{per}'

    def vdate(d):
        return geo_facts.evidence(d)

    def gated(r):
        return r['d'].get('gate') in ('verify', 'card')

    groups = [
        ('daily', '按天发放（每日刷新）', lambda r: r['period'] in ('daily', 'weekly') and r['unit'] == 'tokens',
         '日额度当天有效，未用完一般不结转；按 30 天累计，日额度通常是总量最高的一类。'),
        ('once', '新用户一次性礼包', lambda r: r['period'] == 'once',
         '只在注册或活动期内发一次，部分有有效期；领之前先看截止时间。'),
        ('monthly', '按月发放', lambda r: r['period'] == 'monthly' and r['unit'] == 'tokens',
         '每月重置，适合做小流量的持续测试。'),
        ('other', '按调用次数或算力发放', lambda r: r['unit'] in ('requests', 'neurons'),
         '按次数或算力计量的权益不折算 Token，单独列出。'),
    ]
    sections, stats, md = [], {}, []
    for key, title, pred, note in groups:
        items = sorted((r for r in rows if pred(r)), key=lambda r: (-r['volume'], r['d']['provider'], r['d']['id']))
        stats[key] = len({r['d']['id'] for r in items})
        if not items:
            continue
        s = geo_facts.cjk_spacing(f'{title}的已核验权益共 {len(items)} 项，额度最高的是{items[0]["d"]["provider"]}（{qty(items[0], True)}）')
        if len(items) > 1:
            s += geo_facts.cjk_spacing(f'，其次是{items[1]["d"]["provider"]}（{qty(items[1], True)}）')
        names = list(dict.fromkeys(r['d']['provider'] for r in items if gated(r)))
        if names:
            kinds = list(dict.fromkeys(DIGEST_GATE[r['d']['gate']] for r in items if gated(r)))
            s += geo_facts.cjk_spacing('；' + '、'.join(names) + '需先完成' + '/'.join(kinds))
        s += '。' + note
        trs = ''.join(
            f'<tr><td><a href="{esc(detail(r["d"]))}">{esc(r["d"]["provider"])}</a></td><td class="num">{esc(qty(r))}</td>'
            f'<td>{esc(r["q"].get("model") or "—")}</td><td>{esc(DIGEST_GATE.get(r["d"].get("gate")) or "规则未列")}</td>'
            f'<td>{esc(fmt_deadline(r["d"]["deadline"]) if r["d"].get("deadline") else "—")}</td>'
            f'<td><time datetime="{vdate(r["d"])}">{vdate(r["d"]) or "未知"}</time></td></tr>' for r in items)
        md.append(f'### {title}\n\n{s}\n\n| 平台 | 官方额度 | 适用模型 | 前置条件 | 截止 | 核验日期 |\n|---|---|---|---|---|---|\n' + ''.join(
            f'| [{r["d"]["provider"]}]({HOST}/{detail(r["d"])}) | {qty(r)} | {r["q"].get("model") or "—"} | '
            f'{DIGEST_GATE.get(r["d"].get("gate")) or "规则未列"} | {fmt_deadline(r["d"]["deadline"]) if r["d"].get("deadline") else "—"} | {vdate(r["d"]) or "未知"} |\n'
            for r in items))
        sections.append(f'<section id="g-{key}"><h2>{title}</h2><p>{esc(s)}</p><div class="tw"><table>'
                        '<thead><tr><th scope="col">平台</th><th scope="col">官方额度</th><th scope="col">适用模型</th>'
                        '<th scope="col">前置条件</th><th scope="col">截止</th><th scope="col">核验日期</th></tr></thead>'
                        f'<tbody>{trs}</tbody></table></div></section>')
    apply = sorted((d for d in deals if d.get('verify_status') == 'verified' and d.get('published', True)
                    and _active_days(d) and d.get('gate') in ('startup', 'audit', 'oss')
                    and d.get('category') not in ('freecloud', 'intel_source')
                    and d.get('type') not in ('warning', 'status', 'info')),
                   key=lambda d: -token_quota(d)['total'])
    if apply:
        lis = ''.join(f'<li><a href="{esc(detail(d))}">{esc(d["provider"])}</a>：{esc(d["value"][:110])}'
                      f'（核验 {esc(vdate(d) or "未知")}' + (f'，截止 {esc(fmt_deadline(d["deadline"]))}' if d.get('deadline') else '') + '）</li>'
                      for d in apply)
        sections.append('<section id="g-apply"><h2>申请制计划</h2>'
                        f'<p>另有 {len(apply)} 项申请制计划（初创扶持、开源项目、认证或审计类），需要提交材料审核，不计入上面的直接可领额度。</p>'
                        f'<ul>{lis}</ul></section>')
    lead_rows = [r for r in (geo_facts.row_of(d) for d in {r['d']['id']: r['d'] for r in rows}.values()) if r]
    lead = geo_facts.lead(lead_rows, t.isoformat(), True) if lead_rows else ''
    ids = {r['d']['id'] for r in rows}
    n = len(ids)
    gated_n = len({r['d']['id'] for r in rows if gated(r)})
    dates = sorted(x for x in (vdate(r['d']) for r in rows) if x)
    latest = dates[-1] if dates else ''
    stat = lambda v, k: f'<div><b>{v}</b><span>{k}</span></div>'
    stats_html = ('<div class="stats">' + stat(n, '项已核验、当前可直接领取') + stat(stats['daily'], '项按天发放')
                  + stat(stats['once'], '项新用户一次性礼包') + stat(stats['monthly'], '项按月发放')
                  + stat(gated_n, '项需实名或绑卡') + stat(latest or '—', '最近核验日期') + '</div>')
    gated_names = '、'.join(dict.fromkeys(r['d']['provider'] for r in rows if gated(r)))
    def top_of(pred):
        items = sorted((r for r in rows if pred(r)), key=lambda r: (-r['q']['amount'], r['d']['provider']))
        names = list(dict.fromkeys(r['d']['provider'] for r in items if r['q']['amount'] == items[0]['q']['amount']))
        return '与'.join(names), qty(items[0], True) if items else ''
    daily_top, once_top = top_of(lambda r: r['period'] in ('daily', 'weekly') and r['unit'] == 'tokens'), top_of(lambda r: r['period'] == 'once')
    top_answer = geo_facts.cjk_spacing('分口径看：' + '；'.join(x for x in (
        f'只看每日可领，{daily_top[0]}最高（{daily_top[1]}）' if daily_top[0] else '',
        f'只看一次性礼包，{once_top[0]}最高（{once_top[1]}）' if once_top[0] else '') if x) + '。')
    faq = [
        (f'{label}哪个平台的免费大模型 API 额度最大？',
         top_answer + f'把 30 天加总来看，日额度类平台的总量通常最高。完整清单见上方各表，共 {n} 项，均标注核验日期。'),
        ('免费 API 额度需要实名认证或绑卡吗？',
         (f'本页 {n} 项里，{gated_names} 的官方规则要求先完成实名认证或绑卡；' if gated_names else f'本页 {n} 项的已核验规则里均未列实名或绑卡前置条件；')
         + f'其余 {n - gated_n} 项的已核验规则里未列这类条件。实际注册要求以各平台页面为准。'),
        ('一次性礼包和每日额度有什么区别？',
         f'一次性礼包（本页 {stats["once"]} 项）在注册或活动期内只发一次，用完即止，部分有有效期；每日额度（本页 {stats["daily"]} 项）按天重置，未用完一般不结转。'
         '按 30 天累计，每日额度的总量通常高于一次性礼包。'),
        ('这些额度是哪天核验的？会过期吗？',
         f'每条权益单独标注核验日期，本页最早 {dates[0] if dates else "—"}、最新 {latest or "—"}。带截止日的活动在「截止」列注明；'
         f'已失效或下架的权益会从本页移除。本页随站点构建刷新，最近构建于 {t.isoformat()}。'),
        ('页面上的「首月参考」是什么？',
         'TokenMost 另按统一口径计算首月参考（一次性额度 + 有效期内日额度 × 天数 + 月额度，金额折 DS Flash 购买力），只用于排序，'
         '不是平台公布的额度；本页表格里一律是官方原值。'),
    ]
    faq_html = ''.join(f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                       for i, (q, a) in enumerate(faq))
    # Markdown 版：镜像到 GitHub 数据仓 KJAI123/free-ai-tokens 的 README（GitHub 域在搜索与 AI 引擎里的权重远高于新域名）
    md.append('### 常见问题\n\n' + '\n\n'.join(f'**{q}**\n\n{a}' for q, a in faq))
    md.append('### 口径说明\n\n只收录已核验、当前有效、无需申请审核的免费权益；额度为各平台官方原值，不做跨平台折算。'
              f'数据来源 [TokenMost]({HOST}/{DIGEST_FILE})，每日随站点构建刷新（最近构建 {t.isoformat()}），采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权。')
    (root / 'free-llm-api-summary.md').write_text(
        f'## 当前可领的免费大模型 API 额度（{label}，每日更新）\n\n{lead.replace("本站", "TokenMost ").replace("  ", " ")}\n\n'
        f'- 已核验、当前可直接领取：{n} 项（按天 {stats["daily"]} · 新用户一次性 {stats["once"]} · 按月 {stats["monthly"]} · 需实名或绑卡 {gated_n}）\n'
        f'- 最近核验日期：{latest or "—"}\n\n' + '\n\n'.join(md) + '\n', encoding='utf-8')
    body = (DIGEST_STYLE + '<div class="digest">' + f'<p class="lead">{esc(lead)}</p>' + stats_html + ''.join(sections)
            + '<section><h2>口径说明</h2><p>只收录已核验、当前有效、无需申请审核的免费权益；额度为各平台官方原值，不做跨平台折算。'
              '带实名、绑卡等前置条件的权益在「前置条件」列标出，截止时间与核验日期逐行列出。实际资格与到账以服务商及账户信息为准。</p></section>'
            + f'<section><h2>常见问题</h2>{faq_html}</section></div>')
    ld = {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq],
    }
    ld_web = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': f'{label}免费大模型 API 额度汇总',
              'url': f'{HOST}/{DIGEST_FILE}', 'inLanguage': 'zh-CN',
              **({'dateModified': latest} if latest else {})}
    body += ('\n<script type="application/ld+json">' + json.dumps(ld_web, ensure_ascii=False).replace('<', r'\u003c') + '</script>'
             '\n<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', r'\u003c') + '</script>')
    title = f'{label}免费大模型 API 额度汇总：每日发放、新用户礼包与领取条件'
    desc = f'按发放周期整理 {n} 项已核验、当前有效的大模型 API 免费额度，每项附官方原值、适用模型、前置条件、截止时间与核验日期。'
    (root / DIGEST_FILE).write_text(page(
        title, desc, f'/{DIGEST_FILE}', body, 'digest', verified_feed=f'{HOST}/verified.xml', nav_prefix='./',
        engagement_src='./assets/engagement.js', stylesheet_href='./assets/discovery.css'), encoding='utf-8')
    return len(ids)


def write_discovery(root, pages, guides, deals, slugify, layers):
    by_layer = defaultdict(list)
    for p in sorted(pages, key=lambda v:v['name'].casefold()):
        by_layer[p['category']].append(p)
    sections = []
    for layer, members in by_layer.items():
        items = ''.join(f'<li><a href="./{quote(m["slug"])}.html">{esc(m["name"])}</a><small>{m["verified"]} 条已核验 / 共 {m["n"]} 条</small></li>' for m in members)
        sections.append(f'<section><h2>{esc(layers.get(layer,"云服务与工具"))}</h2><ul class="grid">{items}</ul></section>')
    (root/'platform/index.html').write_text(page('AI 平台免费额度目录','按平台查当前额度、核验日期和官方领取入口。','/platform/','<p><a href="/free-llm-api-summary.html">本月免费额度汇总</a> · <a href="/free-cloud-servers.html">免费云服务器与开发资源</a></p>'+''.join(sections),'directory'))
    links = ''.join(f'<li><a href="{quote(g["id"])}.html">{esc(g["title"])}</a></li>' for g in guides)
    (root/'guides/index.html').write_text(page('AI 免费额度领取攻略','从注册、接入到检查用量，按你正在使用的平台选择教程。','/guides/',f'<ul class="guides">{links}</ul>','directory'))

    eligible = [d for d in deals if free(d) and d.get('verify_status')=='verified' and _active_days(d)
                and d.get('gate')!='student' and d.get('type') not in ('student','paid_discount')]
    def detail(d):
        return 'platform/'+quote(slugify(d.get('group') or d['provider']))+'.html#deal-'+quote(d['id'])
    native, others, one_time, conditional = [], [], [], []
    included = {}
    digest = []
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
            pcode = period
            period = {'once':'一次性','daily':'天','weekly':'周','monthly':'月'}[period]
            note = d.get('rule') or d.get('value','')
            included[d['id']] = d
            digest.append({'d': d, 'q': q, 'unit': unit, 'period': pcode, 'volume': volume})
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
    def _vdate(deal_id):
        row = included.get(deal_id)
        return (row.get('verified_at') or '')[:10] if row else ''
    faq_cmp = [
        ('哪个平台的免费 token 额度最大？',
         re.sub(r'<[^>]+>', '', geo_facts.lead(rows, geo_facts.today().isoformat(), True)) + '完整清单见本页各栏，逐条附核验日期。'),
        ('有哪些不用注册、不用 API Key 就能试的免费模型？',
         f'BlockRun 的实时目录提供 9 款免费模型，无需注册、Key 或绑卡，按 IP 限速（核验 {_vdate("blockrun-free-models") or "2026-11-24"}）。'),
        ('哪些免费 API 注册时不要求绑卡？',
         f'cheapllm.shop Beta 注册即取 Key、免绑卡（核验 {_vdate("cheapllm-beta-free") or "2026-11-24"}）；CCode Free 用 GitHub 登录、免绑卡（核验 {_vdate("ccode-free-monthly") or "2026-12-03"}）。'),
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
    write_digest(root, deals, slugify, digest, detail)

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
