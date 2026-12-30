// Home progress, practice rounds and backup for the Massachusetts course.
import {pick, sibling, tally, status, weakUnits, isDue, inScope, mergeBackup, readBackup} from './study-core.mjs';

const $ = id => document.getElementById(id);
const PREFIX = 'oddments.mpje.v12.';
const FLAG = 'oddments.mpje.learn.flag.';
const RECALL = 'oddments.mpje.v14.recall.';
const ROUND = 'oddments.mpje.v14.round';
const FOCUS = 'oddments.mpje.v14.focus';   // Exam areas the learner wants to strengthen. It never leaves this browser.
const AREA_NAMES = {1: ['Licensure and personnel', 22], 2: ['Pharmacist practice', 33], 3: ['Dispensing requirements', 24], 4: ['Pharmacy operations', 21]};
const focus = () => (read(FOCUS) || '').replace(/[^1-4]/g, '');
const today = () => {
  const now = new Date();
  return Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000;
};
const memory = new Map();       // Used only when the browser blocks storage.
let blocked = false;
function read(key) {
  if (memory.has(key)) return memory.get(key);
  try { return localStorage.getItem(key); } catch { blocked = true; return null; }
}
function write(key, value) {
  try {
    if (value === null) localStorage.removeItem(key);
    else localStorage.setItem(key, value);
    memory.delete(key);
  } catch { blocked = true; memory.set(key, value); }
}
function keys() {
  try { return Object.keys(localStorage); } catch { blocked = true; return []; }
}
function history(row) {
  try { return JSON.parse(read(PREFIX + row.id + '@' + row.revision)) || {}; } catch { return {}; }
}
function remember(row, h) { write(PREFIX + row.id + '@' + row.revision, JSON.stringify(h)); }

function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k in node) node[k] = v; else node.setAttribute(k, v);
  }
  node.append(...children.filter(c => c !== null && c !== undefined && c !== ''));
  return node;
}
// Key lines use **bold** only.
function bold(text, tag = 'li') {
  const node = el(tag);
  text.split('**').forEach((part, i) => node.append(i % 2 ? el('strong', {}, part) : part));
  return node;
}

let info, rows, full;
async function loadIndex() {
  if (!info) {
    const response = await fetch(new URL('study-index.json', import.meta.url));
    if (!response.ok) throw Error('index');
    info = await response.json();
    rows = info.items.map(([id, revision, unit, anchor, group, use, time]) => ({id, revision, unit, anchor, group, use, time, areas: info.units[unit].slice(2)}));
  }
  return rows;
}
async function loadQuestions() {
  await loadIndex();
  if (!full) {
    const get = async name => {
      const response = await fetch(new URL(name, import.meta.url));
      if (!response.ok) throw Error(name);
      return response.json();
    };
    const [deck, topics] = await Promise.all([get('study-deck.json'), get('ma-rounds.json')]);
    const found = new Map(deck.map(q => [q.id, q]));
    for (const t of topics) {
      for (const q of t.items) {
        const lesson = q.lesson || t;
        found.set(q.id, {...q, fact: lesson.focus, note: lesson.note, citation: t.citation,
          source: 'ma-core.html#' + (q.lesson ? q.id : t.id)});
      }
    }
    full = found;
  }
  return full;
}

// ---------- One round ----------
let round = null;
const unitName = uid => uid + ' · ' + info.units[uid][0];
const chapterName = cid => info.chapters.find(c => c[0] === cid)[1];
function saveRound() {
  write(ROUND, round ? JSON.stringify({ids: round.list.map(r => r.id), at: round.at, results: round.results}) : null);
}
function savedRound() {
  try {
    const saved = JSON.parse(read(ROUND));
    const byId = new Map(rows.map(r => [r.id, r]));
    const list = saved.ids.map(id => byId.get(id));
    if (!list.length || list.some(r => !r) || saved.at >= list.length) return null;
    return {list, at: saved.at, results: saved.results || []};
  } catch { return null; }
}

function begin(list) {
  round = {list, at: 0, results: []};
  open();
}
function open() {
  $('launcher').hidden = true;
  document.body.classList.add('in-round');
  saveRound();
  show();
}
function leave() {
  document.body.classList.remove('in-round');
  $('stage').replaceChildren();
  $('launcher').hidden = false;
  round = null;
  refresh();
  $('start').focus();
}

function show() {
  const row = round.list[round.at], q = full.get(row.id);
  const multi = q.answer.length > 1;
  const started = performance.now();
  if (!history(row).opened) remember(row, {opened: true});
  const order = q.options.map((text, i) => ({text, why: q.why[i], id: 'ABCDEFGH'[i]}));
  for (let i = order.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  const list = el('div', {className: 'options'});
  const inputs = order.map((option, i) => {
    const input = el('input', {type: multi ? 'checkbox' : 'radio', name: 'answer', value: option.id});
    const text = el('span', {}, option.text);
    const label = el('label', {className: 'option'}, input, el('b', {}, 'ABCDEFGH'[i]), text);
    list.append(label);
    return {...option, input, label, text, letter: 'ABCDEFGH'[i]};
  });
  const stem = el('legend', {tabIndex: -1}, q.stem);
  const sure = el('button', {type: 'button', className: 'go', disabled: true, onclick: () => check('confident')}, 'I’m sure');
  const unsure = el('button', {type: 'button', disabled: true, onclick: () => check('unsure')}, 'I’m not sure');
  const submit = el('div', {className: 'confidence'}, el('p', {}, 'How sure are you? Your choice submits the answer.'), sure, unsure);
  list.onchange = () => { sure.disabled = unsure.disabled = !inputs.some(o => o.input.checked); };
  const result = el('div', {className: 'result'});
  const card = el('article', {className: 'question', id: 'question', 'data-question': row.id},
    el('fieldset', {}, stem, multi ? el('p', {className: 'mode'}, 'More than one answer is correct.') : '', list), submit, result);
  const done = round.at;
  $('stage').replaceChildren(
    el('div', {className: 'round-top'},
      el('span', {role: 'status'}, 'Question ' + (done + 1) + ' of ' + round.list.length),
      el('progress', {max: round.list.length, value: done, 'aria-label': 'Round progress'}),
      el('button', {type: 'button', className: 'plain-button', onclick: leave}, 'Pause')),
    card);
  window.scrollTo(0, 0);
  stem.focus({preventScroll: true});

  function check(confidence) {
    const chosen = inputs.filter(o => o.input.checked).map(o => o.id).sort().join('');
    const exact = chosen === q.answer;
    const h = grade(row, exact, confidence, chosen, Math.round((performance.now() - started) / 1000));
    round.results.push({id: row.id, exact, confidence});
    round.at++;
    saveRound();
    submit.remove();
    for (const o of inputs) {
      const right = q.answer.includes(o.id), picked = o.input.checked;
      o.input.disabled = true;
      o.label.dataset.result = right ? (picked ? 'hit' : 'missed') : (picked ? 'wrong' : 'other');
      const mark = right ? (picked ? 'Correct' : multi ? 'Correct answer you missed' : 'Correct answer') : (picked ? 'Your answer. Not correct' : '');
      o.text.append(el('small', {}, mark ? el('strong', {}, mark + '. ') : '', o.why));
    }
    const heading = el('h3', {tabIndex: -1}, !exact ? 'Not correct' : confidence === 'confident' ? 'Correct' : 'Correct, but you were not sure');
    result.dataset.match = String(exact);
    const lesson = 'learn/' + row.unit + '.html' + (row.anchor ? '#' + row.anchor : '');
    const next = round.list[round.at];
    const twin = (!exact || confidence !== 'confident') &&
      sibling(rows, history, row, new Set(round.list.map(r => r.id)));
    result.append(heading,
      q.fact ? el('p', {className: 'fact'}, el('strong', {}, 'What decides it: '), q.fact) : '',
      q.keys ? el('div', {className: 'key'}, el('strong', {}, 'Memorize'), el('ul', {}, ...q.keys.map(k => bold(k))))
        : el('p', {}, q.note),
      el('p', {className: 'after'}, el('a', {href: lesson, target: '_blank'}, 'Read this rule in ' + row.unit), ' · ' + q.citation +
        (q.source ? ' · ' : ''), q.source ? el('a', {href: q.source, target: '_blank'}, 'Source text') : ''),
      el('p', {className: 'after'}, h.due > today() ? 'You will see this question again in ' + (h.due - today()) + (h.due - today() === 1 ? ' day.' : ' days.') : ''),
      el('div', {className: 'actions'},
        twin ? el('button', {type: 'button', className: 'go', id: 'twin', onclick: () => {
          round.list.splice(round.at, 0, twin);
          saveRound();
          show();
        }}, 'Try the same rule with new facts') : '',
        el('button', {type: 'button', id: 'next', className: twin ? '' : 'go', onclick: () => round.at < round.list.length ? show() : summary()},
          next ? 'Next question' : 'See results')));
    heading.focus({preventScroll: true});
    heading.scrollIntoView({block: 'nearest'});
  }
}

// Same schedule as the earlier rounds: 1, 3, 7 and 14 days. A retry on the same day cannot move the date.
function grade(row, exact, confidence, choices, seconds) {
  const h = history(row), day = today();
  h.attempts = (h.attempts || 0) + 1;
  h.last = {day, exact, confidence, choices, seconds};
  h.first ||= h.last;
  if (!exact || confidence !== 'confident') {
    h.step = -1;
    h.due = day + 1;
  } else if (h.due === undefined || h.due <= day) {
    h.step = Math.min(3, (h.step ?? -1) + 1);
    h.due = day + [1, 3, 7, 14][h.step];
  }
  remember(row, h);
  // Questions that also appear on a lesson page share the flag shown there.
  if (row.group === 'applied') {
    if (!exact) write(FLAG + row.id + '@' + row.revision, 'missed');
    else if (confidence !== 'confident' && !read(FLAG + row.id + '@' + row.revision)) write(FLAG + row.id + '@' + row.revision, 'unsure');
  }
  return h;
}

function summary() {
  const byId = new Map(rows.map(r => [r.id, r]));
  const strong = round.results.filter(r => r.exact && r.confidence === 'confident').length;
  const lucky = round.results.filter(r => r.exact && r.confidence !== 'confident');
  const missed = round.results.filter(r => !r.exact);
  const again = new Map();
  for (const r of [...missed, ...lucky]) {
    const row = byId.get(r.id);
    again.set(row.unit + '#' + row.anchor, row);
  }
  const heading = el('h2', {tabIndex: -1}, 'Round finished');
  const links = [...again.values()].map(row => el('li', {}, el('a', {href: 'learn/' + row.unit + '.html' + (row.anchor ? '#' + row.anchor : ''), target: '_blank'},
    unitName(row.unit)), ' · ' + full.get(row.id).stem.slice(0, 90) + '…'));
  $('stage').replaceChildren(el('div', {className: 'summary'}, heading,
    el('dl', {className: 'score'},
      el('div', {}, el('dt', {}, 'Correct and sure'), el('dd', {}, String(strong))),
      el('div', {}, el('dt', {}, 'Correct, not sure'), el('dd', {}, String(lucky.length))),
      el('div', {}, el('dt', {}, 'Not correct'), el('dd', {}, String(missed.length)))),
    links.length ? el('h3', {}, 'Read these rules again') : el('p', {}, 'You were sure and correct every time. These questions come back later to check your memory.'),
    links.length ? el('ol', {}, ...links) : '',
    links.length ? el('p', {}, 'Before you open a note, say the rule from memory. You will see these rules again tomorrow.') : '',
    el('div', {className: 'actions'},
      el('button', {type: 'button', className: 'go', onclick: () => { leave(); $('start').click(); }}, 'Start another round'),
      el('button', {type: 'button', onclick: leave}, 'Done'))));
  round = null;
  saveRound();
  heading.focus({preventScroll: true});
  window.scrollTo(0, 0);
}

// ---------- Launcher, home and progress ----------
async function launch(mode, scope = $('scope').value) {
  const note = $('launch-status');
  note.textContent = 'Loading questions…';
  try {
    await loadQuestions();
    const list = pick(rows, history, {scope, mode, size: Number($('size').value), day: today(), focus: focus()});
    if (!list.length) {
      note.textContent = mode === 'review' ? 'Nothing to review right now in this topic. Missed and unsure questions come back the next day.'
        : mode === 'weak' ? 'No weak topics found yet. Answer some questions first.'
          : 'You have opened every question in this topic. Choose another topic, or come back when a review is due.';
      return;
    }
    note.textContent = '';
    begin(list);
  } catch { note.textContent = 'The questions could not load. Check your connection and try again.'; }
}

function readUnits() {
  const found = new Set();
  for (const key of keys()) {
    const match = key.match(/^oddments\.mpje\.learn\.read\.(C\d\d\.\d\d)@/);
    if (match && read(key) === 'read') found.add(match[1]);
  }
  return found;
}
function forgotten() {
  const list = [];
  for (const key of keys()) {
    if (!key.startsWith(RECALL)) continue;
    try { if (!JSON.parse(read(key)).ok) list.push(key.slice(RECALL.length)); } catch { /* Skip a damaged record. */ }
  }
  return list.sort();
}

function refresh() {
  const day = today(), done = readUnits(), all = tally(rows, history, day);
  for (const node of document.querySelectorAll('[data-due]')) {
    node.textContent = all.due ? 'Review ' + all.due + ' due' : 'Nothing due today';
  }
  const scope = $('scope').value;
  const here = tally(rows.filter(r => inScope(r, scope)), history, day);
  $('scope-count').textContent = here.open + ' new questions · ' + here.due + ' due for review';
  const saved = savedRound();
  $('resume-round').hidden = !saved;
  if (saved) $('resume-round').textContent = 'Go back to question ' + (saved.at + 1) + ' of ' + saved.list.length;
  $('storage-off').hidden = !blocked;

  const table = $('progress-rows');
  table.replaceChildren(...info.chapters.map(([cid, title]) => {
    const units = Object.keys(info.units).filter(uid => uid.startsWith(cid));
    const t = tally(rows.filter(r => r.unit.startsWith(cid)), history, day);
    const empty = t.seen ? {} : {'data-empty': ''};
    const label = status(t), finished = units.filter(uid => done.has(uid)).length;
    return el('tr', {},
      el('th', {scope: 'row'}, el('a', {href: '#learn', onclick: () => openChapter(cid)}, title)),
      el('td', {'data-label': 'Units read'}, finished + ' of ' + units.length),
      el('td', {'data-label': 'Correct and sure, first try', ...empty}, t.seen ? t.sure + ' of ' + t.seen : '–'),
      el('td', {'data-label': 'Sure but wrong', ...empty}, t.seen ? String(t.wrongSure) : '–'),
      el('td', {'data-label': 'Due', ...empty}, String(t.due)),
      el('td', {'data-label': 'Status', 'data-state': t.seen ? label : ''}, label));
  }));
  const mine = focus();
  $('area-rows').replaceChildren(...Object.entries(AREA_NAMES).map(([area, [name, weight]]) => {
    const t = tally(rows.filter(r => inScope(r, 'area:' + area)), history, day), empty = t.seen ? {} : {'data-empty': ''}, label = status(t);
    const box = el('input', {type: 'checkbox', checked: mine.includes(area), onchange: () => {
      write(FOCUS, Object.keys(AREA_NAMES).filter(a => a === area ? box.checked : focus().includes(a)).join('') || null);
      refresh();
      document.querySelector('[data-area="' + area + '"] input').focus();
    }});
    return el('tr', {'data-area': area},
      el('th', {scope: 'row'}, name),
      el('td', {'data-label': 'Exam weight'}, weight + '%'),
      el('td', {'data-label': 'Correct and sure, first try', ...empty}, t.seen ? t.sure + ' of ' + t.seen : '–'),
      el('td', {'data-label': 'New questions'}, String(t.open)),
      el('td', {'data-label': 'Status', 'data-state': t.seen ? label : ''}, label),
      el('td', {'data-label': 'Focus'}, el('label', {className: 'focus-box'}, box, ' Focus')));
  }));
  $('focus-start').hidden = $('focus-note').hidden = !mine;
  $('focus-note').textContent = 'Your focus: ' + [...mine].map(a => AREA_NAMES[a][0].toLowerCase()).join(' and ') + '. In a round from all chapters, at least half of the new questions come from here.';
  const weak = weakUnits(rows, history).slice(0, 5);
  $('weak-list').replaceChildren(...weak.map(u => el('li', {},
    el('a', {href: 'learn/' + u.unit + '.html'}, unitName(u.unit)), ' · ' + u.gaps + ' of ' + u.seen + ' need work')));
  $('weak-empty').hidden = !!weak.length;
  const recall = forgotten();
  $('forgot').hidden = !recall.length;
  $('forgot-list').replaceChildren(...recall.map(key => el('li', {},
    el('a', {href: 'learn/' + key.replace('#', '.html#')}, unitName(key.split('#')[0]) + ' · ' + key.split('#')[1].replaceAll('-', ' ')))));
  for (const node of document.querySelectorAll('[data-unit]')) {
    node.classList.toggle('is-read', done.has(node.dataset.unit));
    node.classList.toggle('is-focus', mine.includes(info.units[node.dataset.unit][2]));
  }
}
function openChapter(cid) {
  const target = document.querySelector('[data-chapter="' + cid + '"]');
  if (target) { target.open = true; setTimeout(() => target.scrollIntoView(), 0); }
}

function backup() {
  $('save-backup').onclick = () => {
    const items = {};
    for (const key of keys()) if (/^(oddments\.mpje\.|oddments\.ma\.study\.)/.test(key)) items[key] = read(key);
    const data = new Blob([JSON.stringify({kind: 'ma-mpje-study-backup', schema: 1, saved: new Date().toISOString(), items}, null, 1)], {type: 'application/json'});
    const link = el('a', {href: URL.createObjectURL(data), download: 'ma-mpje-study-backup.json'});
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
    $('backup-status').textContent = 'Saved ' + Object.keys(items).length + ' records to a file.';
  };
  $('load-backup').onchange = async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      if (file.size > 20 * 1024 * 1024) throw Error('This file is too large.');
      const incoming = readBackup(await file.text());
      const current = Object.fromEntries(keys().map(k => [k, read(k)]));
      const changes = mergeBackup(current, incoming);
      for (const [key, value] of Object.entries(changes)) write(key, value);
      $('backup-status').textContent = 'Added or updated ' + Object.keys(changes).length + ' records. Nothing was deleted.';
      refresh();
    } catch (error) { $('backup-status').textContent = 'Nothing was changed. ' + error.message; }
    event.target.value = '';
  };
}

async function install() {
  await loadIndex();
  const scope = $('scope');
  for (const [cid, title] of info.chapters) {
    const group = el('optgroup', {label: title});
    group.append(el('option', {value: cid}, 'All of ' + title));
    for (const uid of Object.keys(info.units).filter(u => u.startsWith(cid))) group.append(el('option', {value: uid}, unitName(uid)));
    scope.append(group);
  }
  const byArea = el('optgroup', {label: 'Exam areas'});
  for (const [area, [name]] of Object.entries(AREA_NAMES)) byArea.append(el('option', {value: 'area:' + area}, name));
  scope.children[1].after(byArea);
  scope.onchange = refresh;
  $('start').onclick = () => launch('mix');
  $('review-start').onclick = () => launch('review');
  $('weak-start').onclick = () => launch('weak');
  $('focus-start').onclick = () => launch('mix', 'area:' + focus());
  $('resume-round').onclick = async () => {
    const saved = savedRound();
    if (!saved) return;
    $('launch-status').textContent = 'Loading questions…';
    try { await loadQuestions(); } catch { $('launch-status').textContent = 'The questions could not load.'; return; }
    $('launch-status').textContent = '';
    round = saved;
    open();
  };
  for (const node of document.querySelectorAll('[data-go]')) {
    // Wait for the Practice page to show before the first question takes focus.
    node.addEventListener('click', () => {
      scope.value = '';
      window.addEventListener('hashchange', () => { if (!round) launch(node.dataset.go); }, {once: true});
    });
  }
  backup();
  const wanted = new URL(location.href).searchParams.get('unit');
  if (wanted === 'time' || info.units[wanted]) scope.value = wanted;
  for (const id of ['start', 'focus-start', 'review-start', 'weak-start', 'scope', 'size']) $(id).disabled = false;
  refresh();
  window.addEventListener('hashchange', () => { if (!round) refresh(); });
  window.addEventListener('pageshow', refresh);
  window.addEventListener('storage', () => { if (!round) refresh(); });
}
install().catch(() => { $('launch-status').textContent = 'Practice could not load. The lessons below still work.'; });
