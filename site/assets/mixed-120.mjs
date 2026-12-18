import {start, clean, submit, finish, settle, remaining, merge, results} from '../retake/mock-engine.mjs';
import {recall} from './mixed-recall.mjs';

const $ = id => document.getElementById(id);
const key = 'oddments.mpje.mixed120.20261215.v1';
const form = document.querySelector('form');
const usable = MpjeSessions.isReleaseUsable;
const element = (tag, text) => Object.assign(document.createElement(tag), {textContent:text});
const link = (url, text) => Object.assign(element('a', text), {href:url});
// Review aids only. Keep the scored manifest and saved attempts stable.
const followUp = new Map([
  ['MA-Q-0019', [['C04.03#integrity', 'Keep the electronic prescription intact']]],
  ['MA-Q-0021', [['C04.02#state', 'Find the deadline for the remainder']]],
  ['MA-Q-0024', [['C03.02#supply', 'Compare opioid use disorder treatment with other supply limits']]],
  ['MA-Q-0092', [['C04.04#supervision', 'Compare supervised administration and take-home use'],
                 ['C04.04#guide-request', 'Check an individual withholding direction']]],
  ['MA-Q-0094', [['C04.02#state', 'Contrast a patient request with a stock shortage']]],
  ['MA-Q-0120', [['C04.03#six', 'Check Schedule VI refill authority'],
                 ['C04.03#certified', 'Check who may handle the transfer']]],
  ['MA-Q-0158', [['C04.01#authority', 'Separate prescription validity from the earliest fill date']]],
  ['MA-Q-0160', [['C04.01#authority', 'Check Massachusetts validity separately']]],
  ['MA-Q-0169', [['C04.05#single', 'Compare single-drug packaging']]],
  ['MA-Q-0403', [['C04.04#supervision', 'Compare a take-home pickup with clinic administration']]],
  ['MA-Q-0427', [['C04.07#recall-check', 'Trace a product after return to stock']]]
]);
let packet, state, timer, storage = true;
function check(ok) {
  if (!ok) throw Error('This edition requires review. No substitute questions will be loaded.');
}
async function json(url) {
  const response = await fetch(url, {cache:'no-store'});
  check(response.ok);
  return response.json();
}
async function load() {
  const [bank, holds, manifest, preview] = await Promise.all([
    'generated/questions.json','verified-law/delivery-holds.json','mixed-120.json',
    'generated/preview_allowlist.json'].map(json));
  const delivery = MpjeCollections.validateDeliveryHolds(bank, holds, usable);
  const index = new Map(bank.questions.map(q => [q.question_id, q]));
  const families = new Set(), stems = new Set(), counts = [0,0,0,0];
  const allowed = new Set(preview.question_ids);
  const rules = [];
  const questions = manifest.map(([id, hash, guide]) => {
    const q = index.get(id);
    check(q && allowed.has(id) && MpjeCollections.isDeliveryUsable(q, usable, delivery)
      && hash === q.question_content_hash && q.final_adjudication.decision === 'KEEP'
      && q.independent_audit_status === 'PASSED' && q.duplicate_review_status === 'CLEAR'
      && bank.meta.development_fixture_mode === false && q.family_id && !families.has(q.family_id)
      && q.stem && !stems.has(q.stem) && q.authorities.length
      && /^learn\/C0[1-9]\.0[1-9]\.html#[a-z0-9-]+$/.test(guide));
    families.add(q.family_id);
    stems.add(q.stem);
    counts[q.area-1]++;
    const shuffled = MpjeShuffle.shuffleQuestionChoices(q, 'mixed-20261215');
    const options = shuffled.choices.map(c => ({
      id:c.source_id, label:c.id, text:c.text, rationale:q.explanation.choice_analysis[c.source_id]
    }));
    const answer = q.correct_choice_ids;
    check(options.every(o => o.text && o.rationale) && answer.length < options.length
      && answer.every(a => options.some(o => o.id === a))
      && (q.question_type === 'SBA' ? answer.length === 1 : q.question_type === 'SATA' && answer.length >= 2));
    rules.push({id, guide, text:q.explanation.core_reasoning, sources:q.authorities, date:q.last_legal_review});
    return {id, hash, options, answer, ruleId:id, area:q.area, type:q.question_type, stem:q.stem, topic:q.subtopic};
  });
  check(questions.length === 120 && counts.join() === '26,40,29,25');
  return {id:'canonical-mixed-120', version:1, questions, rules, durationSeconds:9000,
    areas:Object.fromEntries(bank.blueprint.areas.map(a => [a.area,a.name]))};
}
function warnStorage() {
  storage = false;
  $('notice').textContent = 'Storage unavailable. This attempt lasts only while this page stays open.';
}
function stored() {
  let raw;
  try { raw = localStorage.getItem(key); } catch { warnStorage(); }
  if (!raw) return null;
  const saved = clean(packet, JSON.parse(raw));
  check(saved.startedAt <= Date.now());
  return saved;
}
function stop(error) {
  clearInterval(timer);
  $('notice').textContent = error.message + ' Saved records are unchanged. Reload to check again.';
  $('active').hidden = true;
  $('start').disabled = true;
  $('loading').textContent = '';
}
function save(next) {
  if (storage) {
    try {
      const old = stored();
      if (old) next = merge(packet, old, next);
    } catch (e) { stop(e); return; }
    if (storage) {
      try { localStorage.setItem(key, JSON.stringify(next)); } catch { warnStorage(); }
    }
  }
  state = next;
  render();
}
function tick() {
  const now = Date.now(), seconds = remaining(packet,state,now);
  $('clock').textContent = Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0');
  if (!seconds) save(settle(packet,state,now));
}
function render() {
  clearInterval(timer);
  $('intro').hidden = true;
  $('active').hidden = state.finishedAt !== null;
  if (state.finishedAt !== null) return review();
  const n = state.answers.length, q = packet.questions[n];
  $('position').textContent = 'Question '+(n+1)+' of 120';
  document.querySelector('progress').value = n;
  $('stem').textContent = q.stem;
  form.reset();
  $('submit').disabled = true;
  $('submit').textContent = n === 119 ? 'Submit and finish' : 'Submit and continue';
  const single = q.type === 'SBA';
  $('choices').replaceChildren(element('legend',single ? 'Choose one answer' : 'Select all that apply'));
  for (const o of q.options) {
    const label = document.createElement('label');
    const input = Object.assign(document.createElement('input'), {
      name:'answer', type:single ? 'radio':'checkbox', value:o.id
    });
    label.append(input, o.label+'. '+o.text);
    $('choices').append(label);
  }
  $('stem').focus();
  timer = setInterval(tick,1000);
  tick();
}
function review() {
  const r = results(packet,state);
  $('result').hidden = false;
  $('score').textContent = r.right+' / 120 correct';
  $('summary').textContent = r.reason+' · '+r.answered+' submitted · '+(120-r.answered)+' unanswered · '+r.review.length+' to revisit';
  $('areas').replaceChildren(...r.areas.map(a => element('p',a.title+' · '+a.right+' / '+a.total)));
  $('review').replaceChildren(...r.items.map(({q,a,ok,rule,priority},i) => {
    const row = document.createElement('details');
    row.dataset.priority = priority;
    const outcome = !a ? 'Unanswered' : !ok ? 'Missed' : priority === 2 ? 'Uncertain correct' : 'Correct';
    row.append(element('summary',(i+1)+'. '+outcome+' · '+q.topic),element('p',q.stem));
    const prompt = recall.get(q.id);
    const feedback = document.createElement('div');
    if (prompt) {
      row.append(element('strong','Recall before looking'), element('p',prompt));
      const reveal = element('button','Check your answer and compare all options');
      reveal.className = 'button secondary';
      feedback.id = 'feedback-'+q.id;
      reveal.setAttribute('aria-controls',feedback.id);
      reveal.setAttribute('aria-expanded','false');
      feedback.hidden = true;
      reveal.onclick = () => {
        feedback.hidden = !feedback.hidden;
        reveal.setAttribute('aria-expanded',String(!feedback.hidden));
        reveal.textContent = feedback.hidden ? 'Check your answer and compare all options' : 'Hide answers';
      };
      row.append(reveal);
    }
    row.append(feedback);
    for (const o of q.options) {
      const picked = a?.selected.includes(o.id) ? ' · selected' : '';
      const status = q.answer.includes(o.id) ? 'Correct' : 'Incorrect';
      feedback.append(element('strong',o.label+'. '+o.text+' — '+status+picked),element('p',o.rationale));
    }
    feedback.append(element('p',rule.text));
    row.append(document.createElement('br'),link(rule.guide,'Related Learn section'));
    for (const [target, label] of followUp.get(q.id) || []) {
      const [unit, anchor] = target.split('#');
      row.append(document.createElement('br'), link('learn/'+unit+'.html#'+anchor, label));
    }
    row.append(element('p',q.id+' · Original legal review '+rule.date));
    for (const s of rule.sources) {
      if (/^https?:\/\//.test(s.url)) row.append(link(s.url,s.name+' '+(s.section || '')),document.createElement('br'));
    }
    return row;
  }));
  $('priority').onchange = () => {
    for (const row of $('review').children) row.hidden = $('priority').checked && row.dataset.priority === '3';
  };
  $('priority').onchange();
  $('score').focus();
}
form.onchange = () => {
  const data = new FormData(form);
  $('submit').disabled = !data.has('answer') || !data.has('confidence');
};
form.onsubmit = e => {
  e.preventDefault();
  if ($('submit').disabled) return;
  const data = new FormData(form);
  save(submit(packet,state,data.getAll('answer'),data.get('confidence'),Date.now()));
};
$('end').onclick = () => {
  if (confirm('Finish this attempt permanently? Unanswered questions earn zero.')) save(finish(packet,state,Date.now()));
};
load().then(p => {
  packet = p;
  state = stored();
  if (state) return render();
  check(Date.now() < Date.parse('2027-03-01T00:00:00-05:00'));
  $('loading').textContent = '120 released items checked. Review begins after submission.';
  $('start').disabled = false;
  $('start').onclick = () => save(start(packet,Date.now()));
}).catch(stop);
