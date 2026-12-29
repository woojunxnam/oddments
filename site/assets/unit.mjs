import {dayNY, key, rating, empty, clean, merge, queue} from '../retake/study-engine.mjs';

import {fixes, reviewed} from './old-items.mjs';

const $ = id => document.getElementById(id);
for (const [id, [verdict, text]] of Object.entries(fixes)) {
  const old = document.getElementById(id)?.querySelector('details');
  if (!old) continue;
  const note = document.createElement('p');
  note.className = 'old-note';
  note.textContent = verdict === 'TRIVIAL' ? 'Extra detail. Learn this last.' : 'Reviewed again. ' + text;
  old.before(note);
}
const olderSets = document.querySelector('#more-tools > summary');
if (olderSets) olderSets.after(Object.assign(document.createElement('p'), {className: 'notice',
  textContent: 'These are older questions. Some of them name a law and ask what it says. The real exam does not ask that way. For cases in exam style, use “Practice this unit”.'}));
const storage = 'oddments.mpje.retake.study.v1';
const unit = document.querySelector('main').dataset.unitId;
const readKey = 'oddments.mpje.learn.read.' + unit + '@' + document.querySelector('main').dataset.revision;
const warn = () => { $('unit-status').textContent = 'Saved progress unavailable. Changes may last only for this visit.'; };
function remember() {
  try {
    const section = location.hash.slice(1);
    localStorage.setItem('oddments.mpje.learn.resume.v1',
      unit + '#' + (['memorize', 'recall', 'quiz'].includes(section) ? section : 'order'));
  } catch { warn(); }
}
function readStatus() {
  try { $('read-unit').checked = localStorage.getItem(readKey) === 'read'; }
  catch { warn(); }
}
readStatus();
try {
  // The text may have been rewritten since the learner finished it. Keep the old record and say so.
  const earlier = Object.keys(localStorage).some(k => k.startsWith('oddments.mpje.learn.read.' + unit + '@') && k !== readKey);
  if (earlier && !$('read-unit').checked) $('unit-status').textContent = 'You finished an earlier version of this unit. The wording has changed since then.';
} catch { /* Reading still works. */ }

// A link can point inside a closed section, such as the older quiz.
function openTarget() {
  const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  if (!target) return;
  for (let d = target.closest('details'); d; d = d.parentElement.closest('details')) {
    d.open = true;
  }
  target.scrollIntoView();
}
openTarget();
window.addEventListener('hashchange', openTarget);

// Self-test: hide each answer, try to say it, then show it.
const cover = $('cover'), page = document.querySelector('main');
const recallKey = id => 'oddments.mpje.v14.recall.' + unit + '#' + id;
for (const answer of page.querySelectorAll('section > .answer')) {
  const section = answer.parentElement;
  const show = Object.assign(document.createElement('button'), {type: 'button', textContent: 'Show answer', className: 'show-answer'});
  show.onclick = () => { section.classList.add('shown'); rate.querySelector('button')?.focus(); };
  const rate = Object.assign(document.createElement('div'), {className: 'recall-rate'});
  if (!section.querySelector('.hold')) {
    const said = document.createElement('p');
    said.setAttribute('role', 'status');
    for (const [label, ok] of [['I knew it', true], ['Not yet', false]]) {
      const button = Object.assign(document.createElement('button'), {type: 'button', textContent: label});
      button.onclick = () => {
        said.textContent = ok ? 'Good. Try it again on another day.' : 'Saved to your list on the home page.';
        try { localStorage.setItem(recallKey(section.id), JSON.stringify({day: dayNY(), ok})); } catch { warn(); }
      };
      rate.append(button);
    }
    rate.append(said);
  }
  answer.before(show);
  answer.after(rate);
}
cover.hidden = false;
cover.onclick = () => {
  const on = page.classList.toggle('covered');
  page.querySelectorAll('.shown').forEach(s => s.classList.remove('shown'));
  cover.setAttribute('aria-pressed', String(on));
  cover.textContent = on ? 'Show all answers' : 'Hide answers and test myself';
};
document.querySelectorAll('#quiz article details a, #cases article details a, #sata article details a, #five article details a').forEach(link => {
  link.addEventListener('click', () => {
    const article = link.closest('article');
    if (link.hash === '#' + article.id) link.closest('details').open = false;
    else {
      const target = document.getElementById(link.hash.slice(1));
      document.getElementById('return-case')?.remove();
      const back = document.createElement('a');
      back.id = 'return-case';
      back.href = '#' + article.id;
      back.textContent = 'Retry this question';
      back.onclick = () => article.dispatchEvent(new Event('retry-case'));
      target.append(back);
    }
  });
});
remember();
window.addEventListener('hashchange', remember);
$('read-unit').onchange = () => {
  try {
    if ($('read-unit').checked) localStorage.setItem(readKey, 'read');
    else localStorage.removeItem(readKey);
  } catch { warn(); }
};

let state = empty(), writable = true;
function refresh() {
  try {
    const saved = localStorage.getItem(storage);
    if (saved) state = merge(clean(JSON.parse(saved)), state);
  } catch { writable = false; warn(); }
}
refresh();
window.addEventListener('storage', () => { refresh(); readStatus(); });
async function start() {
  const data = await (await fetch('../retake/study-data.json')).json();
  const {deck, additions = []} = JSON.parse($('unit-map').textContent);
  data.cards.push(...additions);
  data.cards = deck.map(([id, revision, anchor]) => {
    const card = data.cards.find(c => c.id === id && c.revision === revision && c.status === 'study');
    if (!card) throw Error('Card revision mismatch');
    return {...reviewed(card), anchor};
  });
  let list, current;
  function show() {
    current = list.shift();
    $('answer').hidden = true;
    $('reveal').hidden = !current;
    const topic = current && document.getElementById(current.anchor)?.querySelector('h2')?.textContent;
    $('card').textContent = current ? (topic ? 'Topic: ' + topic + ' — ' : '') + current.q : 'End of this selection. Choose a deck again or try the quiz.';
  }
  function select(mode) {
    refresh();
    if (mode === 'due' && !writable) {
      $('card').textContent = 'Cannot determine due cards. Choose all cards.';
      $('answer').hidden = $('reveal').hidden = true;
      return;
    }
    list = queue(data, state, 'all', mode, dayNY());
    show();
  }
  $('due').onclick = () => select('due');
  $('all').onclick = () => select('all');
  $('reveal').onclick = () => {
    $('answer').querySelector('p').textContent = current.a;
    $('answer').querySelector('a').href = '#' + current.anchor;
    $('answer').hidden = false;
    $('reveal').hidden = true;
  };
  document.querySelectorAll('[data-rating]').forEach(button => {
    button.onclick = () => {
      refresh();
      const id = key(current);
      state.ratings[id] = rating(state.ratings[id], button.dataset.rating, dayNY(), new Date().toISOString());
      if (writable) {
        try { localStorage.setItem(storage, JSON.stringify(clean(state))); }
        catch { writable = false; warn(); }
      }
      show();
    };
  });
  select('all');
  for (const id of ['due', 'all', 'reveal']) $(id).disabled = false;
}
start().catch(() => { $('recall').textContent = 'Recall data unavailable or revised. Use the original recall page.'; });
import './workshop.mjs';
