// Self-assessment only. Keep flags separate from scored attempts and spaced recall.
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
function keyPoint(text) {
  const box = el('aside', '', 'decision-point');
  box.append(el('strong', 'Key decision'), el('mark', text));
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
    solution.append(el('strong','Compare your answer'), answer, keyPoint(r.topic.memory),
      lesson, el('small',r.topic.cite), controls);
    const reveal = action('Show reasoning', () => {
      reveal.replaceWith(solution);
      answer.focus();
    });
    stage.replaceChildren(el('small', r.unit + ' · ' + r.kind + ' · ' + (index+1) + ' of ' + round.length),
      prompt, entry, reveal, action('End round', () => {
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
    if (rows.length > 10) tools.append(action('Quick 10', () => start(shuffle(rows.slice()).slice(0,10))));
    if (cases.length) tools.append(action('Short cases (' + cases.length + ')', () => start(shuffle(cases.slice()))));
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
async function install() {
  const res = await fetch(new URL('decision-drills.json',import.meta.url), {cache:'no-cache'});
  if (!res.ok) throw Error('Study prompts unavailable');
  const packet = await res.json();
  const all = [];
  for (const [unit, topics] of Object.entries(packet)) {
    for (const [anchor, topic] of Object.entries(topics)) {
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
    const table = reader.querySelector('#memorize');
    const launch = el('div','','drill-tools');
    const jump = el('a','Practice first ↓');
    jump.href = '#decision-practice';
    const toggle = action('Hide highlights', () => {
      const hidden = reader.classList.toggle('hide-decisions');
      toggle.textContent = hidden ? 'Show highlights' : 'Hide highlights';
      toggle.setAttribute('aria-pressed',String(!hidden));
    });
    toggle.setAttribute('aria-pressed','true');
    launch.append(jump, toggle);
    reader.querySelector('nav a[href="#memorize"]').closest('nav').after(launch);
    for (const row of table.querySelectorAll('tbody tr')) {
      const anchor = row.querySelector('a').hash.slice(1);
      const topic = packet[id][anchor];
      const target = document.getElementById(anchor);
      if (topic && target && row.querySelector('td').textContent.trim() === topic.memory.trim()) {
        target.querySelector('h2').after(keyPoint(topic.memory));
      }
    }
    (reader.querySelector('#cases') || reader.querySelector('#quiz')).after(panel);
    if (location.hash === '#decision-practice') panel.scrollIntoView({behavior:'instant'});
  }
  document.querySelectorAll('[data-drill]').forEach(host => mount(host, all));
}
install().catch(() => {
  for (const host of document.querySelectorAll('[data-drill]')) {
    host.append(el('p','Extra prompts unavailable. Use the lesson quizzes.'));
  }
});
