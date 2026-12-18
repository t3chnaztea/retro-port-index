// Preserve shared links from the original single-page directory.
function restoreLink() {
  const hash = location.hash.slice(1);
  const result = document.querySelector('#result');
  if (!result) {
    if (/^(q|proof|on|ready|sort)=/.test(hash) || (hash && !document.getElementById(hash) && /^[a-z0-9-]+$/.test(hash))) {
      location.replace('all.html#' + hash);
    }
    return;
  }
  const params = new URLSearchParams(hash);
  const query = (params.get('q') || '').toLowerCase();
  let count = 0;
  for (const card of document.querySelectorAll('article')) {
    card.hidden = !!((query && !card.textContent.toLowerCase().includes(query)) ||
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
