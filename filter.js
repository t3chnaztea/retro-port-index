// Preserve shared links from the original single-page directory.
function restoreLink() {
  const hash = location.hash.slice(1);
  const result = document.querySelector('#result');
  if (!result) {
    if (!document.querySelector('.tiles')) return;
    if (/^(q|proof|on|ready|sort)=/.test(hash) || (hash && !document.getElementById(hash) && /^[a-z0-9-]+$/.test(hash))) {
      location.replace('all.html#' + hash);
    }
    return;
  }
  const params = new URLSearchParams(hash);
  const query = (params.get('q') || '').toLowerCase();
  let count = 0;
  for (const card of document.querySelectorAll('.catalog tbody tr')) {
    card.hidden = !!((query && !(card.textContent + ' ' + card.dataset.search).toLowerCase().includes(query)) ||
      (params.get('on') && card.dataset.system !== params.get('on')) ||
      (params.get('proof') && card.dataset.kind !== params.get('proof')) ||
      (params.get('ready') === '1' && card.dataset.ready !== '1'));
    if (!card.hidden) count++;
  }
  result.hidden = !hash.includes('=');
  const clear = document.createElement('a');
  clear.href = 'all.html';
  clear.textContent = 'Show all ports';
  result.replaceChildren(count + ' matches · ', clear);
}
restoreLink();
window.addEventListener('hashchange', restoreLink);


const collator = new Intl.Collator('en', {numeric: true, sensitivity: 'base'});
for (const table of document.querySelectorAll('table:has(thead)')) {
  const body = table.tBodies[0];
  const headers = Array.from(table.tHead.rows[0].cells);
  headers.forEach((header, i) => {
    const button = document.createElement('button');
    button.textContent = header.textContent;
    header.replaceChildren(button);
    button.addEventListener('click', () => {
      const asc = header.getAttribute('aria-sort') !== 'ascending';
      headers.forEach(h => h.removeAttribute('aria-sort'));
      header.setAttribute('aria-sort', asc ? 'ascending' : 'descending');
      const sorted = Array.from(body.rows).sort((a,b) =>
        (asc ? 1 : -1) * collator.compare(a.cells[i].textContent, b.cells[i].textContent)
        || collator.compare(a.cells[0].textContent,b.cells[0].textContent));
      body.append(...sorted);
    });
  });
}
