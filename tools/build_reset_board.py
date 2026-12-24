#!/usr/bin/env python3
"""Build personal quota shortcuts and dated official notices from reviewed data."""
import json
import re
from datetime import date, datetime, timezone, timedelta
import html
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data-research/quota-resets.json'
OUT = ROOT / 'quota-reset.html'
BJ = timezone(timedelta(hours=8))

def stamp(value, fmt='%Y-%m-%d %H:%M'):
    return datetime.fromisoformat(value).astimezone(BJ).strftime(fmt)


def safe_url(value):
    if not re.fullmatch(r'https://[a-zA-Z0-9.-]+/[^"<>\\\s]*',value):
        raise ValueError("bad reset source")
    return escape(value,quote=True)


def anchor(url, text, style=''):
    return f'<a href="{safe_url(url)}" class="{style}" rel="noopener noreferrer" target="_blank">{escape(text)}</a>'


# Absolute times remain useful without JS. Re-evaluate on bfcache return and open tabs.
SWITCH = """<script>(function(){
const box=document.currentScript.previousElementSibling;
let timer;
function update(){
 clearTimeout(timer);
 const t=Date.now();
 let next=Infinity;
 for(const row of box.querySelectorAll('[data-tm-until]')){
   const a=Date.parse(row.dataset.tmFrom), b=Date.parse(row.dataset.tmUntil);
   row.hidden=!(a<=t&&t<b);
   // The feed declares display:flex; hidden alone does not override it.
   if(row.hidden)row.style.setProperty('display','none','important');
   else row.style.removeProperty('display');
   if(a>t)next=Math.min(next,a);
   if(b>t)next=Math.min(next,b);
 }
 if(box.classList.contains('reset-alerts')){
   if(box.querySelector('[data-tm-until]:not([hidden])'))box.style.removeProperty('display');
   else box.style.setProperty('display','none','important');
 }
 if(isFinite(next))timer=setTimeout(update,Math.min(86400000,next-t+30));
}
update();window.addEventListener('pageshow',update);
document.addEventListener('visibilitychange',update);
})();</script>"""


def event_attrs(e, end):
    return 'data-tm-from="{}" data-tm-until="{}"'.format(escape(e['start']),escape(e[end]))


def visible(e, key, now):
    return datetime.fromisoformat(e['start']) <= now < datetime.fromisoformat(e[key])


def notice_target(e):
    # A notice and the provider's permanent usage section must never share an id.
    if e.get('id') == 'claude-holiday-2026':
        return 'claude-offer'
    if not re.fullmatch(r'[A-Za-z0-9_-]+', e.get('id') or ''):
        raise ValueError('invalid notice id')
    return 'notice-' + e['id']


def inline_strip(data, today=None, zh=True):
    """重置消息事件置顶条（12-24 老板令：砍常驻四卡条）——检索到任何家的重置消息时
    临时置顶到主板块顶部，事件有效期内展示，无消息则不注入任何内容。"""
    now = datetime.now(BJ) if today is None or not isinstance(today, datetime) else today
    TYPE_EN = {"全局重置": "global reset", "重置卡": "reset card", "全员重置": "all-user reset",
               "每周额度重置": "weekly quota reset", "额度重置": "quota reset", "储备重置": "credit bank reset"}
    NAME_EN = {"Gemini · 反重力": "Gemini · Antigravity"}
    alerts = []
    promo_anchors = set()
    # ① 官方宣布的消息/活动（promotions，各家均可录入，start/end 控制生命周期）
    for e in data.get('promotions', []):
        if e.get('pending_review') or not e.get('url') or not visible(e, 'end', now):
            continue
        promo_anchors.add(e.get('anchor') or e.get('id'))
        if e.get('id') == 'claude-holiday-2026':
            text = (f"Claude · 符合条件的付费用户可手动重置 1 次（截至 {stamp(e['deadline'],'%m/%d %H:%M')} UTC+8）" if zh
                    else f"Claude · Eligible paid plans · 1 manual reset by {stamp(e['deadline'],'%m/%d %H:%M')} UTC+8")
        else:
            text = e.get('alert') if zh else (e.get('alert_en') or e.get('alert'))
        alerts.append(f'<a class="reset-alert" {event_attrs(e,"end")} href="quota-reset.html#{notice_target(e)}">'
                      f'<b>⚡ {escape(e.get("provider") or ("官方" if zh else "Official"))} {"重置消息" if zh else "reset news"}</b><span>{escape(text)}</span>'
                      f'<i>{escape("查看详情 →" if zh else "Details →")}</i></a>')
    promo_providers = {x.get('provider') for x in data.get('promotions', []) if x.get('url') and not x.get('pending_review') and visible(x, 'end', now)}
    # ② 近 7 天内完成的官方重置（各家的 last_reset 事件；已有 promotions 消息的 provider 去重不重复展示）
    for p_ in data.get('platforms', []):
        if p_.get('name') in promo_providers or p_.get('id') in promo_anchors:
            continue
        ev = p_.get('last_reset') or {}
        src = ev.get('sources') or []
        if ev.get('pending_review') or ev.get('official_verified') is not True or not src:
            continue
        try:
            d_ = date.fromisoformat(ev['date'])
        except (ValueError, KeyError, TypeError):
            continue
        days = (now.date() - d_).days
        if not 0 <= days < 7:
            continue
        name = p_['name'] if zh else NAME_EN.get(p_['name'], p_['name'])
        type_text = ev['type'] if zh else TYPE_EN.get(ev['type'], ev['type'])
        # Absolute dates stay correct in tabs left open overnight.
        stamp0 = datetime.combine(d_, datetime.min.time(), tzinfo=BJ)
        span = {'start':stamp0.isoformat(), 'end':(stamp0+timedelta(days=7)).isoformat()}
        text = f"{type_text} · {d_.isoformat()} " + ("已完成" if zh else "completed")
        alerts.append(f'<a class="reset-alert" {event_attrs(span,"end")} href="quota-reset.html#{escape(p_["id"])}" data-reset-recent="{escape(p_["id"])}">'
                      f'<b>⚡ {escape(name)} {"重置消息" if zh else "reset news"}</b><span>{escape(text)}</span>'
                      f'<i>{escape("查恢复时间 →" if zh else "Usage & resets →")}</i></a>')
    if not alerts:
        return ''
    return '<div class="reset-alerts">' + ''.join(alerts) + '</div>' + SWITCH


def inject_inline(path, block):
    raw = path.read_text(encoding='utf-8')
    out, count = re.subn(r'<!--RESET-BOARD-->[\s\S]*?<!--/RESET-BOARD-->',
                      lambda m:'<!--RESET-BOARD-->'+block+'<!--/RESET-BOARD-->', raw)
    if count != 1:
        raise ValueError(f'{path.name} needs one slot, found {count}')
    out=out.replace('最新额度重置与下次预计','个人用量与额度重置').replace('quota resets and next estimates','usage and quota resets')
    if out != raw:
        path.write_text(out, encoding='utf-8')


def event_html(e, now, platforms=()):
    if e.get('pending_review') or not e.get('url'):
        return ''
    reset = rate = ''
    if e.get('id') != 'claude-holiday-2026':  # 通用事件卡（各家重置消息均可录入）
        if visible(e, 'end', now):
            src = anchor(e.get('url'), '官方来源 ↗') if e.get('url') else ''
            provider = next((p for p in platforms if p['id'] == e.get('anchor')), None)
            usage_link = anchor(provider['usage'], '查个人用量 ↗', 'cta') if provider else ''
            return f"""<article id="{notice_target(e)}" {event_attrs(e,'end')}>
  <div class="tag">限时 · 重置消息</div>
  <h2>{escape(e.get('provider','官方'))} 额度重置</h2>
  <p>{escape(e.get('alert') or '')}</p>
  <p class="deadline">消息展示至 {stamp(e['deadline'])}（UTC+8）</p>
  <div class="links">{src}{usage_link}</div>
</article>"""
        return ''
    if visible(e,'end',now):
        reset = f"""<article id="claude-offer" {event_attrs(e,'end')}>
  <div class="tag">限时 · 需手动操作</div>
  <h2>Claude 可用一次重置</h2>
  <p class="deadline">截至 {stamp(e['deadline'])}（UTC+8）</p>
  <p>仅限 {stamp(e['cutoff'])} 前已生效的合资格付费套餐或已加入的合资格席位。免费版、API 和额外用量余额均不适用。</p>
  <p>进入设置 → 用量，确认有重置卡后再使用。可恢复适用的会话和周额度，原刷新时间保持不变。未用到期失效。</p>
  <div class="links">{anchor("https://claude.ai/settings/usage","查我的重置卡 ↗","cta")}{anchor(e['url'],"官方活动规则 ↗")}</div>
</article>"""
    if visible(e,'rate_end',now):
        rate = f"""<aside {event_attrs(e,'rate_end')}><b>Claude 节日用量优惠</b> · 至 {stamp(e['rate_end'])}（UTC+8）<br>符合活动条件的付费用户，适用额度的消耗减半，已用量不会自动清零。API 不参与。{anchor(e['url'],'查看适用套餐 ↗')}</aside>"""
    return reset + rate


def card(p):
    return f"""<section id="{escape(p['id'])}">
      <h2>{escape(p['public_name'])}</h2>
      <p>{escape(p['summary'])}</p><p>{escape(p['instruction'])}</p>
      <div class="links">{anchor(p['usage'],p['cta']+' ↗','cta')}{anchor(p['policy'],'官方规则 ↗')}</div>
    </section>"""


def history(p,now):
    ev=p.get('last_reset') or {}
    src=ev.get('sources') or []
    stamp_day=ev.get('date','')
    if not src or ev.get('pending_review') or not re.fullmatch(r'\d{4}-\d\d-\d\d',stamp_day) or stamp_day>now.date().isoformat():
        return ''
    return '<li>'+escape(stamp_day+' · '+p['public_name']+' · ')+anchor(src[0],'社区记录 ↗')+'</li>'


CSS="""
*{box-sizing:border-box}body{margin:0;background:#f4f7fb;color:#122640;font:15px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif}main{max-width:920px;margin:auto;padding:22px 20px 52px}
nav,.links{display:flex;gap:8px 16px;align-items:center;flex-wrap:wrap}nav{justify-content:space-between;color:#516177;font-size:13px}nav a{font-weight:750}
h1{font-size:clamp(24px,4.6vw,32px);line-height:1.3;margin:24px 0 4px;letter-spacing:-.03em}h2{font-size:19px;line-height:1.4;margin:2px 0 5px}
a{color:#114fa8;text-decoration:underline;text-underline-offset:3px}a:focus-visible{outline:3px solid #c47800;outline-offset:3px}p{margin:5px 0;color:#3b526f}
article,section,aside,details{background:#fff;border:1px solid #dce4ef;border-radius:14px;padding:18px 20px}
article{background:#fff9e8;border-color:#f4d689;margin:18px 0 8px}section{display:flex;flex-direction:column}
section p{flex:0 0 auto}.links{margin-top:auto;padding-top:12px;font-size:14px}.links a,.shortcut{display:inline-flex;align-items:center;min-height:44px}
.cta{background:#155ac1;color:#fff;border-radius:8px;padding:0 16px;text-decoration:none;font-weight:650}
.tag,.deadline{color:#99410b;font-weight:700}.tag{font-size:12px;letter-spacing:.06em}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0}
aside,details{margin-top:10px;font-size:14px;color:#435670}summary{cursor:pointer;font-weight:650}ul{margin-bottom:0;padding-left:18px}li{line-height:2}
[hidden]{display:none!important}@media(max-width:620px){main{padding:14px 12px 32px}.grid{grid-template-columns:1fr}article,section,aside,details{padding:14px}.links{gap:6px 12px}}
"""


def main():
    data=json.loads(DATA.read_text(encoding='utf-8'))
    now=datetime.now(BJ)
    offers=''.join(event_html(e, now, data['platforms']) for e in data['promotions'])
    cards=''.join(card(p) for p in data['platforms'])
    archive=''.join(history(p, now) for p in data['platforms'])
    title='额度重置与个人用量查询 · TokenMost'
    out=f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="查 Codex、Claude、Google Antigravity 和 Grok 的个人额度恢复时间、重置入口与官方活动条件。">
<link rel="canonical" href="https://tokenmost.com/quota-reset.html">
<meta property="og:title" content="{title}"><meta property="og:type" content="website"><meta property="og:image" content="https://tokenmost.com/og-image.png">
<meta name="twitter:card" content="summary_large_image"><style>{CSS}</style></head>
<body><main>
<nav><a href="./">← TokenMost</a><span>规则核对于 {escape(data['updated'])}</span></nav>
<h1>我的额度什么时候恢复？</h1>
<p>查看个人用量、临时重置和官方活动。具体时间以登录后的账户提示为准。</p>
<div>{offers}</div>{SWITCH if offers else ''}
<div class="grid">{cards}</div>
<aside><b>现在就需要文本 API？</b><br>可先试免注册的 BlockRun 公开示例，或用 GitHub 登录 Vikasit 领取 Nova 免费额度。不要在试用服务中提交敏感数据。
<div class="links">{anchor('https://blockrun.ai/free','看免密钥示例 ↗','cta')}{anchor('https://vikasit.ai/inference','查 Nova 日额度 ↗')}<a href="./#listhead">更多免费入口 →</a></div></aside>
<details><summary>历史记录与核对方法</summary><p>以下日期来自社区，按 UTC+8 列出。不能据此确定你的额度是否恢复，或推算下次统一恢复时间。只收录能打开来源的旧记录，尚待确认的快讯不列入官方活动。</p><ul>{archive}</ul></details>
</main></body></html>
"""
    for name in ('index.html','en.html'):
        inject_inline(ROOT/name,inline_strip(data,now,zh=name=='index.html'))
    OUT.write_text(out,encoding='utf-8')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

