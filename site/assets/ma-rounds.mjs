import {excerpts, latestTopics, followups, revisions} from './ma-supplement.mjs';
// Isolated study history. No exam attempt, score, or chapter completion writes.
const prefix = 'oddments.mpje.v12.';
const today = () => {
  const now = new Date();
  return Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000;
};
const storageKey = row => prefix + row.item.id + '@' + row.revision;
function history(row) {
  return JSON.parse(localStorage.getItem(storageKey(row)) || '{}');
}
let bank;
export async function scoped(scope) {
  if (!bank) {
    const response = await fetch(new URL('ma-rounds.json', import.meta.url));
    if (!response.ok) throw Error('rounds');
    bank = (await response.json()).flatMap(t => {
      const topic = {...t,...followups[t.id]};
      return topic.items.map(item => ({id:t.unit, revision:t.revision, topic, item}));
    });
  }
  return bank.filter(row => row.id.startsWith(scope));
}
export function counts(rows) {
  let fresh = 0, due = 0, first = 0, repeat = 0;
  for (const row of rows) {
    const h = history(row);
    if (!h.opened) fresh++;
    if (h.due <= today()) due++;
    if (h.first) first++;
    repeat += Math.max(0, (h.attempts || 0) - 1);
  }
  const personal = rows.filter(row => row.item.lesson && !history(row).opened).length;
  return 'Round-only · ' + fresh + ' unseen · ' + due + ' due · ' +
    (rows.length - fresh - first) + ' unfinished · ' + first + ' first submissions · ' +
    repeat + ' repeat submissions · ' + personal + ' unseen with individual notes';
}
export function jurisdiction(topic) {
  if (!topic.citation.startsWith('MA ')) return 'Federal';
  return topic.urls.some(url => new URL(url).hostname === 'www.ecfr.gov')
    ? 'Massachusetts + Federal' : 'Massachusetts';
}
export function select(rows, mode, size, shuffle) {
  if (mode === 'both') return shuffle(rows.filter(r => jurisdiction(r.topic) === 'Massachusetts + Federal')).slice(0,size);
  if (mode === 'regulations') return shuffle(rows.filter(r => /(?:247|105) CMR/.test(r.topic.citation))).slice(0,size);
  if (mode === 'transfer') {
    const needs = new Set(), recent = new Set(), day = today();
    for (const row of rows) {
      const {first,last} = history(row);
      if (!last) continue;
      if (last.day >= day) recent.add(row.topic.id);
      if ([first,last].some(a => a && (!a.exact || a.confidence !== 'confident'))) needs.add(row.topic.id);
    }
    return shuffle(rows).filter(row => !recent.has(row.topic.id) &&
      !history(row).opened && needs.delete(row.topic.id)).slice(0,size);
  }
  if (mode === 'eight') {
    rows = rows.filter(({item}) => item.options.length === 8 && item.answer.length > 1);
    mode = 'fresh';
  }
  if (mode === 'latest') {
    rows = rows.filter(row => latestTopics.includes(row.topic.id));
    mode = 'fresh';
  }
  if (mode === 'personal') {
    rows = rows.filter(row => row.item.lesson);
    mode = 'fresh';
  }
  if (mode === 'focus') {
    rows = rows.filter(row => /^C0[3467]|^C05\.0[12]|^C08\.0[234]|^C02\.04/.test(row.id));
    mode = 'fresh';
  }
  const due = [], unfinished = [], fresh = [], seen = [];
  // Spread paired variants across the round before repeating a topic.
  const used = new Set();
  const deferred = [];
  for (const row of shuffle(rows)) {
    if (mode === 'ma' && !row.topic.citation.startsWith('MA ')) continue;
    const h = history(row);
    if (h.opened) seen.push(row);
    if (!h.opened) {
      (used.has(row.topic.id) ? deferred : fresh).push(row);
      used.add(row.topic.id);
    } else if (!h.first) unfinished.push(row);
    else if (h.due <= today()) due.push(row);
  }
  fresh.push(...deferred);
  return ({daily:[...due,...unfinished,...fresh], ma:fresh, fresh, due, repeat:seen})[mode].slice(0,size);
}
export function submit(row, exact, confidence, choices, seconds) {
  const h = history(row);
  const day = today();
  h.attempts = (h.attempts || 0) + 1;
  h.last = {day, exact, confidence, choices, seconds};
  h.first ||= h.last;
  if (!exact || confidence !== 'confident') {
    h.step = -1;
    h.due = day + 1;
  } else if (h.due === undefined || h.due <= day) {
    h.step = Math.min(3, (h.step ?? -1) + 1);
    h.due = day + [1,3,7,14][h.step];
  }
  localStorage.setItem(storageKey(row), JSON.stringify(h));
  return 'Review in ' + (h.due - day) + ' day(s)';
}
const codes = {KNOW:'Rule',ACTOR:'Who acts',CRED:'Credentials',JURIS:'Jurisdiction',
  NUM:'Number or deadline',EXC:'Exception',READ:'Misread',TIME:'Time',CONF:'Confidence'};
export function reason(row, update) {
  const label = element('label','What to fix ');
  const select = document.createElement('select');
  select.add(new Option('Choose a reason (optional)',''));
  for (const [id,title] of Object.entries(codes)) select.add(new Option(title,id));
  select.value = history(row).reason || '';
  select.onchange = () => {
    try {
      const h = history(row);
      h.reason = select.value;
      localStorage.setItem(storageKey(row),JSON.stringify(h));
      update();
    } catch { label.append(' Could not save.'); }
  };
  label.append(select);
  return label;
}
export function ledger(rows, host) {
  const entries = rows.map(row => ({row,h:history(row)})).filter(({h}) => h.first)
    .sort((a,b) => a.h.due - b.h.due);
  host.replaceChildren();
  if (!entries.length) host.append('Submit a round-only answer to begin.');
  for (const {row,h} of entries) {
    const item = document.createElement('li');
    const link = element('a',row.id + ' · ' + row.topic.title + ' · Case ' + (row.topic.items.indexOf(row.item) + 1));
    link.href = 'ma-core.html#' + (row.item.lesson ? row.item.id : row.topic.id);
    const describe = a => (a.exact ? 'matched' : 'missed') + ' · ' + a.confidence +
      (Number.isFinite(a.seconds) ? ' · ' + a.seconds + ' s' : '');
    const date = new Date(h.due * 86400000).toISOString().slice(0,10);
    item.append(link,element('p','First · ' + describe(h.first) +
      (h.attempts > 1 ? ' / Latest retry · ' + describe(h.last) : '')),
      element('p',(codes[h.reason] ? codes[h.reason] + ' · ' : '') + 'Due ' + date));
    host.append(item);
  }
}
function element(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}
function list(values) {
  const ol = document.createElement('ol');
  ol.type = 'A';
  for (const value of values) ol.append(element('li',value));
  return ol;
}
function prompts(details, lesson) {
  for (const [question, answer] of [[lesson.recall,lesson.response],[lesson.follow,lesson.solution]]) {
    const panel = document.createElement('details');
    panel.className = 'follow-up';
    panel.append(element('summary',question),element('p',answer));
    details.append(panel);
  }
}
export function revise(article) {
  const edit = revisions[article.id];
  if (!edit || article.dataset.version === edit.revision) return;
  const details = article.querySelector('details');
  article.dataset.version = edit.revision;
  article.dataset.revised = 'true';
  article.querySelector('h3').textContent = edit.stem;
  article.querySelector(':scope > ol').replaceWith(list(edit.options));
  details.querySelector(':scope > ol').replaceWith(list(edit.why));
  // Original cases have a key paragraph only. Speed Run also has a note.
  const note = details.querySelectorAll(':scope > p')[1];
  if (note) note.textContent = edit.lesson.note;
  else details.querySelector(':scope > ol').before(element('p', edit.lesson.note));
  prompts(details,edit.lesson);
}
export function render(row) {
  const {topic, item} = row;
  const h = history(row);
  if (!h.opened) localStorage.setItem(storageKey(row), JSON.stringify({opened:true}));
  const article = document.createElement('article');
  article.dataset.bank = 'round-only';
  article.dataset.answer = item.answer;
  article.id = item.id;
  const details = document.createElement('details');
  const link = element('a','Review the decision and sources · ' + topic.unit);
  const lesson = item.lesson || topic;
  link.href = 'ma-core.html#' + (item.lesson ? item.id : topic.id);
  link.target = '_blank';
  link.rel = 'noopener';
  details.append(element('summary','Reasoning'),element('p',''),list(item.why),
    element('strong',lesson.focus),element('p',lesson.note));
  prompts(details,lesson);
  details.append(link, element('p',topic.citation));
  topic.urls.forEach((url, i) => {
    const source = element('a','Source ' + (i+1) + ' · ' + new URL(url).hostname);
    source.href = url;
    source.target = '_blank';
    source.rel = 'noopener';
    const panel = document.createElement('details');
    panel.className = 'source-text';
    const quote = element('blockquote','… ' + excerpts[topic.id][i] + ' …');
    quote.cite = url;
    panel.append(element('summary','Read source ' + (i+1) + ' excerpt'),
      element('p','Selected wording only. Read the linked source for full conditions and exceptions.'),quote);
    details.append(source,panel);
  });
  article.append(element('h3',item.stem),list(item.options),details);
  return article;
}
