import * as rounds from './ma-rounds.mjs';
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
// Compare selections locally. No score or attempt is written to an exam bank.
function enhance(article, revision, row, update) {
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
  function mark(value, automatic = false) {
    try {
      if (!automatic || !localStorage.getItem(flag)) {
        if (value) localStorage.setItem(flag, value);
        else localStorage.removeItem(flag);
      }
      refresh();
    } catch { status.textContent = 'Could not save review flag. You can still retry here.'; }
  }
  for (const [value, label] of [['missed','I missed this'], ['unsure','Uncertain'], ['', 'Clear flag']]) {
    details.append(' ', button(label, () => mark(value)));
  }
  details.append(status);
  const list = article.querySelector(':scope > ol');
  const reasons = details.querySelector(':scope > ol');
  const answer = article.dataset.answer;
  const multi = answer.length > 1;
  const choices = [...list.children].map((li,i) => {
    const label = document.createElement('label');
    const input = document.createElement('input');
    input.type = multi ? 'checkbox' : 'radio';
    input.name = 'choice-' + article.id;
    input.value = String.fromCharCode(65+i);
    const text = document.createElement('span');
    text.append(...li.childNodes);
    const letter = document.createElement('b');
    const outcome = document.createElement('small');
    outcome.hidden = true;
    label.append(input,letter,text);
    li.append(label,outcome);
    return {li,input,letter,outcome,why:reasons?.children[i]};
  });
  const intro = document.createElement('p');
  intro.className = 'answer-mode';
  intro.textContent = multi ? 'Select all that apply' : 'Choose one answer';
  const group = document.createElement('fieldset');
  const legend = document.createElement('legend');
  legend.append(...article.querySelector('h3').childNodes);
  group.append(legend, intro);
  article.querySelector('h3').replaceWith(group);
  group.append(list);
  const feedback = document.createElement('p');
  feedback.className = 'selection-result';
  feedback.tabIndex = -1;
  const confidence = document.createElement('select');
  let started;
  if (row) {
    const label = document.createElement('label');
    label.textContent = 'How sure are you? ';
    for (const value of ['unsure','confident','guessed']) confidence.add(new Option(value,value));
    label.append(confidence);
    details.before(label);
  }
  const submit = button('Submit', () => {
    const selected = [], missed = [], extra = [];
    for (const {input,letter,outcome,li} of choices) {
      const expected = answer.includes(input.value);
      input.disabled = true;
      if (input.checked) selected.push(letter.textContent);
      if (expected && !input.checked) missed.push(letter.textContent);
      if (!expected && input.checked) extra.push(letter.textContent);
      li.dataset.result = expected ? (input.checked ? 'hit' : 'miss') : (input.checked ? 'extra' : 'skip');
      outcome.textContent = {hit:'Correct selection', miss:'Missed choice',
        extra:'Incorrect selection', skip:'Correctly left out'}[li.dataset.result];
      outcome.hidden = false;
    }
    const exact = !missed.length && !extra.length;
    const messages = [exact ? 'Correct · Exact match' : 'Review your selection',
      'You chose ' + selected.join(', ')];
    if (missed.length) messages.push('Missed ' + missed.join(', '));
    if (extra.length) messages.push('Remove ' + extra.join(', '));
    feedback.textContent = messages.join(' · ');
    feedback.dataset.match = String(exact);
    if (row) {
      confidence.disabled = true;
      try {
        const chosen = choices.filter(c => c.input.checked).map(c => c.input.value).sort().join('');
        const seconds = Math.round((performance.now() - started) / 1000);
        feedback.textContent += ' · ' + seconds + ' s · ' +
          rounds.submit(row, exact, confidence.value, chosen, seconds);
        update();
      } catch { feedback.textContent += ' · Could not save review.'; }
    }
    if (!exact) mark('missed', !row);
    else if (row && confidence.value !== 'confident') mark('unsure', true);
    else refresh();
    submit.hidden = true;
    feedback.hidden = details.hidden = false;
    details.open = true;
    feedback.focus({preventScroll:true});
    feedback.scrollIntoView({block:'nearest'});
  });
  submit.className = 'submit-answer';
  article.classList.add('answer-card');
  details.querySelector('summary').hidden = true;
  details.before(submit,feedback);
  list.onchange = () => { submit.disabled = !choices.some(c => c.input.checked); };
  function prepare() {
    started = performance.now();
    // Shuffle only newly written options. Older explanations can refer to fixed letters.
    confidence.disabled = false;
    confidence.value = 'unsure';
    if (article.dataset.revised || ['challenge', 'five', 'round-only'].includes(article.dataset.bank)) shuffle(choices);
    const proposed = [];
    choices.forEach(({input,li,letter,outcome,why}, i) => {
      letter.textContent = String.fromCharCode(65+i);
      if (answer.includes(input.value)) proposed.push(letter.textContent);
      delete li.dataset.result;
      input.disabled = input.checked = false;
      outcome.hidden = true;
      list.append(li);
      if (why) reasons.append(why);
    });
    details.querySelector('p').textContent = 'Proposed key · ' + proposed.join(', ');
    submit.hidden = details.open = false;
    feedback.hidden = details.hidden = submit.disabled = true;
    for (const child of details.querySelectorAll('details')) child.open = false;
  }
  article.addEventListener('retry-case', () => {
    prepare();
    choices[0].input.focus({preventScroll:true});
    article.scrollIntoView({block:'start'});
  });
  const again = details.querySelector('a[href="#'+article.id+'"]');
  if (again) again.addEventListener('click', event => { event.preventDefault(); reset(article); });
  else if (reader) details.append(button('Try again', () => reset(article)));
  prepare();
}
function reset(article) {
  article.dispatchEvent(new Event('retry-case'));
}
function shuffle(list) {
  for (let i = list.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i+1));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list;
}
const reader = document.querySelector('main[data-unit-id]');
if (reader) {
  for (const article of reader.querySelectorAll('#quiz article[id], #cases article[id], #sata article[id], #five article[id]')) {
    rounds.revise(article);
    enhance(article, article.dataset.version || reader.dataset.revision);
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
    const rows = [...doc.querySelectorAll('#quiz article[id], #cases article[id], #sata article[id], #five article[id]')].map(article => {
      rounds.revise(article);
      return {id, article, revision: article.dataset.version || revision, doc};
    });
    if (!rows.length) throw Error(id);
    cache.set(id, rows);
    return rows;
  }
  let round = [], index = 0, earlier = null;
  const counter = get('round-counts');
  async function update() {
    const selection = scope.value;
    try {
      const rows = await rounds.scoped(selection);
      if (selection === scope.value) {
        counter.textContent = rounds.counts(rows);
        rounds.ledger(rows,get('round-log'));
      }
    } catch { counter.textContent = 'Round-only cases or device history unavailable.'; }
  }
  scope.addEventListener('change', update);
  update();
  for (const mode of ['fresh','daily','transfer','personal','latest']) get('round-' + mode).onclick = () => {
    if (start.disabled) return;
    filter.value = mode;
    start.click();
  };
  function show() {
    const row = round[index];
    if (row.topic) {
      const item = rounds.render(row);
      item.querySelector('details').append(document.createElement('br'), rounds.reason(row,update), document.createElement('br'));
      item.querySelector('details').append(' ',button('Retry', () => reset(item)));
      enhance(item, row.revision, row, update);
      host.replaceChildren(item);
      update();
    } else {
      showChapter(row);
    }
    status.textContent = row.id + ' · ' + (index+1) + ' of ' + round.length +
      (row.topic ? ' · Round-only · ' + rounds.jurisdiction(row.topic) : '') + ' · Study Preview';
    if (earlier) {
      const old = [...earlier.get(row.article.id)].filter(([rev]) => rev !== row.revision);
      status.textContent += ' · Earlier flags: ' + [...new Set(old.map(([, value]) => value))].join(', ') +
        '. Showing the current case. Flag changes affect this revision only.';
    }
    next.hidden = false;
    next.textContent = index + 1 === round.length ? 'Finish round' : 'Next case';
    status.scrollIntoView({block:'start'});
  }
  function showChapter({id, article, revision, doc}) {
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
    source.querySelectorAll('p:not(.cite, :has(.cite), [role=status])').forEach(p => note.append(p.cloneNode(true)));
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
  const challenge = get('round-challenge');
  challenge.onclick = () => {
    filter.value = 'challenge';
    start.click();
  };
  start.onclick = async () => {
    host.replaceChildren();
    next.hidden = true;
    challenge.disabled = start.disabled = scope.disabled = filter.disabled = true;
    status.textContent = 'Loading study cases…';
    update();
    try {
      const size = Number(get('round-size').value);
      if (['latest','eight','personal','fresh','daily','due','repeat','ma','both','regulations','transfer','focus'].includes(filter.value)) {
        earlier = null;
        round = rounds.select(await rounds.scoped(scope.value), filter.value, size, shuffle);
        index = 0;
        if (round.length) show();
        else status.textContent = filter.value === 'transfer'
          ? 'No unseen sibling case ready. Try Mixed or come back tomorrow after a miss or an uncertain answer. Topics practiced today wait until tomorrow.'
          : filter.value === 'latest' ? 'No unseen cases from the latest batch in this selection. Try Mixed or Seen.'
          : filter.value === 'personal' ? 'No unseen cases with individual notes in this selection. Try Mixed, Daily mix or Seen.'
          : 'No matching round-only cases. Try Mixed, Daily mix or Seen.';
        return;
      }
      const groups = await Promise.all(units.filter(id => id.startsWith(scope.value)).map(load));
      earlier = filter.value === 'earlier' ? reviewIndex() : null;
      const pools = groups.map(rows => shuffle(rows.filter(({article, revision}) => {
        if (!filter.value) return true;
        if (filter.value === 'revised') return !!article.dataset.revised;
        if (filter.value === 'new') return article.dataset.bank === 'original';
        if (filter.value === 'sata') return article.dataset.answer.length > 1;
        if (['challenge', 'five', 'speed'].includes(filter.value)) return article.dataset.bank === filter.value;
        if (earlier) {
          const flags = earlier.get(article.id);
          return flags && (flags.size > 1 || !flags.has(revision));
        }
        const value = localStorage.getItem(key(article, revision));
        return filter.value === 'flagged' ? ['missed','unsure'].includes(value) : value === filter.value;
      })));
      if (['missed','unsure','flagged'].includes(filter.value)) {
        pools.push(shuffle((await rounds.scoped(scope.value)).filter(row => {
          const value = localStorage.getItem(key(row.item,row.revision));
          return filter.value === 'flagged' ? ['missed','unsure'].includes(value) : value === filter.value;
        })));
      }
      round = [];
      index = 0;
      while (round.length < size && pools.some(pool => pool.length)) {
        for (const pool of shuffle(pools)) {
          if (pool.length && round.length < size) round.push(pool.pop());
        }
      }
      if (round.length) show();
      else status.textContent = filter.value === 'challenge'
        ? 'No eight-option cases in this unit yet. Choose the chapter or Mixed to practice.'
        : 'No matching cases. Try another selection.';
    } catch {
      status.textContent = 'Could not load cases or review flags. Open the unit directly below.';
    } finally { challenge.disabled = start.disabled = scope.disabled = filter.disabled = false; }
  };
  // Dynamic import may finish after the practice page first becomes interactive.
  for (const id of ['start','challenge','latest','personal','fresh','daily','transfer']) {
    get('round-' + id).disabled = false;
  }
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
