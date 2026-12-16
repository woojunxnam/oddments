import {dayNY, key, rating, empty, clean, merge, queue} from '../retake/study-engine.mjs';

const $ = id => document.getElementById(id);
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
    return {...card, anchor};
  });
  let list, current;
  function show() {
    current = list.shift();
    $('answer').hidden = true;
    $('reveal').hidden = !current;
    $('card').textContent = current ? current.q : 'End of this selection. Choose a deck again or try the quiz.';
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
