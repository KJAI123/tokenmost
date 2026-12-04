(() => {
  const input = document.getElementById('qt-search');
  if (!input) return;
  const isEnglish = document.documentElement.lang === 'en';
  const collator = new Intl.Collator(document.documentElement.lang, {numeric: true, sensitivity: 'base'});
  const sections = [...document.querySelectorAll('[data-quota-group]')];
  const groups = sections.map(section => {
    const body = section.querySelector('tbody');
    const rows = [...body.rows];
    const index = rows.map(row => ({
      row, text: row.textContent.normalize('NFKC').toLocaleLowerCase(),
      deadline: Date.parse(row.dataset.ends),
    }));
    return {section, body, rows, index, count: section.querySelector('[data-qt-count]')};
  });
  const result = document.getElementById('qt-result');
  const empty = document.getElementById('qt-empty');

  function filter() {
    const now = Date.now();
    const terms = input.value.trim().normalize('NFKC').toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const {section, index, count} of groups) {
      let matched = 0;
      for (const {row, text, deadline} of index) {
        row.hidden = now >= deadline || !terms.every(term => text.includes(term));
        if (!row.hidden) matched += 1;
      }
      section.hidden = !matched;
      count.textContent = isEnglish ? `${matched} offers` : `${matched} 条权益`;
      total += matched;
    }
    result.textContent = isEnglish ? `${total} results` : `${total} 条结果`;
    empty.hidden = total !== 0;
  }

  function compare(a, b, column) {
    const x = a.cells[column], y = b.cells[column];
    if (column === 1) {
      const unit = collator.compare(x.dataset.unit || '', y.dataset.unit || '');
      if (unit) return unit;
      if (x.dataset.amount && y.dataset.amount) return Number(x.dataset.amount) - Number(y.dataset.amount);
    }
    return collator.compare(x.textContent, y.textContent);
  }

  for (const {section, body, rows, count} of groups) {
    count.hidden = false;
    for (const button of section.querySelectorAll('[data-qt-sort]')) {
      button.disabled = false;
      button.addEventListener('click', () => {
        const th = button.closest('th');
        const ascending = th.getAttribute('aria-sort') !== 'ascending';
        section.querySelector('[aria-sort]')?.removeAttribute('aria-sort');
        th.setAttribute('aria-sort', ascending ? 'ascending' : 'descending');
        const column = Number(button.dataset.qtSort);
        body.append(...[...rows].sort((a, b) => (ascending ? 1 : -1) * compare(a, b, column)));
      });
    }
  }
  input.closest('[data-qt-controls]').hidden = false;
  input.addEventListener('input', filter);
  window.addEventListener('pageshow', filter);
  filter();

  const ledger = document.getElementById('flash-equivalent');
  fetch('./deals.json',{cache:'no-cache'}).then(response => {
    if (!response.ok) throw new Error('Quota data unavailable');
    return response.json();
  }).then(deals => {
    const now = new Date();
    const monthly = TokenMath.monthlyLedger(deals,now);
    const {total,flash,flagshipExtra} = TokenMath.maximumLedger(deals,now,monthly);
    const values = {native:monthly.firstMonth,credit:flash,extra:flagshipExtra};
    for (const cell of ledger.querySelectorAll('[data-qt-value]')) {
      cell.textContent = TokenMath.format(values[cell.dataset.qtValue]);
    }
    ledger.querySelector('[data-qt-total]').textContent = '≈ ' + TokenMath.format(total);
    ledger.hidden = false;
  }).catch(() => { /* The rule tables remain available without live totals. */ });
})();
