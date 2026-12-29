// Self-assessment only. Keep flags separate from scored attempts and spaced recall.
import {reviewed} from './old-items.mjs';

const el = (tag, text, cls) => {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (cls) node.className = cls;
  return node;
};
function action(text, run) {
  return Object.assign(el('button', text), {type:'button', onclick:run});
}
const reader = document.querySelector('main[data-unit-id]');
const prefix = 'oddments.mpje.drill.v1.';
const temporary = new Map();
function saved(key) {
  if (temporary.has(key)) return temporary.get(key);
  try { return localStorage.getItem(key); } catch { return null; }
}
// Mark the existing prose in place. A revised page that no longer matches
// must never have a rule pasted in from an older packet.
function emphasize(target, sentence) {
  const walker = document.createTreeWalker(target, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const text = walker.currentNode;
    if (!text.parentElement.closest('p:not(.cite)')) continue;
    const index = text.data.indexOf(sentence);
    if (index < 0) continue;
    const selected = text.splitText(index);
    selected.splitText(sentence.length);
    const mark = el('mark', '', 'decision-point');
    selected.replaceWith(mark);
    mark.append(selected);
    return true;
  }
  return false;
}

function trapChoices(item, onReveal) {
  const box = el('div','','trap-choices');
  box.append(el('small','Choose the better answer. Explain your choice before checking.'));
  for (const key of shuffle(['yes','no'])) {
    box.append(action(item[key], () => {
      const feedback = el('div','','trap-feedback');
      const heading = el('strong',key === 'yes' ? 'You found the deciding fact.' : 'Recheck your reasoning.');
      heading.tabIndex = -1;
      const next = el('details');
      const source = el('a','Check the official source ↗');
      source.href = item.url;
      source.target = '_blank';
      source.rel = 'noopener';
      next.append(el('summary','Check the second answer'),el('p',item.answer));
      feedback.append(heading,el('p',(key === 'yes' ? 'Your choice · ' : 'Better answer · ')+item.yes),el('p',item.a),
        el('strong',key === 'yes' ? 'Why the other answer is tempting' : 'Why your choice falls short'),el('p',item.no+' — '+item.why),
        el('strong','Try one more'),el('p',item.follow),next,source);
      box.replaceWith(feedback);
      onReveal?.();
      heading.focus();
    }));
  }
  return box;
}

function comparisonGuide(item, uid) {
  const guide = el('div','','number-guide');
  const pairs = el('dl');
  for (const [name,rule] of item.compare) pairs.append(el('dt',name),el('dd',rule));
  guide.append(pairs);
  if (item.follow) {
    const next = el('details');
    next.append(el('summary','Check your answer'),el('p', item.answer));
    guide.append(el('strong','Try a variation'),el('p',item.follow),next);
  }
  function reference(label, url) {
    const link = el('a',label+' ↗');
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener';
    guide.append(link);
  }
  if (item.related) reference('Compare the related lesson',
    new URL('../learn/'+uid+'.html#'+item.related, import.meta.url));
  for (const [label,url] of Object.entries(item.sources)) reference(label,url);
  return guide;
}

function inlineCheck(topic) {
  const challenge = topic.items.find(item => item.kind === 'What changes?');
  const items = challenge ? [challenge] : topic.items.filter(item => item.kind === 'Recall');
  if (!items.length) return null;
  const box = el('aside', '', 'apply-rule');
  box.append(el('strong',challenge ? 'What changes?' : 'Check yourself'));
  for (const item of items) {
    const reveal = el('details');
    reveal.append(el('summary','Show reasoning'),el('p',item.a));
    box.append(el('p',item.q), reveal);
  }
  return box;
}
function shuffle(list) {
  for (let i = list.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list;
}
function mount(host, all) {
  const select = host.querySelector('select');
  const matching = () => {
    if (host.hasAttribute('data-section-practice')) return all;
    const codes = (select?.value || host.dataset.drill).split(' ');
    return all.filter(r => codes.some(code => r.unit.startsWith(code)));
  };
  let rows = matching();
  const tools = el('div', '', 'drill-tools');
  const stage = el('div', '', 'drill-stage');
  const status = el('small');
  status.setAttribute('role', 'status');
  let round, index, retry;
  const missed = () => rows.filter(r => saved(r.key));
  const revisit = action('Review', () => start(missed()));
  function update() {
    const n = missed().length;
    revisit.textContent = 'Missed or unsure (' + n + ')';
    revisit.disabled = !n;
  }
  function start(items) {
    if (!items.length) { update(); return; }
    if (select) select.disabled = true;
    round = items;
    index = 0;
    retry = [];
    tools.hidden = true;
    render();
  }
  function render() {
    const r = round[index];
    const prompt = el('p',r.q,'drill-question');
    prompt.tabIndex = -1;
    const entry = el('textarea');
    entry.placeholder = 'Say it aloud or type your reasoning here.';
    entry.setAttribute('aria-label','Optional answer, not saved');
    entry.rows = 2;
    const solution = el('div', '', 'drill-solution');
    const lesson = el('a', 'Read ' + r.unit + ' · ' + r.topic.title + ' ↗');
    lesson.href = new URL('../learn/' + r.unit + '.html#' + r.anchor, import.meta.url);
    lesson.target = '_blank';
    lesson.rel = 'noopener';
    const answer = el('p', r.a);
    answer.tabIndex = -1;
    const controls = el('div', '', 'drill-tools');
    for (const [text, rating] of [['Missed','missed'],['Unsure','unsure'],['Got it','']]) {
      controls.append(action(text, () => {
        if (rating) retry.push(r);
        try {
          if (rating) localStorage.setItem(r.key,rating);
          else localStorage.removeItem(r.key);
          temporary.delete(r.key);
        } catch {
          temporary.set(r.key,rating);
          status.textContent = 'Storage unavailable. Flags last only on this page.';
        }
        document.dispatchEvent(new Event('drill-change'));
        if (++index < round.length) render();
        else {
          const done = el('p','Round complete · ' + retry.length + ' to revisit. No exam score recorded.');
          done.tabIndex = -1;
          stage.replaceChildren(done);
          if (retry.length) stage.append(action('Retry these questions', () => start(retry)));
          if (select) select.disabled = false;
          tools.hidden = false;
          done.focus();
        }
      }));
    }
    const passage = el('details', '', 'drill-passage');
    const context = el('p',r.topic.context);
    emphasize(context, r.topic.focus);
    passage.append(el('summary','See the rule in context'), context, lesson, el('small',r.topic.cite));
    solution.append(el('strong','Compare your answer'), answer);
    if (r.compare) solution.append(comparisonGuide(r,r.unit));
    solution.append(passage, controls);
    const reveal = action('Show reasoning', () => {
      reveal.replaceWith(solution);
      answer.focus();
    });
    const review = el('div','','drill-solution');
    const inputs = r.yes
      ? [trapChoices(r, () => review.append(passage, controls)), review]
      : [entry, reveal];
    stage.replaceChildren(el('small', r.unit + ' · ' + r.kind + ' · ' + (index+1) + ' of ' + round.length),
      el('small', 'Topic: ' + r.topic.title),
      prompt, ...inputs, action('End round', () => {
        stage.replaceChildren();
        if (select) select.disabled = false;
        tools.hidden = false;
        tools.querySelector('button').focus();
      }));
    prompt.focus();
  }
  function choices() {
    const cases = rows.filter(x => x.kind === 'Case');
    tools.replaceChildren();
    if (host.hasAttribute('data-section-practice')) {
      tools.append(action('Practice this rule (' + rows.length + ')',
        () => start(shuffle(rows.slice()))), revisit);
      update();
      return;
    }
    const traps = rows.filter(x => x.kind === 'Find the trap');
    if (traps.length) tools.append(action('Find the trap (' + traps.length + ')', () => start(shuffle(traps))));
    for (const kind of ['Practice decisions','MA vs Federal','Numbers & deadlines']) {
      const group = rows.filter(x => x.kind === kind);
      if (group.length) tools.append(action(kind+' ('+group.length+')', () => start(shuffle(group))));
    }
    if (rows.length > 10) tools.append(action('Quick 10', () => start(shuffle(rows.slice()).slice(0,10))));
    if (cases.length) tools.append(action('Short cases (' + cases.length + ')', () => start(shuffle(cases.slice()))));
    const variations = rows.filter(x => x.kind === 'What changes?');
    if (variations.length) tools.append(action('What changes? (' + variations.length + ')', () => start(shuffle(variations))));
    tools.append(action('Practice all (' + rows.length + ')', () => start(shuffle(rows.slice()))), revisit);
    update();
  }
  if (select) {
    host.hidden = false;
    select.onchange = () => {
      rows = matching();
      stage.replaceChildren();
      choices();
    };
  }
  choices();
  document.addEventListener('drill-change', update);
  window.addEventListener('storage', update);
  host.append(tools, stage, status);
}
// Extra checks stay closed so that the answer and the points to memorize come first.
function extras(section) {
  let box = section.querySelector(':scope > .section-more');
  if (!box) {
    box = el('details', '', 'section-more');
    box.append(el('summary', 'Check yourself on this rule'));
    section.append(box);
  }
  return box;
}
async function addComparisons() {
  const response = await fetch(new URL('../study-boundaries.html',import.meta.url), {cache:'no-cache'});
  if (!response.ok) return;
  const book = new DOMParser().parseFromString(await response.text(),'text/html');
  for (const note of book.querySelectorAll('aside.boundary-note')) {
    if (note.dataset.reader !== reader.dataset.unitId || note.dataset.version !== reader.dataset.revision) continue;
    const section = document.getElementById(note.dataset.target);
    if (section && reader.contains(section)) extras(section).append(note);
  }
}
if (reader) addComparisons().catch(() => {
  // A missing supplement must not prevent practice from loading.
});

async function install() {
  const res = await fetch(new URL('decision-drills.json',import.meta.url), {cache:'no-cache'});
  if (!res.ok) throw Error('Study prompts unavailable');
  const packet = await res.json();
  const all = [];
  for (const [unit, topics] of Object.entries(packet)) {
    for (const [anchor, topic] of Object.entries(topics)) {
      topic.items = topic.items.map(reviewed);
      for (const item of topic.items) all.push({...item, unit, anchor, topic, key:prefix+item.id+'@'+item.revision});
    }
  }
  if (reader) {
    const id = reader.dataset.unitId;
    const panel = el('section','','drill');
    panel.dataset.drill = id;
    panel.id = 'decision-practice';
    panel.append(el('h2','Test yourself · ' + id),
      el('p','Study Preview · Try without notes, compare the reasoning, then flag any gaps. Self-review only. Typed answers are not saved.'));
    const launch = el('div','','drill-tools');
    const jump = el('a','Practice first ↓');
    jump.href = '#decision-practice';
    const toggle = action('Hide highlights', () => {
      const hidden = reader.classList.toggle('hide-decisions');
      toggle.textContent = hidden ? 'Show highlights' : 'Hide highlights';
      toggle.setAttribute('aria-pressed',String(!hidden));
    });
    toggle.setAttribute('aria-pressed','true');
    const rules = [...reader.querySelectorAll('details.later, details.rule-text')];
    const expand = action('Open all full rules', () => {
      const open = !rules.every(rule => rule.open);
      for (const rule of rules) rule.open = open;
      syncLabel();
    });
    function syncLabel() {
      expand.textContent = rules.every(rule => rule.open) ? 'Close all full rules' : 'Open all full rules';
    }
    rules.forEach(rule => rule.addEventListener('toggle', syncLabel));
    launch.append(expand, jump, toggle);
    reader.querySelector('nav a[href="#memorize"]').closest('nav').after(launch);
    for (const [anchor, topic] of Object.entries(packet[id])) {
      const target = document.getElementById(anchor);
      const inline = target?.querySelector('[data-section-practice]');
      if (inline && inline.dataset.sectionPractice === anchor) {
        const cases = all.filter(r => r.unit === id && r.anchor === anchor && r.kind === 'Practice decisions');
        if (cases.length) {
          inline.classList.add('drill');
          mount(inline, cases);
          inline.hidden = false;
        }
      }
      if (!target || !emphasize(target.querySelector('.rule-text') || target,topic.focus)) continue;
      const check = inlineCheck(topic);
      if (check) extras(target).append(check);
      for (const item of topic.items.filter(i => i.compare)) {
        const law = item.kind === 'MA vs Federal';
        const exercise = el('aside','','apply-rule '+(law ? 'law-inline' : 'number-inline'));
        const reveal = el('details');
        reveal.append(el('summary',law ? 'Compare both rules and decide' : 'Show the calculation and compare'),
          el('p',item.a),comparisonGuide(item,id));
        exercise.append(el('strong',item.kind+' · Unscored'),el('p',item.q),reveal);
        extras(target).append(exercise);
      }
      const trap = topic.items.find(item => item.kind === 'Find the trap');
      if (trap) {
        const exercise = el('aside','','apply-rule trap-inline');
        exercise.append(el('strong','Find the trap · Unscored'),el('p',trap.q),trapChoices(trap));
        extras(target).append(exercise);
      }
    }
    (reader.querySelector('#cases') || reader.querySelector('#quiz')).after(panel);
    if (location.hash === '#decision-practice') {
      panel.closest('details').open = true;
      panel.scrollIntoView({behavior:'instant'});
    }
  }
  document.querySelectorAll('[data-drill]').forEach(host => mount(host, all));
}
install().catch(() => {
  for (const host of document.querySelectorAll('[data-drill]')) {
    host.append(el('p','Extra prompts unavailable. Use the lesson quizzes.'));
  }
});
