// Only self-review flags. Scored attempts stay in the original engines.
const get = id => document.getElementById(id);
const flagPrefix = 'oddments.mpje.learn.flag.';
const key = (article, revision) => flagPrefix + article.id + '@' + revision;
function reviewIndex() {
  const flags = new Map();
  for (let i = 0; i < localStorage.length; i++) {
    const name = localStorage.key(i);
    if (!name?.startsWith(flagPrefix)) continue;
    const value = localStorage.getItem(name);
    if (!['missed', 'unsure'].includes(value)) continue;
    const split = name.lastIndexOf('@');
    if (split <= flagPrefix.length || split === name.length - 1) continue;
    const id = name.slice(flagPrefix.length, split);
    if (!flags.has(id)) flags.set(id, new Map());
    flags.get(id).set(name.slice(split + 1), value);
  }
  return flags;
}
function button(text, click) {
  const node = document.createElement('button');
  node.type = 'button';
  node.textContent = text;
  node.onclick = click;
  return node;
}
function enhance(article, revision) {
  const details = article.querySelector('details');
  const flag = key(article, revision);
  const status = document.createElement('p');
  status.setAttribute('role', 'status');
  function refresh() {
    try {
      const value = localStorage.getItem(flag);
      status.textContent = value ? 'Review flag · ' + value : 'No review flag';
    } catch { status.textContent = 'Review flags unavailable on this device.'; }
  }
  for (const [value, label] of [['missed','I missed this'], ['unsure','Uncertain'], ['', 'Clear flag']]) {
    details.append(' ', button(label, () => {
      try {
        if (value) localStorage.setItem(flag, value);
        else localStorage.removeItem(flag);
        refresh();
      } catch { status.textContent = 'Could not save review flag.'; }
    }));
  }
  details.addEventListener('toggle', refresh);
  details.append(status);
  const choices = article.querySelectorAll(':scope > ol > li');
  choices.forEach((li, i) => {
    const label = document.createElement('label');
    const input = document.createElement('input');
    input.type = 'checkbox';
    input.setAttribute('aria-label', String.fromCharCode(65+i) + '. ' + li.textContent);
    label.append(input, ' ', ...li.childNodes);
    li.append(label);
  });
  for (const link of details.querySelectorAll('a')) {
    if (link.hash === '#' + article.id) link.addEventListener('click', () => reset(article));
  }
}
function reset(article) {
  article.querySelector('details').open = false;
  article.querySelectorAll('input').forEach(el => { el.checked = false; });
}
const reader = document.querySelector('main[data-unit-id]');
if (reader) {
  for (const article of reader.querySelectorAll('#quiz article[id], #cases article[id]')) {
    enhance(article, reader.dataset.revision);
  }
} else if (get('workshop')) {
  const scope = get('round-scope'), filter = get('round-filter'), start = get('round-start');
  const next = get('round-next'), host = get('round-item'), status = get('round-status');
  const units = [...scope.options].map(o => o.value).filter(id => /^C\d\d\.\d\d$/.test(id));
  const cache = new Map();
  async function load(id) {
    if (cache.has(id)) return cache.get(id);
    const response = await fetch('learn/' + id + '.html');
    if (!response.ok) throw Error(id);
    const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
    const revision = doc.querySelector('main[data-unit-id="' + id + '"]').dataset.revision;
    const rows = [...doc.querySelectorAll('#quiz article[id], #cases article[id]')].map(article =>
      ({id, article, revision, doc}));
    if (!rows.length) throw Error(id);
    cache.set(id, rows);
    return rows;
  }
  function shuffle(list) {
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i+1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    return list;
  }
  let round = [], index = 0, earlier = null;
  function show() {
    const {id, article, revision, doc} = round[index];
    const item = article.cloneNode(true);
    const details = item.querySelector('details');
    const anchor = details.querySelector('a').hash;
    const source = doc.getElementById(anchor.slice(1));
    const link = document.createElement('a');
    link.href = 'learn/' + id + '.html' + anchor;
    link.textContent = 'Open ' + id + ' lesson';
    link.target = '_blank';
    link.rel = 'noopener';
    details.querySelectorAll('a').forEach(a => a.remove());
    const note = document.createElement('details');
    const summary = document.createElement('summary');
    summary.textContent = 'Review · ' + source.querySelector('h2').textContent;
    note.append(summary);
    source.querySelectorAll('p').forEach(p => note.append(p.cloneNode(true)));
    note.append(link);
    const related = cache.get(id).filter(row => row.article.id !== article.id &&
      row.article.querySelector('details a').hash === anchor);
    if (related.length) note.append(' ', button('Practice this decision (' + related.length + ')', () => {
      round = shuffle(related);
      index = 0;
      earlier = null;
      show();
      host.querySelector('input').focus();
    }));
    details.append(note, button('Retry', () => {
      note.open = false;
      reset(item);
      item.querySelector('input').focus();
    }));
    item.querySelector('h3').textContent = item.querySelector('h3').textContent.replace(/^\d+\. /, '');
    enhance(item, revision);
    host.replaceChildren(item);
    status.textContent = id + ' · ' + (index+1) + ' of ' + round.length + ' · Study Preview';
    if (earlier) {
      const old = [...earlier.get(article.id)].filter(([rev]) => rev !== revision);
      status.textContent += ' · Earlier flags: ' + [...new Set(old.map(([, value]) => value))].join(', ') +
        '. Showing the current case. Flag changes affect this revision only.';
    }
    next.hidden = false;
    next.textContent = index + 1 === round.length ? 'Finish round' : 'Next case';
    status.scrollIntoView({block:'nearest'});
  }
  next.onclick = () => {
    if (++index < round.length) show();
    else {
      host.replaceChildren();
      next.hidden = true;
      status.textContent = 'Round complete. Choose Missed or Uncertain to revisit flagged cases.';
      start.focus();
    }
  };
  start.onclick = async () => {
    host.replaceChildren();
    next.hidden = true;
    start.disabled = scope.disabled = filter.disabled = true;
    status.textContent = 'Loading study cases…';
    try {
      const groups = await Promise.all(units.filter(id => id.startsWith(scope.value)).map(load));
      earlier = filter.value === 'earlier' ? reviewIndex() : null;
      const pools = groups.map(rows => shuffle(rows.filter(({article, revision}) => {
        if (!filter.value) return true;
        if (filter.value === 'new') return /^(MA-)?V11-/.test(article.id);
        if (earlier) {
          const flags = earlier.get(article.id);
          return flags && (flags.size > 1 || !flags.has(revision));
        }
        const value = localStorage.getItem(key(article, revision));
        return filter.value === 'flagged' ? ['missed','unsure'].includes(value) : value === filter.value;
      })));
      round = [];
      index = 0;
      const size = Number(get('round-size').value);
      while (round.length < size && pools.some(pool => pool.length)) {
        for (const pool of shuffle(pools)) {
          if (pool.length && round.length < size) round.push(pool.pop());
        }
      }
      if (round.length) show();
      else status.textContent = 'No matching cases. Try another selection.';
    } catch {
      status.textContent = 'Could not load cases or review flags. Open the unit directly below.';
    } finally { start.disabled = scope.disabled = filter.disabled = false; }
  };
  for (const link of document.querySelectorAll('[data-review]')) {
    link.onclick = () => {
      if (start.disabled) return;
      filter.value = link.dataset.review;
      scope.value = '';
      start.click();
    };
  }
}
import './decision-drills.mjs';
