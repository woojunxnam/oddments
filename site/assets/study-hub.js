/* Navigation only: no question or progress-store mutations. */
(() => {
  'use strict';
  const url = new URL(location.href);
  if (['set','question','seed'].some(k => url.searchParams.has(k)) || url.searchParams.get('view') === 'legacy') {
    const next = new URL('legacy.html', url);
    next.search = url.search;
    next.searchParams.delete('view');
    next.hash = url.hash;
    location.replace(next.href);
    return;
  }
  const sections = Array.from(document.querySelectorAll('[data-page]'));
  const tabs = Array.from(document.querySelectorAll('[data-tab]'));
  function route() {
    const requested = location.hash.slice(1);
    if (requested === 'hub-main' && sections.some(s => s.hidden)) return;
    const id = sections.some(s => s.id === requested) ? requested : 'home';
    sections.forEach(s => { s.hidden = s.id !== id; });
    tabs.forEach(a => { if (a.dataset.tab === id) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
    window.scrollTo(0,0);
  }
  const field = document.querySelector('#topic-search');
  const topics = Array.from(document.querySelectorAll('[data-topic]'));
  function filter() {
    const terms = field.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    topics.forEach(t => { const match = terms.every(term => t.dataset.search.toLowerCase().includes(term)); t.hidden = !match; if (match) count++; });
    document.querySelectorAll('[data-topic-group]').forEach(g => { g.hidden = !Array.from(g.querySelectorAll('[data-topic]')).some(t => !t.hidden); });
    document.querySelector('#topic-count').textContent = count + (count === 1 ? ' topic' : ' topics');
    document.querySelector('#no-topics').hidden = count !== 0;
  }
  field.addEventListener('input', filter);
  window.addEventListener('hashchange', route);
  route();
  filter();
})();
