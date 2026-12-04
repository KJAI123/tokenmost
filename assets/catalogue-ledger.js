/* A catalogue scenario is not the verified allowance ledger or an API balance. */
const CatalogueUI = (() => {
  const m = Workbench.msg, f = TokenMath.format;
  const esc = value => String(value ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const nativeAmount = wan => {
    if (document.documentElement.lang.startsWith('zh') && wan>=10000) return (wan/10000).toLocaleString('zh-CN',{maximumFractionDigits:4})+' 亿';
    if (document.documentElement.lang==='en' && wan>=100000) return (wan/100000).toLocaleString('en-US',{maximumFractionDigits:5})+'B';
    return f(wan);
  };
  const range = value => value.low===value.high?f(value.low):f(value.low)+'–'+f(value.high);
  const monthName = month => m(Number(month.slice(5))+' 月',new Intl.DateTimeFormat('en',{month:'long',timeZone:'UTC'}).format(new Date(month+'-01T00:00:00Z')));
  function banner(deals) {
    const now = new Date();
    const monthly = TokenMath.monthlyLedger(deals,now);
    const max = TokenMath.maximumLedger(deals,now,monthly);
    const calendar = TokenMath.calendarLedger(deals,now);
    document.querySelector('#globalBanner .gb-label').textContent = m('未来 30 天 · 免费 Flash 等效用量','Next 30 days · free Flash-equivalent usage');
    document.getElementById('gbNum').textContent = '≈ '+f(max.total);
    const parts = [
      [m('已核原始额度','Verified native allowances'),nativeAmount(monthly.firstMonth)],
      [m('积分与赠金折算','Credit & voucher estimates'),'≈ '+f(max.flash)]
    ];
    if (max.flagshipExtra) parts.push([m('旗舰 3× 净增','Flagship 3× adjustment'),'+'+f(max.flagshipExtra)]);
    if (max.optional.length) parts.push([m('额外达标后的合计','With extra eligibility'),'≈ '+f(max.conditionalTotal)]);
    if (calendar.rows.length) parts.push([monthName(calendar.month)+m('活动全月',' dated offers'),nativeAmount(calendar.total)]);
    document.getElementById('gbBreakdown').innerHTML = parts.map(([label,value])=>'<span>'+label+' <strong>'+value+'</strong></span>').join('');
    document.getElementById('gbEstimate').textContent = m('按 DS V4.1 Flash 高位情景估算','High estimate at DS V4.1 Flash equivalence');
    document.getElementById('globalBanner').title = m('查看活动日期、领取条件与计算明细','View offer dates, eligibility and calculations');
  }
  function calendarSection(deals,calendar) {
    const amount=nativeAmount;
    const rows = calendar.rows.map(({deal,q,term,value,remaining,days})=>{
      const end = term.observed_through || deal.deadline.slice(0,10);
      const note = m(term.note || deal.rule,term.note_en || deal.rule_en || deal.rule);
      const dates = term.start.slice(0,10)+' → '+end+(term.observed_through ? m('（末次核见）',' (last observed)') : '');
      const needsReview = term.observed_through && TokenMath.today()>term.observed_through && calendar.month===TokenMath.today().slice(0,7);
      const remainingText = needsReview ? m('余期待复核','Availability unconfirmed') : m('余期 ','Remaining ')+amount(remaining);
      const formula = q.period==='daily' ? amount(TokenMath.rawTokens(q)/10000)+m('/天 × ','/day × ')+days+m(' 天',' days') : m('单次领取','One claim');
      return '<li><div><a href="'+esc(term.source || deal.url)+'" target="_blank" rel="noopener">'+esc(deal.group || deal.provider)+' ↗</a><small>'+esc(dates+' · '+formula)+'</small><small>'+esc(note)+'</small></div><strong>'+amount(value)+'<small>'+remainingText+'</small></strong></li>';
    });
    const tiers = [];
    for (const deal of deals.filter(d=>d.conditional_tiers && d.published!==false)) {
      for (const tier of deal.conditional_tiers) {
        const note = m(tier.note || deal.rule,tier.note_en || deal.rule_en || deal.rule);
        if (tier.window==='one_time') {
          if (calendar.month<deal.starts_at.slice(0,7) || calendar.month>deal.deadline.slice(0,7)) continue;
          const amount=range({low:tier.token_amount_range[0]/10000,high:tier.token_amount_range[1]/10000});
          tiers.push('<li><div><a href="'+esc(deal.url)+'" target="_blank" rel="noopener">'+esc(deal.group || deal.provider)+' · '+esc(m(tier.label,tier.label_en))+' ↗</a><small>'+esc(note)+'</small></div><strong>'+amount+'<small>'+m('单次额度 · 单列','One claim · shown separately')+'</small></strong></li>');
          continue;
        }
        const promotion = tier.window==='campaign';
        const window = calendar.rows.find(r=>r.deal===deal);
        if (promotion && !window) continue;
        const daily = tier.daily_groups.reduce((a,b)=>a+b,0)/10000;
        const period = promotion?window.days:30;
        tiers.push('<li><div><a href="'+esc(deal.url)+'" target="_blank" rel="noopener">'+esc(deal.group || deal.provider)+' · '+esc(m(tier.label,tier.label_en))+' ↗</a><small>'+tier.daily_groups.map(v=>amount(v/10000)).join(' + ')+m(' / 天',' / day')+' · '+esc(note)+'</small></div><strong>'+amount(daily*period)+'<small>'+ (promotion?m('全月条件档','Full-month tier'):m('按现行规则 × 30 天','Current terms × 30 days'))+'</small></strong></li>');
      }
    }
    const personal = calendar.personal.map(({deal,term,value})=>'<li><div><a href="'+esc(term.source)+'">'+esc(deal.group || deal.provider)+' ↗</a><small>'+esc(m(term.note,term.note_en))+'</small></div><strong>'+amount(value)+'</strong></li>');
    return '<section class="catalogue-overview" aria-label="'+m('自然月账本','Calendar month ledger')+'"><div class="catalogue-title"><div><h3>'+calendar.month+' · '+m('自然月活动账本','Calendar-month offers')+'</h3><p>'+m('北京时间。全月包含已过窗口，余期假设今日额度和可领礼包均未用。只收有日期证据的活动，常规额度另见滚动账本。','Beijing time. Full month includes elapsed windows. Remaining assumes today’s caps and available grants are unused. Dated offers only. Standing allowances appear in the rolling ledger.')+'</p></div><b>'+ (rows.length?amount(calendar.total):m('待核','No dated offers'))+'</b></div>'
      +(calendar.carryIn ? '<p class="calc-note">'+m('其中 '+amount(calendar.carryIn)+' 来自上月开启、当时尚未领取的礼包。若上月已领，本月合计 '+amount(calendar.total-calendar.carryIn)+'。',amount(calendar.carryIn)+' carried over in unclaimed packs. If previously claimed, the full-month subtotal is '+amount(calendar.total-calendar.carryIn)+'.')+'</p>' : '')
      +(rows.length?'<details class="catalogue-detail" open><summary>'+m('本月逐项明细','Itemized offers')+' · '+m('余期 ','Remaining ')+amount(calendar.remaining)+'</summary><ul>'+rows.join('')+'</ul></details>':'')
      +(tiers.length?'<details class="catalogue-detail"><summary>'+m('有条件的额度 · 档位互斥','Conditional allowances · alternative tiers')+'</summary><ul>'+tiers.join('')+'</ul></details>':'')
      +(personal.length?'<details class="catalogue-detail"><summary>'+m('单账号实领记录','Observed on one account')+'</summary><ul>'+personal.join('')+'</ul></details>':'')+'</section>';
  }
  function ledger(deals) {
    const c = TokenMath.catalogue(deals);
    const rows = [...c.rows].sort((a,b)=>b.quota.total-a.quota.total);
    const estimates = [...c.estimates.rows].sort((a,b)=>b.month.typical-a.month.typical);
    const item = (d,value,basis) => '<li><div><a href="'+esc(d.url)+'" target="_blank" rel="noopener">'+esc(d.provider)+' ↗</a>'
      +Workbench.freshness(d)+'<small>'+esc(basis)+'</small></div><strong>'+value+'</strong></li>';
    const now = new Date();
    const monthly = TokenMath.monthlyLedger(deals,now);
    const max = TokenMath.maximumLedger(deals,now,monthly);
    const {creditEstimates,creditValue,flashCredits,otherUsage,withCredits} = monthly;
    const creditItems = (rows,level='typical') => rows.map(e=>{
      const source = e.basis.source_url || e.deal.quota_source_url || e.deal.sources?.find(s=>s.kind==='official')?.url;
      const days = e.period==='daily' || e.period==='weekly' ? e.days+m(' 天',' days') : m('计一次','Counted once');
      const basis = [days,TokenMath.estimateExplain(e.deal,e),e.basis.reviewed_at].filter(Boolean).join(' · ');
      return item({...e.deal,url:source || e.deal.url},'≈ '+f(e.month[level]),basis);
    }).join('');
    const firstByDeal = new Map();
    for (const row of monthly.firstClaimRows) {
      const group = firstByDeal.get(row.deal.id) || [];
      group.push(row);
      firstByDeal.set(row.deal.id,group);
    }
    const termsRow = ({deal,q,days,value},group) => {
      const source = deal.sources?.find(s=>s.kind==='official');
      const rules = document.documentElement.lang.startsWith('zh') ? deal.rule : deal.rule_en || deal.rule;
      const multi = group.length>1;
      const amount = multi ? group.reduce((sum,row)=>sum+row.value,0) : value;
      const terms = multi ? group.map(row=>row.q.model+' '+TokenMath.native(row.q)).join(' · ') : [TokenMath.native(q),q.model].filter(Boolean).join(' · ');
      const basis = [terms, q.period==='daily' ? days+m(' 天',' days') : '', rules].filter(Boolean).join(' · ');
      return item({...deal,url:deal.quota_source_url || source?.url || deal.url},nativeAmount(amount),basis);
    };
    const calendar = TokenMath.calendarLedger(deals,now);
    const archives = [...new Set(deals.filter(d=>d.calendar_window).map(d=>(d.calendar_window.observed_through || d.deadline).slice(0,7)))].filter(month=>month<calendar.month).sort().reverse();
    const archive = archives.map(month=>'<details class="catalogue-detail"><summary>'+month+' · '+m('历史活动账本','Archived offers')+'</summary>'+calendarSection(deals,TokenMath.calendarLedger(deals,now,month))+'</details>').join('');
    const optionItems = max.optional.map(({deal,tier,cap,base,increment,days})=>{
      const note = m(tier.note || deal.rule,tier.note_en || deal.rule_en || deal.rule);
      const terms = tier.window==='one_time' ? m('一次性条件额度','One-time conditional grant')
        : nativeAmount(cap/days)+m('/天 × ','/day × ')+days+m(' 天',' days');
      const formula = base ? m('替代原额度 ','Replaces ')+nativeAmount(base) : m('独立额度','Separate allowance');
      return item(deal,'+'+nativeAmount(increment),[m(tier.label,tier.label_en),terms,formula,note].join(' · '));
    }).join('');
    const walletItems = max.walletRows.map(({deal,q,days,value})=>item(
      {...deal,url:deal.quota_source_url || deal.sources?.find(s=>s.kind==='official')?.url || deal.url},
      '≈ '+f(value),TokenMath.native(q)+(q.period==='daily' ? ' × '+days+m(' 天',' days') : '')+' · '+m('按长上下文换算','Long-context estimate'))).join('');
    const flagshipItems = max.flagshipRows.map(({deal,q,value})=>item(
      {...deal,url:q.flash_equivalent_source || deal.url},
      nativeAmount(value*3),q.model+' · '+nativeAmount(value)+' × 3 = '+nativeAmount(value*3)+m(' Flash 等效 Token',' Flash-equivalent tokens'))).join('');
    return `<section class="catalogue-overview" aria-labelledby="maximumLedgerTitle">
      <div class="catalogue-title"><div><h3 id="maximumLedgerTitle">${m('未来 30 天 · 免费 Flash 等效用量','Next 30 days · free Flash-equivalent usage')}</h3><p>${m('高位估算按每平台一个合资格账号、未使用首领和每天用满计算。活动按剩余有效日计，同一额度池只算一次。','High estimate with one eligible account per platform, unused signup offers and full daily usage. Offers count only for active days, and each shared pool counts once.')}</p></div><b id="maximumLedgerTotal">≈ ${f(max.total)}</b></div>
      <div class="catalogue-parts">
        <div><span>${m('已核验原始额度','Verified native allowances')}</span><b>${nativeAmount(monthly.firstMonth)}</b></div>
        <div><span>${m('积分与赠金折算','Credit & voucher estimates')}</span><b>≈ ${f(max.flash)}</b></div>
        ${max.flagshipExtra?'<div><span>'+m('旗舰 3× 净增','Flagship 3× adjustment')+'</span><b>＋ '+f(max.flagshipExtra)+'</b></div>':''}
      </div>
      ${flagshipItems?`<details class="catalogue-detail" open><summary>${m('旗舰模型 3× 等效明细','Itemized 3× flagship equivalence')}</summary>
        <p class="calc-note">${m('以 DeepSeek V4.1 Flash 为 1×。已确认的非 Flash 旗舰按 3× 作站内用量估算，其他已核原始额度按原值。原始额度已包含一份，合计只加额外两份。积分和赠金继续按各自扣费表或面值折算。','DeepSeek V4.1 Flash is 1×. Confirmed non-Flash flagships use a 3× comparison assumption. Other native allowances keep their face amounts. The total adds two extra shares to the one already in native allowances. Credits and vouchers use their own rates or face values.')}</p>
        <ul>${flagshipItems}</ul></details>`:''}
      ${max.flash?`<details class="catalogue-detail" open><summary>${m('高位折算逐项明细','Itemized high estimates')}</summary>
        <p class="calc-note">${m('优先采用平台的 Flash 官方计费示例。其余按长上下文场景估算：输入与输出 9:1，90% 输入命中缓存，无缓存费率的平台按未命中计。购买力参考按 DeepSeek 空闲价约 ¥0.5062 或 $0.07593/百万。缓存命中量包含反复读取的上下文。','Publisher Flash examples take priority. Other estimates assume long context with 9:1 input/output and a 90% input cache hit rate. Where no cache rate is published, use uncached rates. Purchasing-power equivalents use DeepSeek off-peak rates, about ¥0.5062 or $0.07593 per million. Cached usage includes reused context.')}
          <a href="https://api-docs.deepseek.com/zh-cn/quick_start/pricing/" target="_blank" rel="noopener">${m('官方价表','Official rates')}</a></p>
        ${max.direct.length?`<h4>${m('平台 Flash 指定费率或官方示例','Publisher Flash rates or examples')}</h4><ul>${creditItems(max.direct,'high')}</ul>`:''}
        ${max.reference.length || walletItems?`<h4>${m('积分与赠金购买力参考','Credit and voucher purchasing power')}</h4><ul>${creditItems(max.reference,'high')}${walletItems}</ul>`:''}
      </details>`:''}
      ${optionItems?`<details class="catalogue-detail" open><summary>${m('额外达标后的合计','Total with extra eligibility')} · ≈ ${f(max.conditionalTotal)}</summary>
        <p class="calc-note">${m('假设同时满足下列平台的充值、资格或数据设置条件。同一平台只取适用的最高档；档位替换只加净增量。','Assumes all listed funding, eligibility and data-setting requirements are met. Only the highest applicable tier per platform is used, and only its increment is added.')}</p><ul>${optionItems}</ul></details>`:''}
    </section>`+calendarSection(deals,calendar)+archive+`<section class="catalogue-overview" aria-labelledby="monthlyTitle">
      <div class="catalogue-title"><div><h3 id="monthlyTitle">${m('未来 30 天 · 标准折算参考','Next 30 days · standard estimate')}</h3><p>${m('合计包含各平台的已核验原始额度，以及积分换算的 DeepSeek Flash 用量参考。首领和试用按尚未使用计算，实际权益按各平台规则使用。','Total includes verified native allowances and credit estimates in DeepSeek Flash tokens. First claims and trials are assumed unused. Each offer follows its own platform rules.')}</p></div><b id="rollingWithCredits">${flashCredits.count ? '≈ ' : ''}${nativeAmount(withCredits.typical)}</b></div>
      <div class="catalogue-parts">
        <div><span>${m('常规 · 每 30 天','Recurring · per 30 days')}</span><b>${nativeAmount(monthly.standing)}</b></div>
        <div><span>${m('限时 · 剩余有效日','Promotions · remaining days')}</span><b>${nativeAmount(monthly.limited)}</b></div>
        <div><span>${m('首次领取及新户试用','First claims & new trials')}</span><b>${nativeAmount(monthly.firstClaim)}</b></div>
      </div>
      ${flashCredits.count?`<details class="catalogue-detail" open><summary>${m('已计入的 DS Flash 积分折算','Included credits in DS Flash tokens')} · ≈ ${nativeAmount(flashCredits.month.typical)} · ${flashCredits.count} ${m('个额度池','pools')}</summary>
        <p class="calc-note">${m('合计区间','Total range')} <strong>${range(withCredits)}</strong> · ${m('每个额度池只计一次，优先采用平台的 Flash 扣费规则。','Each pool counts once. Publisher billing for Flash takes priority.')}</p>
        ${creditEstimates.count?`<h4>${m('按平台 DS Flash 扣费折算','Using each platform’s DS Flash billing')} · ≈ ${nativeAmount(creditEstimates.month.typical)}</h4><ul>${creditItems(creditEstimates.rows)}</ul>`:''}
        ${creditValue.count?`<h4>${m('按积分面值或公开售价折算','Using published credit value or price')} · ≈ ${nativeAmount(creditValue.month.typical)}</h4>
          <p class="calc-note">${m('以 DeepSeek V4.1 Flash-1017 空闲价折成等价文本用量。无缓存、输入:输出 3:1，综合每百万 ¥1.75 或 $0.2625。','Equivalent text usage at DeepSeek V4.1 Flash-1017 off-peak prices. Uncached text at 3:1 input/output costs ¥1.75 or $0.2625 per million.')}
            <a href="https://api-docs.deepseek.com/zh-cn/quick_start/pricing/" target="_blank" rel="noopener">${m('人民币价表','CNY pricing')}</a> · <a href="https://api-docs.deepseek.com/quick_start/pricing/" target="_blank" rel="noopener">${m('美元价表','USD pricing')}</a></p>
          <ul>${creditItems(creditValue.rows)}</ul>`:''}
        </details>`:''}
      <details class="catalogue-detail" open><summary>${m('未来 30 天周期额度','Recurring caps over the next 30 days')} · ${nativeAmount(monthly.total)}</summary><ul>${monthly.rows.map(row=>termsRow(row,[row])).join('')}</ul></details>
      <details class="catalogue-detail"><summary>${m('首领与试用明细','First claims and trial terms')} · ${nativeAmount(monthly.firstClaim)}</summary><ul>${[...firstByDeal.values()].map(group=>termsRow(group[0],group)).join('')}</ul></details>
      ${otherUsage.count?`<details class="catalogue-detail"><summary>${m('其他免费用量 · 单独估算','Other free usage · separate estimate')} ≈ ${f(otherUsage.month.typical)}</summary>
      <p class="calc-note">${m('按当前用量假设估算的区间','Range under current usage assumptions')} ${range(otherUsage.month)}。</p>
      <ul>${otherUsage.rows.map(e=>item(e.deal,f(e.month.typical),TokenMath.estimateExplain(e.deal,e))).join('')}</ul></details>`:''}
      </section><section class="catalogue-overview" aria-labelledby="catalogueTitle">
      <div class="catalogue-title"><div><h3 id="catalogueTitle">${m('全站收录 · 首月情景参考','Catalogue · first-month scenario')}</h3><p>${m('含待复核与可调估计；各平台分别领取，不是保证到账量。','Includes pending offers and editable estimates; claimed separately, not guaranteed grants.')}</p></div><b id="catalogueTotal">≈ ${f(c.total.typical)}</b></div>
      <div class="catalogue-parts">
        <div><span>${m('已核验额度参考','Verified allowance reference')}</span><b>${f(c.verified.total)}</b><small>${m('可直接折算的常规权益','Convertible standard offers')}</small></div>
        <div><span>${m('待复核额度参考','Pending allowance reference')}</span><b>${f(c.pending.total)}</b><small>${m('旧记录或尚欠现行证据','Stale or awaiting current evidence')}</small></div>
        <div><span>${m('额度首月估计','Allowance scenarios: first month')}</span><b>${f(c.estimates.month.typical)}</b><small>${c.estimates.count} ${m('个独立池，按活动有效天数','independent pools, active days only')}</small></div>
      </div>
      <p class="catalogue-range">${m('情景区间','Scenario range')} <strong>${range(c.total)}</strong> · <button type="button" data-open-daily-estimates>${m('调整用量估计','Adjust usage estimates')} ↗</button></p>
      <p class="calc-note">${m('参考值 = 已核验 + 待复核 + 情景估计。原始 Token 与 DS Flash 购买力参考混合汇总，不代表同一模型余额；待复核项可能已调整或失效。学生、申请制、付费及随机上限另列。','Reference = verified + pending + allowance scenarios. Mixes native tokens and DS Flash purchasing-power references, not a single-model balance. Pending offers may have changed or ended. Student, application-based, paid and random maximum offers stay separate.')}</p>
      <details class="catalogue-detail"><summary>${m('逐项核对：额度与状态','Itemized allowances and status')} · ${rows.length}</summary><ul>${rows.map(({deal,quota})=>item(deal,f(quota.total),TokenMath.nativeSummary(deal))).join('')}</ul></details>
      <details class="catalogue-detail"><summary>${m('额度估计明细（不与上方重复）','Additional allowance scenarios (no overlap above)')} · ${estimates.length}</summary><ul>${estimates.map(e=>item(e.deal,f(e.month.typical),TokenMath.native(e.quota)+' · '+m('首月估计 ','Month estimate ')+range(e.month))).join('')}</ul></details>
      <details class="catalogue-detail"><summary>${m('尚未计入：不限量、未定额或不适合折算','Not quantified: unlimited, unspecified or non-token offers')} · ${c.unquantified.length}</summary><p class="calc-note">${m('未计入数字不等于没有价值；未公布上限不能当作零或随意补一个 Token 数。音频、生图、工具与算力保留原单位。','Unquantified does not mean valueless. An unpublished cap is neither zero nor a made-up token amount. Audio, images, tools and compute keep native units.')}</p><ul>${c.unquantified.map(d=>item(d,m('另列','Separate'),TokenMath.entries(d).map(TokenMath.native).join(' + ') || (d.value_en && document.documentElement.lang==='en' ? d.value_en : d.summary || d.value))).join('')}</ul></details>
    </section><h3 class="verified-ledger-title">${m('已核验总账 · 常规领取口径','Verified ledger · standard eligibility')}</h3>`;
  }
  return {banner,ledger};
})();
