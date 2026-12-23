/* Shared interactions for the two homepages. */
const Workbench = (() => {
  const zh = document.documentElement.lang.startsWith('zh');
  const msg = (cn, en) => zh ? cn : en;
  const locale = msg('zh-CN', 'en-US');
  const el = id => document.getElementById(id);
  const layers = {
    L0: ['clock', msg('限时与折扣', 'Promotions & discounts'), msg('留意活动截止日期和名额', 'Check deadlines and availability')],
    L1: ['repeat', msg('每日可领', 'Daily refresh'), msg('每天重置的额度与权益', 'Credits and perks that reset daily')],
    L2: ['infinity', msg('长期免费', 'Always free'), msg('常设免费档和注册权益', 'Standing free tiers and signup offers')],
    L3: ['stack', msg('其他权益', 'Other perks'), msg('邀请奖励、订阅加成和工具', 'Invites, subscription bonuses and tools')],
    L4: ['stack', msg('申请制权益', 'Application-based offers'), msg('需企业资质、项目审核或开源维护者资格', 'Startup, project review or open-source eligibility required')]
  };
  const expanded = new Set();
  const icon = key => '<svg class="ui-icon" aria-hidden="true"><use href="#tm-' + key + '"/></svg>';

  function groupRows(box) {
    const rows = Object.fromEntries(Object.keys(layers).map(key => [key, []]));
    for (const row of box.querySelectorAll(':scope > article[data-layer]')) {
      const next = row.nextElementSibling;
      rows[row.dataset.layer].push([row, next?.classList.contains('agg-detail') ? next : null]);
    }
    const batch = document.createDocumentFragment();
    for (const [key, [glyph, title, description]] of Object.entries(layers)) {
      if (!rows[key].length) continue;
      const heading = document.createElement('div');
      heading.className = 'layer-head ' + key;
      heading.innerHTML = icon(glyph) + '<h3>' + title + '</h3><p>' + description
        + '</p><span class="layer-count">' + msg(rows[key].length + ' 个平台', rows[key].length + ' platforms') + '</span>';
      batch.append(heading);
      for (const [row, detail] of rows[key]) {
        batch.append(row);
        if (detail) batch.append(detail);
      }
    }
    box.replaceChildren(batch);
  }

  const editorialHosts = new Set(['github.com', 'npmjs.com', 't.me', 'post.smzdm.com', 'aihot.news', 'mp.weixin.qq.com']);

  function logoHostname(value) {
    try {
      const url = new URL(value);
      if (url.protocol === 'https:' || url.protocol === 'http:') return url.hostname.replace(/^www\./, '');
    } catch (_) {
      // The local monogram covers entries without a provider website.
    }
    return '';
  }

  function providerLogo(name, url, variant, alternateUrl, alternateName) {
    const logos = window.LOGOS || {};
    const hostname = logoHostname(url);
    const alternateHost = logoHostname(alternateUrl);
    const hostLogo = host => {
      if (editorialHosts.has(host)) return '';
      const parts=host.split('.');
      while(parts.length>1) {
        const candidate=parts.join('.');
        if (editorialHosts.has(candidate)) return '';
        if (logos[candidate]) return logos[candidate];
        parts.shift();
      }
      return '';
    };
    const local = logos['provider:' + name] || logos['provider:' + alternateName]
      || hostLogo(hostname) || hostLogo(alternateHost);
    const path = typeof local === 'string' && /^assets\/logos\/[\w.-]+\.(?:png|svg|ico|webp)$/i.test(local) ? local : '';
    const initial = name.match(/[\p{L}\p{N}]/u)?.[0]?.toUpperCase() || '·';
    return '<span class="provider-icon provider-icon--' + variant + '" aria-hidden="true">'
      + (path ? '<img src="' + esc(path) + '" alt="" loading="lazy" decoding="async" onload="this.dataset.loaded=\'true\'" onerror="this.remove()">' : '')
      + '<span class="provider-initial" data-initial="' + esc(initial) + '"></span></span>';
  }

  function offerLogo(deal, site, name = deal.provider) {
    if (name === '初创额度') return providerLogo(name, '', 'row');
    return providerLogo(name, site?.url, 'row', deal.url, deal.provider);
  }

  function couponLink(deal) {
    if (deal.placeholder || !deal.url || (!deal.coupon && deal.type !== 'coupon')) return '';
    const code = deal.coupon;
    const label = code ? msg('🎁 券领', 'Coupon') : msg('🔗 折扣链接', 'Get offer');
    const title = code ? msg('查看折扣码与领取方式', 'View coupon and redemption options')
      : msg('打开折扣链接', 'Open discount link');
    const codeAttribute = code ? ' data-redeem-code="' + esc(code) + '"' : '';
    return `<a class="go cgo" href="${esc(safeUrl(deal.url))}" target="_blank" rel="noopener nofollow"${codeAttribute} title="${title}">${label}</a>`;
  }

  function sourceLinks(deal) {
    const explicit = Array.isArray(deal.sources) ? deal.sources : [];
    const links = new Map();
    for (const source of [...explicit, ...TokenMath.entries(deal).filter(q=>TokenMath.rates[q.unit]&&q.convert!==false).map(q=>({url:TokenMath.sources[q.unit],title:msg('折算价格依据','Conversion pricing basis')})), { url: deal.url, title: msg('条目入口', 'Offer page') }]) {
      try {
        const url = new URL(source.url);
        if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password) continue;
        if (!links.has(url.href)) links.set(url.href, source.title || url.hostname);
      } catch (_) { /* Keep the offer readable when an older link is malformed. */ }
    }
    if (!links.size) return '';
    return '<details class="source-links"><summary class="chip">'
      + msg('信源 ', 'Sources ') + links.size
      + '</summary><ul>' + Array.from(links, ([url, label]) =>
        '<li><a href="' + esc(url) + '" target="_blank" rel="noopener nofollow">' + esc(label) + '</a></li>'
      ).join('') + '</ul><p>' + esc(offerValue(deal)) + '</p>'
      + (TokenMath.estimateExplain(deal) ? '<p class="quota-explanation">' + esc(TokenMath.estimateExplain(deal)) + '</p>' : '')
      + (TokenMath.explain(deal) ? '<p class="quota-explanation">' + esc(TokenMath.explain(deal)) + '</p>' : '')
      + (offerNotes(deal) ? '<p>' + esc(offerNotes(deal)) + '</p>' : '') + '</details>';
  }

  function cleanCopy(value) {
    return String(value || '').replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();
  }

  function offerValue(deal) {
    return cleanCopy(zh ? deal.value : deal.value_en || deal.value);
  }

  function shortCopy(value, limit) {
    const text = cleanCopy(value).replace(/^【[^】]+】\s*/, '');
    const parts = text.split(/[；;。]|\s+\|\s+|\s+——\s*/);
    const lead = parts[0].trim();
    if (!lead) return '';
    if (Array.from(lead).length <= limit) return lead;
    const clipped = Array.from(lead).slice(0, limit).join('');
    const wordEnd = clipped.lastIndexOf(' ');
    return (wordEnd > limit * .7 ? clipped.slice(0, wordEnd) : clipped).trimEnd() + '…';
  }

  function headline(deal) {
    return shortCopy(offerValue(deal), msg(67, 108));
  }

  function summary(deal) {
    const rule = zh ? deal.rule : deal.rule_en || deal.rule;
    const notes = zh ? deal.notes : deal.notes_en || deal.notes;
    const editorial = zh ? deal.summary : deal.summary_en;
    return shortCopy(editorial || rule || (notes && !/^(TODO|⚠️)/.test(notes) ? notes : ''), msg(48, 90));
  }

  function groupSummary(best, deals) {
    const lead = summary(best);
    return lead || deals.filter(deal => deal !== best).slice(0, 2)
      .map(deal => shortCopy(offerValue(deal), msg(21, 34))).filter(Boolean).join(' · ');
  }

  function offerNotes(d) {
    const rule = zh ? d.rule : d.rule_en || d.rule;
    const notes = zh ? d.notes : d.notes_en || d.notes;
    return [
      rule && msg('规则：', 'Rules: ') + cleanCopy(rule),
      notes && !/^(TODO|⚠️)/.test(notes) && msg('备注：', 'Notes: ') + cleanCopy(notes),
    ].filter(Boolean).join(' · ');
  }

  function gateLabel(deal) {
    const labels = {
      verify: msg('需实名', 'ID verification'),
      card: msg('需验卡', 'Card verification'),
      student: msg('学生认证', 'Student verification'),
      startup: msg('初创资质', 'Startup eligibility'),
      audit: msg('需审核', 'Application review'),
      oss: msg('开源维护者', 'Open-source maintainers'),
      subscription: msg('需订阅', 'Subscription required'),
    };
    return labels[deal.gate] || deal.gate_label || deal.gate;
  }

  function requiresApplication(deal) {
    return ['startup', 'audit', 'oss'].includes(deal.gate);
  }

  const beijingDay = now => new Date(now.getTime()+8*3600e3).toISOString().slice(0,10);
  function isFeatured(deal, now = new Date()) {
    const date = beijingDay(now);
    const offer = deal.subscription_offer;
    const range = offer?.usage_multiplier;
    const hasUsage = offer?.monthly_usage_limit > 0
      || (Array.isArray(range) && range.length === 2 && range.every(n=>Number.isFinite(n)&&n>0) && range[1]>=range[0]);
    return deal.published !== false && deal.verify_status === 'verified'
      && deal.type === 'pricing_plan' && deal.quota_paid === true
      && /^\d{4}-\d{2}-\d{2}$/.test(deal.featured_until || '') && deal.featured_until >= date
      && TokenMath.phase(deal, now) !== 'expired' && TokenMath.phase(deal, now) !== 'upcoming'
      && offer?.currency === 'USD' && offer.price > 0 && hasUsage
      && (!offer.limit_until || (/^\d{4}-\d{2}-\d{2}$/.test(offer.limit_until) && offer.limit_until >= date));
  }

  function featuredDeals(deals, now = new Date()) {
    const seen = new Set();
    return deals.filter(d=>isFeatured(d,now)).sort((a,b)=>(a.featured_rank||99)-(b.featured_rank||99))
      .filter(d=>{const key=d.group||d.provider;if(seen.has(key))return false;seen.add(key);return true;}).slice(0,3);
  }

  function pinnedInvites(deals, now = new Date()) {
    const invites = deals.filter(deal => deal.published !== false && deal.pinned_invite_rank > 0
      && !deal.placeholder && /^https:\/\//i.test(deal.url || '')
      && TokenMath.phase(deal, now) === 'active')
      .sort((a,b) => a.pinned_invite_rank - b.pinned_invite_rank);
    if (!invites.length) return '';
    return '<section class="pinned-invites" aria-labelledby="pinnedInviteTitle">'
      +'<div class="layer-head featured-heading">'+icon('bookmark')
      +'<h3 id="pinnedInviteTitle">'+msg('置顶优惠与邀请链接','Pinned offers and invites')+'</h3></div>'
      +'<div class="pinned-invite-list">'
      +invites.map(deal => {
        const isInvite = deal.via === 'invite';
        const linkLabel = isInvite ? msg('邀请链接','Invite link') : msg('折扣链接','Get offer');
        const accessibleLabel = isInvite
          ? msg('打开 '+deal.provider+' 邀请链接','Open '+deal.provider+' invite link')
          : msg('打开 '+deal.provider+' 折扣链接','Open '+deal.provider+' offer');
        return `<div class="pinned-invite">
        <div class="pinned-invite-text">
          <b>${esc(deal.provider)}</b>
          ${deal.invite_code ? '<span class="chip">'+msg('邀请码 ','Code ')+esc(deal.invite_code)+'</span>' : ''}
          <p>${esc(isInvite ? summary(deal) : headline(deal))}</p>
        </div>
        <div class="r-ops"><a class="go cgo" href="${esc(deal.url)}" target="_blank" rel="noopener nofollow sponsored"
          aria-label="${esc(accessibleLabel)}">${linkLabel}</a></div>
      </div>`;
      }).join('')+'</div></section>';
  }

  /* 公网 IP 标注（v2.34 老板令，与聚合页 build_seo 六态口径一致） */
  function netChip(deal) {
    if (deal.category !== 'freecloud' || !deal.net) return '';
    const map = {
      'yes': ['🌐', msg('独立公网 IP', 'Public IP')],
      'port_forward': ['🔌', msg('端口/域名发布', 'Port/domain published')],
      'api': ['🔗', msg('平台 API（无主机）', 'API only, no host')],
      'domain': ['🏷️', msg('域名服务（无主机）', 'Domain only')],
      'none': ['🚫', msg('无公网入口', 'No public entry')],
      'no': ['💸', msg('公网 IP 另付', 'Public IP billed extra')]
    };
    const v = map[deal.net];
    if (!v) return '';
    const tone = deal.net === 'yes' ? ' style="color:var(--accent);border-color:var(--accent)"'
      : (deal.net === 'no' || deal.net === 'none') ? ' style="color:var(--muted)"' : '';
    return `<span class="chip net-chip"${tone}>${v[0]} ${v[1]}</span>`;
  }
  function featuredHeading(count) {
    return '<div class="layer-head featured-heading">'+icon('bookmark')+'<h3>'
      +msg('补贴推荐 · 付费', 'Featured subsidy · paid')+'</h3><p>'
      +msg('精选补贴套餐，需付费订阅', 'Selected subsidized plans; subscription required')+'</p>'
      +'<span class="layer-count">'+esc(count)+msg(' 个推荐',' picks')+'</span></div>';
  }

  /* 好领优先（v2.34）：最快领到真正免费、易用的 Token——已核验在效 + 常规注册即可开 Key 的免费文本大模型 API。
     硬排除：付费/订阅/券码/避雷/信息类、中转与算力/云主机、申请制与邀请与有条件领取、非文本工具、内部信源。
     软分：无门槛>实名、可持续刷新、无紧迫截止、近核验、额度参考；官方直领样例（每日复核过的入口）单独加权。 */
  const EASY_DIRECT = new Set(['blockrun-free-models','vikasit-nova-free','groq-free','openrouter-free','sambanova-free','cloudflare-workers-ai-free','google-ai-studio']);
  function isEasyClaim(deal, now = new Date()) {
    if (deal.published === false || deal.verify_status !== 'verified') return false;
    if (['paid_discount','pricing_plan','coupon','warning','subscription_bonus','info','tool_integration'].includes(deal.type)) return false;
    if (['intel_source','freecloud','compute'].includes(deal.category)) return false;
    if (deal.category==='reseller' && !['blockrun-free-models','openrouter-free'].includes(deal.id)) return false;
    if (['card','subscription','startup','audit','oss'].includes(deal.gate)) return false;
    if (deal.via === 'invite' || deal.quota_paid || deal.quota_conditional || deal.pinned_invite_rank) return false;
    if (TokenMath.phase(deal, now) !== 'active') return false;
    if (!/^https:\/\//i.test(deal.url || '')) return false;
    if (deal.gate || ['student','limited_promo','signup_bonus','invite_bonus'].includes(deal.type)) return false;
    // 国内官方/MaaS/Agent 的积分类权益（无 API 但积分量大）按老板令 12-24 进好领池
    const cnCredits = deal.region === 'cn' && ['official_cn','maas','agent'].includes(deal.category);
    if (deal.api_via !== 'api' && deal.type !== 'free_model' && !cnCredits) return false;
    const t = (deal.value||'')+' '+(deal.value_en||'')+' '+(deal.rule||'');
    if (/生图|文生图|图像生成|视频|语音|TTS|绘画|音乐|配音|image generation|video model|speech|voice clone/i.test(t)) return false;
    if (/云服务器|云主机|主机|部署|serverless|GPU|算力|沙盒|sandbox|dedicated/i.test(t)) return false;
    return true;
  }
  function easeScore(deal, now = new Date()) {
    let s = 0;
    if (EASY_DIRECT.has(deal.id)) s += 24;
    if(deal.id==='blockrun-free-models' && deal.url==='https://blockrun.ai/free') s+=30;
    if(deal.id==='vikasit-nova-free') s+=18;
    if(deal.id==='groq-free') s+=12;
    if(deal.id==='openrouter-free') s+=8;
    if(deal.id==='sambanova-free') s+=7;
    if (!deal.gate) s += 6; else s -= 4;
    if (deal.cadence === 'daily') s += 3; else if (deal.cadence === 'monthly') s += 2;
    if (!deal.deadline || String(deal.deadline).startsWith('长期')) s += 2;
    if (deal.region === 'cn' && ['official_cn','maas','agent'].includes(deal.category)) s += 8; // 国内大额积分类前移（老板令 12-24）
    let v = 0;
    try { v = TokenMath.quota(deal, now).total || 0; } catch (_) {}
    s += Math.min(6, Math.log10(1 + v));
    const days = (Date.now() - Date.parse(deal.verified_at)) / 864e5;
    if (Number.isFinite(days)) s += Math.max(0, 4 - Math.floor(days / 7));
    if (deal.difficulty === 1) s += 1;
    return s;
  }
  function bestEase(ds, now = new Date()) {
    return Math.max(...ds.map(d => (isEasyClaim(d, now) ? 100 : 0) + easeScore(d, now)), 0);
  }
  function quickTest(deals, show) {
    const deal = deals.find(d => d.id==='blockrun-free-models' && d.url==='https://blockrun.ai/free');
    const host = document.querySelector('.market-hero .stats');
    let bar = el('tm-quick-test');
    if (!host || !show || !deal || !isEasyClaim(deal)) {
      if (bar) bar.remove();
      return;
    }
    if (bar) return;
    bar = document.createElement('div');
    bar.id='tm-quick-test';
    bar.style.cssText='display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 10px;padding:7px 12px;background:#ecfdf5;color:#124433;font-size:13px;text-align:left';
    const link = document.createElement('a');
    link.href=deal.url;link.target='_blank';link.rel='noopener noreferrer';
    link.style.cssText='display:grid;align-content:center;min-height:44px;color:#065f46;font-weight:700;line-height:1.45';
    link.textContent=msg('BlockRun 免费示例 ↗','BlockRun free API ↗');
    const tag=document.createElement('small');
    tag.style.cssText='font-weight:500;color:#164a3c;font-size:12px';
    tag.textContent=msg('免注册 · 免密钥 · 有速率限制','No key or signup · Rate limited');
    link.append(tag);
    const button=document.createElement('button');
    button.type='button';button.style.cssText='border:0;background:#08604d;color:#fff;min-height:44px;padding:0 13px;border-radius:9px;font:inherit;font-weight:650;cursor:pointer';
    button.textContent=msg('复制 cURL','Copy cURL');
    const note=document.createElement('div');
    note.style.cssText='flex-basis:100%;min-width:0;line-height:1.5'; note.hidden=true;
    const status=document.createElement('span');status.setAttribute('role','status');
    const code=document.createElement('textarea');code.readOnly=true;code.rows=4;
    code.style.cssText='width:100%;margin-top:6px;color:#152d34;background:#fff;border:1px solid #bedad0;border-radius:7px;display:block;font:12px/1.4 monospace;padding:6px;overflow-wrap:anywhere';
    code.setAttribute('aria-label',msg('免密钥试用指令','Sample command'));
    const payload={model:'nvidia/nemotron-3.5-lightning',messages:[{role:'user',content:'Only output the integer result of 7 + 5.'}]};
    code.value="curl -q -sS --max-time 30 https://blockrun.ai/api/v1/chat/completions -H 'Content-Type: application/json' -d '"+JSON.stringify(payload)+"'";
    note.append(status,code);bar.append(link,button,note);host.before(bar);
    button.addEventListener('click',async()=>{
      note.hidden=false;
      try{
        await navigator.clipboard.writeText(code.value);
        status.textContent=msg('已复制。在 macOS 或 Linux 终端运行，查看回答是否为 12。','Copied. Run in a macOS or Linux terminal and look for 12 in the reply.');
      }catch(_){
        status.textContent=msg('请手动复制到 macOS 或 Linux 终端，查看回答是否为 12。','Copy manually into a macOS or Linux terminal and look for 12 in the reply.');
        code.focus();code.select();
      }
    });
  }

  function easyClaimHeading(count) {
    return '<div class="layer-head easy-claim">'+icon('check')+'<h3>'
      +msg('好领优先 · 免费 API', 'Free APIs · Quick start')+'</h3><p>'
      +msg('先看免注册示例和免费 API。按模型、限速和刷新周期选。',
           'Start with no-key examples and free APIs. Check the model, rate limits and renewal terms.')
      +'</p><span class="layer-count">'+esc(count)+msg(' 个平台',' platforms')+'</span></div>';
  }

  function subscriptionCell(deal) {
    if (!isFeatured(deal)) return '';
    const offer = deal.subscription_offer;
    const price = offer.intro_price || offer.price;
    const usage = offer.monthly_usage_limit > 0
      ? '$'+offer.monthly_usage_limit.toLocaleString(locale)+msg(' 月用量上限',' monthly usage cap')
      : msg('官方 ', 'Official ')+offer.usage_multiplier.join('–')+msg(' 倍用量','× usage');
    return '<span class="quota-value"><span class="num">$'+esc(price)
      +msg(offer.intro_price?' 首月':'/月',offer.intro_price?' first mo':'/mo')+'</span>'
      +(offer.intro_price?'<span class="unit">'+msg('续费 $','Then $')+esc(offer.price)+msg('/月','/mo')+'</span>':'')
      +'<span class="unit">'+esc(offer.model)+'</span><span class="unit quota-native">'+esc(usage)+'</span></span>';
  }
  let featuredDay = beijingDay(new Date());
  setInterval(() => {
    const next = beijingDay(new Date());
    if (next === featuredDay) return;
    featuredDay = next;
    if (document.querySelector('.featured-offer') && typeof window.render === 'function') window.render();
  },60000);

  function timing(d) {
    const formatInstant = value => new Intl.DateTimeFormat(locale,{timeZone:'Asia/Shanghai',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}).format(new Date(value))+msg(' 北京时间',' GMT+8');
    if (TokenMath.phase(d) === 'upcoming') return '<span class="offer-timing" title="'+esc(d.starts_at)+'">'+esc(formatInstant(d.starts_at))+msg(' 开始',' starts')+'</span>';
    if (isFeatured(d)) return d.subscription_offer.limit_until
      ? '<span class="offer-deadline">'+msg('提额至 ', 'Boost until ')+esc(d.subscription_offer.limit_until)+'</span>'
      : '<span class="offer-timing">'+msg('月度订阅','Monthly subscription')+'</span>';
    if (d.deadline && !String(d.deadline).startsWith('长期')) {
      const date = String(d.deadline);
      return '<span class="offer-deadline" title="' + esc(date) + '">'
        + esc(/^\d{4}-\d{2}-\d{2}T/.test(date) && Number.isFinite(Date.parse(date)) ? formatInstant(date) : date) + '</span>';
    }
    const label = d.cadence === 'monthly' ? msg('每月刷新', 'Monthly reset')
      : d.cadence === 'daily' ? msg('每日额度', 'Daily allowance')
      : (d.deadline || d.type === 'free_tier' || d.via === 'free') ? msg('长期', 'Ongoing') : '';
    return label ? '<span class="offer-timing">' + label + '</span>' : '';
  }

  function freshness(d) {
    const date = Date.parse(d.verified_at);
    const title = Number.isFinite(date) ? new Date(date).toLocaleDateString(locale) : '';
    const days = Math.max(0, Math.floor((Date.now() - date) / 864e5));
    const badge = (tone, text) => '<span class="badge ' + tone + '" title="' + esc(title) + '">' + text + '</span>';
    if (TokenMath.phase(d) === 'expired') return badge('b-red', msg('已失效', 'Expired'));
    if (d.verify_status !== 'verified' || !Number.isFinite(date)) return badge('b-amber', msg('待复核', 'Needs review'));
    if (d.quota_basis === 'claimed_pack') return badge('b-green', msg('已领实测', 'Claim tested'));
    if (days === 0) return badge('b-green', d.verify_by === 'auto' ? msg('自动核验', 'Auto-checked') : msg('近 24 小时核验', 'Verified in 24h'));
    return badge(days < 7 ? 'b-green' : 'b-amber', msg(days + ' 天前', days + (days === 1 ? ' day ago' : ' days ago')));
  }

  function claimLabel(deal) {
    if (deal.type === 'paid_discount') return requiresApplication(deal) ? msg('查看申请', 'View application') : msg('查看价格', 'View pricing');
    if (deal.claim_status !== 'window_unconfirmed') return '';
    return TokenMath.phase(deal) === 'expired' ? msg('查看历史', 'View history') : msg('查看入口', 'View entry');
  }

  function claimNotice(deal) {
    if (deal.claim_status !== 'window_unconfirmed' || TokenMath.phase(deal) === 'expired') return '';
    return '<span class="badge b-amber">' + msg('新领取待核', 'New claims unconfirmed') + '</span>';
  }

  // Recompute only when a timed offer changes phase; a tab opened before 19:00
  // must not keep its upcoming state after the activity starts.
  let timedSignature = null;
  function refreshTimedOffers() {
    if (typeof DEALS === 'undefined' || !DEALS.length) return;
    const localDay = new Date(Date.now()+8*3600000).toISOString().slice(0,10);
    const next = localDay+'|'+DEALS.filter(d=>d.starts_at || /^\d{4}-\d{2}-\d{2}T/.test(d.deadline || '')).map(d=>d.id+':'+TokenMath.phase(d)).join('|');
    if (next === timedSignature) return;
    const initialized = timedSignature !== null;
    timedSignature = next;
    if (!initialized) return;
    if (typeof window.render === 'function') window.render();
    if (typeof window.calcGlobalBanner === 'function') window.calcGlobalBanner();
    if (typeof window.refreshWorkbenchNews === 'function') window.refreshWorkbenchNews();
    if (typeof window.sumRender === 'function' && el('sumPanel')?.classList.contains('open')) window.sumRender();
    if (typeof DailyEstimateUI !== 'undefined') DailyEstimateUI.refresh();
  }
  setInterval(refreshTimedOffers,1000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)refreshTimedOffers();});

  function matches(deal, query) {
    const terms = query.toLowerCase().split(/\s+/);
    const corpora = [deal.provider, deal.group, deal.value, deal.rule, deal.notes, deal.id,
      deal.value_en, deal.rule_en, deal.notes_en,
      deal.url, ...(Array.isArray(deal.sources) ? deal.sources.flatMap(s => [s?.title, s?.url]) : [])
    ].filter(Boolean).join(' ').toLowerCase();
    return terms.every(term => corpora.includes(term));
  }

  const groupLabel = (open, count) => open ? msg('收起信源', 'Hide sources')
    : msg('展开 ' + count + ' 条', 'View ' + count + ' offers');

  function toggleGroup(button) {
    const detail = button.closest('article').nextElementSibling;
    if (!detail?.classList.contains('agg-detail')) return;
    const open = detail.classList.toggle('open');
    if (open) expanded.add(button.dataset.agg);
    else expanded.delete(button.dataset.agg);
    button.setAttribute('aria-expanded', String(open));
    button.textContent = groupLabel(open, button.dataset.count);
  }

  function updateFilters(cat, sort, count) {
    el('cards').setAttribute('aria-busy', 'false');
    el('resultCount').textContent = msg(count + ' 条情报', count + (count === 1 ? ' offer' : ' offers'));
    el('tabs').querySelectorAll('button[data-cat]').forEach(button => {
      const active = button.dataset.cat === cat;
      button.classList.toggle('active', active);
      button.setAttribute('aria-pressed', String(active));
    });
    el('listhead').querySelectorAll('button[data-sort]').forEach(button => {
      const active = button.dataset.sort === sort;
      const label = button.dataset.sort === 'tokens' ? msg('额度/估算', 'Credits/est.') : button.dataset.sort === 'easy' ? msg('好领', 'Easy claim') : msg('核验', 'Verification');
      button.classList.toggle('on', active);
      button.setAttribute('aria-pressed', String(active));
      button.textContent = label + (active ? ' ↓' : ' ↕');
    });
  }

  const ticker = el('newsTicker');
  const newsItems = el('ntkItems');
  const newsViewport = ticker.querySelector('.ntk-scroll');
  const newsToggle = ticker.querySelector('[data-news-toggle]');
  const newsSteps = ticker.querySelectorAll('[data-news-step]');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const newsInterval = 6000;
  let news = [], newsIndex = 0, newsTimer;
  let userRotation = null, newsHovered = false;

  function showNews(animate = false) {
    const item = news[newsIndex];
    if (item) {
      const line = document.createElement('span');
      line.className = animate ? 'ntk-item ntk-enter' : 'ntk-item';
      const title = document.createElement('b');
      title.textContent = item.title;
      line.append(title, ' · ' + item.text);
      line.title = item.title + ' · ' + item.text;
      newsItems.replaceChildren(line);
    } else {
      newsItems.textContent = msg('暂无更新', 'No updates yet');
    }
  }

  function rotationEnabled() {
    return userRotation ?? !reducedMotion.matches;
  }

  function scheduleNews(focused = ticker.contains(document.activeElement)) {
    clearTimeout(newsTimer);
    const enabled = newsToggle && rotationEnabled();
    const canRotate = enabled && news.length > 1 && !newsHovered && !focused && !document.hidden;
    if (newsToggle) {
      const label = enabled ? msg('暂停动态轮播', 'Pause news rotation') : msg('播放动态轮播', 'Play news rotation');
      newsToggle.dataset.playing = String(enabled);
      newsToggle.setAttribute('aria-label', label);
      newsToggle.title = label;
    }
    newsViewport.setAttribute('aria-live', canRotate ? 'off' : 'polite');
    if (canRotate) {
      newsTimer = setTimeout(() => {
        stepNews(1);
        scheduleNews();
      }, newsInterval);
    }
  }

  function stepNews(step) {
    newsIndex = (newsIndex + step + news.length) % news.length;
    showNews(true);
  }

  function setNews(items) {
    const current = news[newsIndex];
    const index = items.findIndex(item => item.title === current?.title && item.text === current?.text);
    news = items;
    newsIndex = Math.max(0, index);
    if (newsToggle) newsToggle.disabled = news.length < 2;
    newsSteps.forEach(button => button.disabled = news.length < 2);
    scheduleNews();
    if (index === -1) showNews();
  }
  function refreshNews(deals, production) {
    const fallback = deals.filter(d => d.published !== false && TokenMath.phase(d) !== 'expired' && d.category !== 'intel_source')
      .sort((a, b) => new Date(b.verified_at) - new Date(a.verified_at)).slice(0, 6)
      .map(d => ({title:d.provider, text:zh ? d.value : d.value_en || d.value}));
    setNews(fallback);
    if (production) fetch('/api/news?lang=' + msg('zh','en')).then(r => r.ok ? r.json() : null).then(payload => {
      if (Array.isArray(payload?.items) && payload.items.length) {
        setNews(payload.items.slice(0, 12).map(n => ({title:n.source || msg('资讯','News'), text:n.title || ''})));
      }
    }).catch(() => {});
  }
  ticker.addEventListener('click', event => {
    if (event.target.closest('[data-news-toggle]')) {
      userRotation = !rotationEnabled();
      scheduleNews();
      return;
    }
    const button = event.target.closest('[data-news-step]');
    if (!button || news.length < 2) return;
    stepNews(Number(button.dataset.newsStep));
    scheduleNews();
  });
  ticker.addEventListener('pointerenter', event => {
    if (event.pointerType === 'touch') return;
    newsHovered = true;
    scheduleNews();
  });
  ticker.addEventListener('pointerleave', event => {
    if (event.pointerType === 'touch') return;
    newsHovered = false;
    scheduleNews();
  });
  ticker.addEventListener('focusin', () => scheduleNews(true));
  ticker.addEventListener('focusout', event => scheduleNews(ticker.contains(event.relatedTarget)));
  document.addEventListener('visibilitychange', () => scheduleNews());
  reducedMotion.addEventListener('change', () => scheduleNews());
  document.addEventListener('keydown', event => {
    if (event.key !== '/' || event.metaKey || event.altKey || event.ctrlKey || event.defaultPrevented
      || event.target.closest('input, textarea, select, [contenteditable]') || document.querySelector('[role="dialog"].open,#vault.open')) return;
    event.preventDefault();
    el('search').focus();
  });

  return {msg, locale, quickTest, groupRows, providerLogo, offerLogo, couponLink, sourceLinks, offerNotes, offerValue, headline, summary, groupSummary, gateLabel, requiresApplication, isFeatured, featuredDeals, pinnedInvites, featuredHeading, bestEase, netChip, easyClaimHeading, isEasyClaim, easeScore, subscriptionCell, timing, freshness, claimLabel, claimNotice, matches, expanded, groupLabel, toggleGroup, updateFilters, refreshNews};
})();
