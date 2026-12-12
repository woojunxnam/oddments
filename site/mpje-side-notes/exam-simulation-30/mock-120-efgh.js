/* Isolated EFGH mixed exams; original E–H and older mixed histories are read-only. */
/* Dedicated Chapter 30 120-question timed mocks.
   Fixed, nonadaptive forms; no answers or explanations until completed.
   Existing fixed/random progress keys and question objects are not modified. */
(() => {
  'use strict';
  const KEY = 'mpje-side-notes-ch30-efgh-mix-mock120-v1';
  const LETTERS = ['A', 'B', 'C', 'D', 'E'];
  const AREA_NAMES = {1: 'Licensure / Personnel', 2: 'Pharmacist Practice', 3: 'Dispensing Requirements', 4: 'Pharmacy Operations'};
  const FORMS = ['EFGH1','EFGH2','EFGH3','EFGH4'];
  const SOURCE_FORMS = ['E','F','G','H'];
  const sourceBanks = SOURCE_FORMS.map(f=>window['MPJE_CH30_FORM_'+f+'_QUESTIONS']);
  const sourceManifests = SOURCE_FORMS.map(f=>window['MPJE_CH30_FORM_'+f+'_MOCK']);
  const questions = sourceBanks.every(Array.isArray) ? sourceBanks.flat() : [];
  const manifest = window.MPJE_CH30_EFGH_MIX_MOCK;
  const formName = f=>'EFGH Mix #'+f.slice(4);
  const progress = null; // Do not write to any source progress key.
  const byId = new Map(questions.map(q => [q.id, q]));
  const versions = window.MPJE_CH30_VERSION_HISTORY?.create(manifest, byId);
  const questionFor = (session, id) => versions ? versions.question(session, id) :
    session?.bankSignature === manifest?.bankSignature ? byId.get(id) : null;
  const excludedIds = session => versions?.excludedIds(session) || [];
  const $ = id => document.getElementById(id);
  const el = (tag, className, value) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (value !== undefined) node.textContent = value;
    return node;
  };
  const own = (object, key) => Object.prototype.hasOwnProperty.call(object || {}, key);
  const exact = (a, b) => Array.isArray(a) && Array.isArray(b) &&
    [...new Set(a)].sort().join(',') === [...new Set(b)].sort().join(',');
  function fingerprint(input) {
    let hash = 2166136261;
    for (let i = 0; i < input.length; i += 1) hash = Math.imul(hash ^ input.charCodeAt(i), 16777619);
    return (hash >>> 0).toString(16).padStart(8, '0');
  }
  function validateBank() {
    if (!manifest || manifest.schema !== 'MPJE_CH30_EFGH_MIX_MOCK' ||
        manifest.version !== 1 || manifest.minutes !== 150 || manifest.bankSize !== 480 ||
        questions.length !== 480 || byId.size !== 480) return '480-question EFGH bank is unavailable.';
    for (const [i,f] of SOURCE_FORMS.entries()) {
      const bank=sourceBanks[i], m=sourceManifests[i], sig=fingerprint(JSON.stringify(bank));
      if (bank.length!==120 || bank.some(q=>!q.id.startsWith(f)) ||
          !m || m.bankSize!==120 || m.bankSignature!==sig ||
          manifest.sourceSignatures?.[f]!==sig) return 'Source '+f+' changed or is unavailable. Saved answers are preserved; a new version is required.';
    }
    if (fingerprint(JSON.stringify(questions)) !== manifest.bankSignature) return 'Mixed bank differs from its fixed manifest. Do not score a changed bank.';
    if (fingerprint(JSON.stringify(manifest.forms)) !== manifest.orderSignature) return 'Mixed question order differs from its fixed manifest. Do not score a changed order.';
    const expected=[[7,10,7,6],[6,10,8,6],[7,10,7,6],[6,10,7,7]];
    const union=[];
    for (const [i,form] of FORMS.entries()) {
      const ids=manifest.forms?.[form];
      if (!Array.isArray(ids)||ids.length!==120||new Set(ids).size!==120||ids.some(id=>!byId.has(id))) return 'Invalid mix IDs: '+form;
      for(const [j,f] of SOURCE_FORMS.entries()) {
        const picked=ids.filter(id=>id.startsWith(f)).map(id=>byId.get(id));
        if(picked.length!==30 || expected[(i+j)%4].some((n,k)=>picked.filter(q=>q.area===k+1).length!==n)) return 'Invalid source-area quotas: '+form;
      }
      if([26,40,29,25].some((n,k)=>ids.filter(id=>byId.get(id).area===k+1).length!==n)) return 'Invalid area distribution: '+form;
      union.push(...ids);
    }
    if(union.length!==480||new Set(union).size!==480) return 'Mix family is not disjoint.';
    for(const q of questions) {
      if(![1,2,3,4].includes(q.area)||!['single','multi'].includes(q.kind)||
         !Array.isArray(q.choices)||q.choices.length!==5||q.choices.some(c=>!c||typeof c.text!=='string'||!c.why)||
         !Array.isArray(q.correct)||!q.correct.length||q.correct.some(k=>!LETTERS.includes(k))||
         new Set(q.correct).size!==q.correct.length||(q.kind==='single'&&q.correct.length!==1)||
         !q.citation||!/^https:\/\//.test(q.url)) return 'Invalid question schema: '+q.id;
    }
    return '';
  }

  function fresh() { return {version: 1, current: Object.fromEntries(FORMS.map(f=>[f,null])), history: [], activeForm: null, visibleForm: null}; }
  let state = fresh();
  let storageOK = true;
  try {
    localStorage.setItem(KEY + ':probe', '1');
    localStorage.removeItem(KEY + ':probe');
    const value = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (value && value.version === 1 && value.current && Array.isArray(value.history)) {
      state = {...fresh(), ...value, current: Object.fromEntries(FORMS.map(f=>[f,value.current[f]||null]))};
    }
  } catch (_) { storageOK = false; }
  function save() {
    if (!storageOK) return false;
    try { localStorage.setItem(KEY, JSON.stringify(state)); return true; }
    catch (_) {
      storageOK = false;
      $('mock-running-note').textContent = 'Browser storage failed: changes may be lost. Check storage settings before continuing.';
      return false;
    }
  }
  function idsFor(form) { return manifest.forms[form]; }
  function visibleSession() {
    return state.visibleAttemptId ? state.history.find(s => s.attemptId === state.visibleAttemptId &&
      s.form === state.visibleForm) : state.current[state.visibleForm];
  }

  function activeSession() {
    const s = state.current[state.activeForm];
    return s && s.status === 'active' ? s : null;
  }
  function stale(s) { return !!s && (s.orderSignature !== manifest.orderSignature || !(versions ? versions.canUse(s) : s.bankSignature === manifest.bankSignature)); }
  function formatSeconds(n) {
    n = Math.max(0, Math.ceil(n));
    return Math.floor(n / 3600) + ':' + String(Math.floor(n % 3600 / 60)).padStart(2, '0') +
      ':' + String(n % 60).padStart(2, '0');
  }
  function numberText(n, singular, plural) { return n + ' ' + (n === 1 ? singular : plural); }
  function priorMockExposure() {
    const seen=new Set();
    let incomplete=false;
    function collect(store) {
      if (!store) return;
      if (!store.current || !Array.isArray(store.history)) { incomplete=true; return; }
      for(const s of [...store.history,...Object.values(store.current).filter(Boolean)]) {
        if (!s || !s.submitted || typeof s.submitted!=='object') continue;
        for (const [id,answer] of Object.entries(s.submitted)) {
          if(byId.has(id)&&Array.isArray(answer)&&answer.length) seen.add(id);
        }
      }
    }
    collect(state);
    for(const f of SOURCE_FORMS) {
      try {
        const raw=localStorage.getItem('mpje-side-notes-ch30-form-'+f.toLowerCase()+'-mock120-v1');
        if(raw!==null) collect(JSON.parse(raw));
      } catch (_) { incomplete=true; }
    }
    return {seen,incomplete};
  }
  function newSession(form) {
    const exposure = priorMockExposure();
    const before = {};
    idsFor(form).forEach(id => { before[id] = exposure.seen.has(id); });
    return {form, bankSignature: manifest.bankSignature, orderSignature: manifest.orderSignature, version: 1,
      attemptId: form + '-' + Date.now() + '-' + Math.random().toString(36).slice(2, 8),
      status: 'active', startedAt: new Date().toISOString(), deadlineAt: Date.now() + 150 * 60 * 1000,
      index: 0, draft: {}, submitted: {}, confidence: {}, exposureAtStart: before, exposureRecordsIncomplete: exposure.incomplete, syncedIds: [],
      completedAt: null, finishReason: null};
  }
  function statsFor(s) {
    if (stale(s)) return null;
    const ids = idsFor(s.form);
    const groups = Object.fromEntries([1, 2, 3, 4].map(area =>
      [area, {total: 0, submitted: 0, correct: 0}]));
    const seen = {total: 0, submitted: 0, correct: 0};
    const unseen = {total: 0, submitted: 0, correct: 0};
    const wrongTopics = {};
    const competencies = {}, criticalFlags = [], unsure = {submitted:0, correct:0};
    const sourceResults=Object.fromEntries(SOURCE_FORMS.map(f=>[f,{total:0,submitted:0,correct:0}]));
    let correct = 0, submittedCount = 0, skipped = 0;
    ids.forEach(id => {
      const q = questionFor(s, id);
      const group = groups[q.area], exposure = s.exposureAtStart[id] ? seen : unseen, origin=sourceResults[id[0]];
      origin.total += 1;
      group.total += 1;
      exposure.total += 1;
      const comp = competencies[q.competency] ||= {total:0, submitted:0, correct:0};
      comp.total += 1;
      if (own(s.submitted, id)) {
        submittedCount += 1; origin.submitted += 1; group.submitted += 1; exposure.submitted += 1; comp.submitted += 1;
        if (s.confidence?.[id] === 'unsure') unsure.submitted += 1;
        for (const flag of q.critical_error_options || []) {
          if (flag.mode === 'selected' && s.submitted[id].includes(flag.letter)) criticalFlags.push({id, letter:flag.letter, reason:flag.reason, topic:q.topic});
        }
        if (!s.submitted[id].length) skipped += 1;
      }
      if (own(s.submitted, id) && exact(s.submitted[id], q.correct)) {
        correct += 1; origin.correct += 1; group.correct += 1; exposure.correct += 1; comp.correct += 1;
        if (s.confidence?.[id] === 'unsure') unsure.correct += 1;
      } else {
        wrongTopics[q.topic] = (wrongTopics[q.topic] || 0) + 1;
      }
    });
    return {correct, total: 120, submittedCount, skipped, unanswered: 120 - submittedCount,
      percentage: Math.round(100 * correct / 120), groups, seen, unseen, competencies, criticalFlags, unsure, sourceResults, assessmentType:'retention', independentReadinessEvidence:false,
      studyTargets: {firstRecordedMixAttempt: !state.history.some(a => a.form === s.form && a.attemptId !== s.attemptId && Date.parse(a.startedAt) <= Date.parse(s.startedAt)) && !Object.values(s.exposureAtStart || {}).some(Boolean), overall: correct >= 100, areas: Object.values(groups).every(g => 4*g.correct >= 3*g.total), complete: s.finishReason === 'submitted' && submittedCount === 120, noSelectedCriticalFlags: criticalFlags.length === 0},
      excludedQuestionIds: excludedIds(s), readinessEligibleTotal: 0,
      wrongTopics: Object.entries(wrongTopics).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))};
  }
  function syncProgress(s) {
    if (!progress || typeof progress.record !== 'function' || stale(s)) return;
    const previouslySynced = new Set(s.syncedIds || []);
    // Only questions actually submitted by Next are added to global practice progress.
    idsFor(s.form).forEach(id => {
      if (!own(s.submitted, id) || previouslySynced.has(id) || excludedIds(s).includes(id)) return;
      s.syncedIds ||= [];
      s.syncedIds.push(id);
      previouslySynced.add(id);
      save(); // Mark first so a reload cannot double-count a completed mock answer.
      progress.record(id, s.submitted[id], 'mock-' + s.form);
    });
  }
  function finish(s, reason) {
    if (!s || s.status !== 'active' || stale(s)) return;
    s.status = 'completed';
    s.completedAt = new Date().toISOString();
    s.finishReason = reason;
    state.activeForm = null;
    state.visibleForm = s.form;
    state.visibleAttemptId = null;
    save();
    syncProgress(s);
    render();
  }
  function remaining(s) { return Math.max(0, Math.ceil((s.deadlineAt - Date.now()) / 1000)); }
  function checkExpiry() {
    const s = activeSession();
    if (!s) return false;
    if (stale(s)) return false;
    if (s.index >= 120 || remaining(s) === 0) {
      finish(s, s.index >= 120 ? 'submitted' : 'time-expired');
      return true;
    }
    return false;
  }
  function updateTimer() {
    if (checkExpiry()) return;
    const s = activeSession();
    if (!s || stale(s)) return;
    const left = remaining(s);
    $('mock-timer').textContent = formatSeconds(left);
    $('mock-timer').setAttribute('aria-label', formatSeconds(left) + ' remaining');
    $('mock-timer').parentElement.classList.toggle('is-urgent', left <= 5 * 60);
  }
  function statusText(form) {
    const s = state.current[form];
    if (!s) return 'Not started · 120 questions, 150 minutes';
    if (stale(s)) return 'Saved attempt uses a previous question-bank revision · review required';
    if (s.status === 'active') return 'In progress · question ' + Math.min(s.index + 1, 120) +
      ' of 120 · timer continues';
    const stats = statsFor(s);
    return 'Completed · ' + stats.correct + '/120 (' + stats.percentage + '% raw) · ' +
      new Date(s.completedAt).toLocaleDateString();
  }
  function updateDashboard() {
    for (const form of FORMS) {
      const s = state.current[form], button = $('mock-open-' + form.toLowerCase());
      $('mock-status-' + form.toLowerCase()).textContent = statusText(form);
      button.textContent = !s ? 'Start '+formName(form) :
        s.status === 'completed' ? 'View '+formName(form)+' results' : 'Resume '+formName(form);
      button.disabled = !storageOK || (activeSession() && state.activeForm !== form) || !!stale(s);
    }
  }
  function renderRunning(s) {
    $('mock-running-name').textContent = formName(s.form) + ' · Fixed form';
    $('mock-progress-bar').value = s.index;
    $('mock-position').textContent = 'Question ' + (s.index + 1) + ' of 120';
    $('mock-next').textContent = s.index === 119 ? 'Submit final answer & finish' : 'Submit answer & Next';
    const q = questionFor(s, idsFor(s.form)[s.index]);
    const card = el('article', 'exam-question mock-exam-card');
    const head = el('div', 'exam-question-head');
    head.append(el('span', 'exam-number', 'QUESTION ' + (s.index + 1) + ' / 120'),
      el('span', 'exam-kind', q.kind === 'multi' ? 'SELECT ALL THAT APPLY' : 'SINGLE BEST ANSWER'));
    // Topic labels can contain the rule being tested; reveal them only in review.
    card.append(head, el('h3', 'exam-stem', q.stem.replace(/\*\*/g, '')));
    const fieldset = el('fieldset', 'exam-choices');
    fieldset.append(el('legend', 'sr-only', 'Choose answer to question ' + (s.index + 1)));
    const selected = Array.isArray(s.draft[q.id]) ? s.draft[q.id] : [];
    q.choices.forEach((choice, i) => {
      const letter = LETTERS[i], label = el('label', 'exam-choice');
      const input = el('input', 'exam-choice-input');
      input.type = q.kind === 'multi' ? 'checkbox' : 'radio';
      input.name = 'mock-answer';
      input.value = letter;
      input.checked = selected.includes(letter);
      if (input.checked) label.classList.add('is-selected');
      label.append(input, el('span', 'exam-letter', letter),
        el('span', 'exam-choice-text', choice.text));
      input.addEventListener('change', () => {
        if (stale(s) || !activeSession() || activeSession().attemptId !== s.attemptId ||
            remaining(s) <= 0) { checkExpiry(); return; }
        const answers = [...fieldset.querySelectorAll('input:checked')].map(x => x.value).sort();
        s.draft[q.id] = answers;
        fieldset.querySelectorAll('.exam-choice').forEach(l =>
          l.classList.toggle('is-selected', l.querySelector('input').checked));
        save();
      });
      fieldset.append(label);
    });
    card.append(fieldset);
    const confidenceLabel = el('label', 'mock-review-choose', 'Confidence (optional) ');
    const confidence = el('select');
    confidence.id = 'mock-confidence';
    for (const [value, label] of [['','Not marked'],['confident','Confident'],['unsure','Unsure / guessed']]) {
      const option = el('option','',label); option.value = value; confidence.append(option);
    }
    confidence.value = s.confidence?.[q.id] || '';
    confidence.addEventListener('change', () => {
      if (activeSession()?.attemptId !== s.attemptId || stale(s) || remaining(s) <= 0) { checkExpiry(); return; }
      s.confidence ||= {}; s.confidence[q.id] = confidence.value; save();
    });
    confidenceLabel.append(confidence); card.append(confidenceLabel);
    $('mock-question').replaceChildren(card);
    $('mock-running-note').textContent = versions?.isHistorical(s) ?
      'Resuming the original saved question version. Your answers and timer are preserved; corrected questions will be identified after submission.' : '';
    updateTimer();
  }
  function nextQuestion() {
    const s = activeSession();
    if (!s || stale(s) || checkExpiry()) return;
    const id = idsFor(s.form)[s.index], selected = (s.draft[id] || []).filter(letter => LETTERS.includes(letter));
    if (!selected.length) {
      $('mock-running-note').textContent = 'Select an answer before continuing. The MPJE does not allow skipping.';
      return;
    }
    if (checkExpiry()) return;
    s.submitted[id] = [...new Set(selected)].sort();
    delete s.draft[id];
    s.index += 1;
    save();
    if (s.index === 120) finish(s, 'submitted');
    else {
      render();
      $('mock-running-title').scrollIntoView({block: 'start', behavior: 'auto'});
    }
  }
  function reviewQuestion(s, index) {
    if (stale(s)) return;
    const id = idsFor(s.form)[index], q = questionFor(s, id);
    const answer = own(s.submitted, id) ? s.submitted[id] : [];
    const checked = own(s.submitted, id);
    const excluded = excludedIds(s).includes(id);
    const changed = versions?.changed(s, id);
    const learningQuestion = changed ? byId.get(id) : q;
    const card = el('article', 'exam-question mock-review-card');
    const head = el('div', 'exam-question-head');
    head.append(el('span', 'exam-number', 'QUESTION ' + (index + 1) + ' / 120'),
      el('span', 'exam-kind', q.kind === 'multi' ? 'SELECT ALL THAT APPLY' : 'SINGLE BEST ANSWER'));
    card.append(head, el('p', 'exam-topic', 'Source Form ' + q.id[0] + ' · ' + q.id + ' · Legacy Area ' + q.area + ' · ' + q.topic),
      el('h3', 'exam-stem', q.stem.replace(/\*\*/g, '')));
    if (changed) card.append(el('p', 'exam-editor-note mock-version-notice', excluded ?
      'Historical question — original raw grade retained; excluded from readiness evidence. ' + versions.reason(s, id) :
      'Source/explanation updated; original score unchanged. The original question and answers are retained above.'));
    card.append(el('p', 'exam-feedback ' + (checked && exact(answer, q.correct) ? 'exam-right' : 'exam-wrong'),
      (excluded ? 'Original raw grade: ' : '') +
      (checked && exact(answer, q.correct) ? 'Correct' : 'Incorrect or unanswered') +
      ' · Your submitted answer: ' + (answer.length ? answer.join(', ') : 'None') +
      (versions?.isHistorical(s) ? ' · Original key: ' : ' · Key: ') + q.correct.join(', ')));
    const choices = el('div', 'exam-choices');
    q.choices.forEach((choice, i) => {
      const letter = LETTERS[i], line = el('div', 'exam-choice');
      if (q.correct.includes(letter)) line.classList.add('is-correct');
      else if (answer.includes(letter)) line.classList.add('is-wrong');
      line.append(el('span', 'exam-letter', letter), el('span', 'exam-choice-text', choice.text));
      // Use a third content column but no live input when reviewing a locked exam.
      line.style.gridTemplateColumns = '25px minmax(0,1fr)';
      choices.append(line);
    });
    card.append(choices);
    const details = el('div', 'mock-explanations');
    if (excluded) {
      details.append(el('h4', '', 'Current corrected study version'),
        el('p', 'mock-current-stem', learningQuestion.stem.replace(/\*\*/g, '')));
      learningQuestion.choices.forEach((choice, i) => details.append(
        el('p', 'mock-current-choice', LETTERS[i] + ' — ' + choice.text)));
      details.append(el('p', '', 'Current key: ' + learningQuestion.correct.join(', ') +
        '. This corrected study version does not change your original raw grade.'));
    }
    details.append(el('h4', '', changed ? 'Current EFGH Mix explanations' : 'EFGH Mix explanations'));
    if (s.confidence?.[id]) details.append(el('p','exam-editor-note','Confidence mark: ' + s.confidence[id]));
    for (const flag of q.critical_error_options || []) if (flag.mode === 'selected' && answer.includes(flag.letter)) {
      details.append(el('p','exam-editor-note','Critical legal-error flag · ' + flag.letter + ': ' + flag.reason));
    }
    learningQuestion.choices.forEach((choice, i) => details.append(el('p', '', LETTERS[i] + ' — ' + choice.why)));
    if (learningQuestion.note) details.append(el('p', 'exam-editor-note', 'Editorial note: ' + learningQuestion.note));
    if (learningQuestion.legalHold) details.append(el('p', 'exam-editor-note',
      'Legal source/scope review remains pending: ' + learningQuestion.legalHold));
    const source = el('p', 'exam-reference', learningQuestion.citation + ' · Source noted: ' +
      (learningQuestion.verified || 'date not listed') + ' · ');
    const link = el('a', '', 'Linked legal source');
    link.href = learningQuestion.url; link.rel = 'noopener noreferrer'; link.target = '_blank';
    source.append(link);
    for (const [i,url] of (learningQuestion.source_urls || []).entries()) if (url !== learningQuestion.url) {
      const extra = el('a','',' · Source ' + (i+1)); extra.href=url; extra.rel='noopener noreferrer'; extra.target='_blank'; source.append(extra);
    }
    card.append(details, source);
    $('mock-review').replaceChildren(card);
  }
  function scoreItem(value, label) {
    const div = el('div', 'mock-score-item');
    div.append(el('strong', '', String(value)), el('span', '', label));
    return div;
  }
  function renderResults(s) {
    const summary = statsFor(s);
    if (!summary) return;
    $('mock-retake').disabled = !!state.visibleAttemptId;
    $('mock-latest-attempt').hidden = !state.visibleAttemptId;
    $('mock-results-heading').textContent = formName(s.form) + ' · Results';
    const start = new Date(s.startedAt).getTime(), end = new Date(s.completedAt).getTime();
    const elapsed = Math.max(0, Math.min(9000, Math.round((end - start) / 1000)));
    $('mock-score').replaceChildren(scoreItem(summary.correct + '/120', 'Correct answers'),
      scoreItem(summary.percentage + '%', 'Raw practice score'),
      scoreItem(formatSeconds(elapsed), 'Time elapsed'));
    $('mock-result-note').textContent =
      (s.finishReason === 'time-expired' ? 'The 150-minute timer expired. ' :
       s.finishReason === 'early' ? 'You ended this attempt early. ' : 'All 120 questions were reached. ') +
      summary.submittedCount + '/120 submitted · ' +
      summary.unanswered + ' unanswered when the exam ended. Every unsubmitted answer counts as incorrect. ' +
      'NABP does not calculate an MPJE pass/fail result from this raw percentage.';
    if (versions?.isHistorical(s)) {
      $('mock-result-note').textContent += ' Original raw score preserved from the saved exam version.';
      if (summary.excludedQuestionIds.length) $('mock-result-note').textContent +=
        ' Excluded from readiness evidence: ' + summary.excludedQuestionIds.join(', ') +
        '. Use the corrected study versions in review.';
    }
    const areaList = el('div', 'mock-area-list');
    for (const area of [1, 2, 3, 4]) {
      const g = summary.groups[area], line = el('div', 'mock-area-line');
      const percentage = Math.round(100 * g.correct / g.total);
      line.append(el('strong', '', 'Legacy Area ' + area + ' · ' + AREA_NAMES[area]),
        el('span', '', g.correct + '/' + g.total));
      const bar = el('progress');
      bar.max = g.total; bar.value = g.correct;
      bar.setAttribute('aria-label', 'Legacy Area ' + area + ' ' + percentage + '%');
      line.append(bar); areaList.append(line);
    }
    $('mock-area-results').replaceChildren(areaList);
    const origins=el('div','mock-area-list');
    for (const f of SOURCE_FORMS) {const g=summary.sourceResults[f],row=el('div','mock-area-line'),bar=el('progress');bar.max=g.total;bar.value=g.correct;bar.setAttribute('aria-label','Source Form '+f);row.append(el('strong','','Form '+f),el('span','',g.correct+'/'+g.total),bar);origins.append(row);}
    $('mock-source-results').replaceChildren(origins);
    const readiness = summary.studyTargets;
    const readinessLines = [
      'Retention and consistency assessment using previously authored E–H questions; this is not independent readiness evidence.',
      (s.exposureRecordsIncomplete ? 'Some prior records could not be read; the recorded-exposure count may be incomplete.' : 'Exposure counts include recorded submitted answers in E–H and EFGH mixes at the time this attempt started.'),
      'Study targets: at least 100/120 (' + (readiness.overall?'met':'not met') + '); at least 75% in every Area (' + (readiness.areas?'met':'not met') + '); all 120 submitted in time (' + (readiness.complete?'met':'not met') + ').',
      readiness.noSelectedCriticalFlags ? 'No selected critical-error flags were recorded for the tagged questions.' : 'Selected critical-error flags need review.',
      'These are study targets, not validated cut scores. Competency tags are inherited from source banks; E/F tags were not independently validated. Critical-error tags are available for G/H only and are not exhaustive.'
    ];
    $('mock-readiness').replaceChildren(...readinessLines.map(t=>el('p','',t)));
    const competencyList = el('div','mock-area-list');
    for (const [code,g] of Object.entries(summary.competencies).sort(([a],[b])=>a.localeCompare(b))) {
      const row=el('div','mock-area-line'), bar=el('progress');
      bar.max=g.total; bar.value=g.correct; bar.setAttribute('aria-label','Competency '+code);
      row.append(el('strong','','Competency '+code),el('span','',g.correct+'/'+g.total),bar); competencyList.append(row);
    }
    $('mock-competency-results').replaceChildren(competencyList);
    const critical = [el('p','','Unsure / guessed: '+summary.unsure.submitted+' marked; '+summary.unsure.correct+' correct. Unmarked confidence is not inferred.'),
      el('p','','Selected G/H critical-error flags: '+summary.criticalFlags.length+'. Review each flagged rule using a fresh scenario; zero flags alone does not establish competence.')];
    for (const flag of summary.criticalFlags) critical.push(el('p','exam-editor-note',flag.id+' · '+flag.topic+' · '+flag.letter+': '+flag.reason));
    $('mock-critical-results').replaceChildren(...critical);
    const exposure = el('div', 'mock-exposure-grid');
    for (const [key, label] of [['unseen', 'No prior submitted answer recorded in this browser'], ['seen', 'Previously submitted in this browser']]) {
      const g = summary[key], box = el('div');
      box.append(el('strong', '', g.correct + '/' + g.submitted),
        el('span', '', label + ' · ' + g.total + ' assigned · ' +
          g.submitted + ' submitted · ' +
          (g.submitted ? Math.round(100 * g.correct / g.submitted) + '% correct' : 'no submitted answers')));
      exposure.append(box);
    }
    $('mock-exposure-results').replaceChildren(exposure);
    $('mock-weak-topics').textContent = summary.wrongTopics.length ?
      summary.wrongTopics.slice(0, 7).map(([topic, n]) => topic + ' (' + n + ')').join(' · ') :
      'No incorrect answers.';
    const picker = $('mock-review-picker');
    picker.replaceChildren();
    idsFor(s.form).forEach((id, i) => {
      const q = questionFor(s, id), option = el('option', '', (i + 1) + ' · ' + q.topic +
        (own(s.submitted, id) && exact(s.submitted[id], q.correct) ? ' · correct' : ' · review'));
      option.value = String(i);
      picker.append(option);
    });
    picker.value = '0';
    reviewQuestion(s, 0);
    const past = state.history.filter(x => x.form === s.form && x.status === 'completed');
    const rows = past.map(old => {
      const row = el('p');
      const score = statsFor(old);
      row.append(el('span', '', new Date(old.completedAt).toLocaleString() + (score ?
        ' · ' + score.correct + '/120 (' + score.percentage + '% original raw) · ' + old.finishReason :
        ' · Original question version unavailable; score not recomputed.')));
      if (score) {
        if (score.excludedQuestionIds.length) row.append(el('span', '',
          ' · Excluded from readiness evidence: ' + score.excludedQuestionIds.join(', ') + '. '));
        const open = el('button', 'mock-secondary', 'Review saved attempt');
        open.type = 'button';
        open.addEventListener('click', () => {
          state.visibleAttemptId = old.attemptId;
          state.visibleForm = old.form;
          save(); render();
        });
        row.append(open);
      }
      return row;
    });
    $('mock-history').replaceChildren(...(rows.length ? rows :
      [el('p', '', 'No older saved attempts for this form.')]));
  }
  function render() {
    const bankError = validateBank();
    if(!bankError) updateDashboard();
    const s = activeSession();
    if (s && !stale(s) && remaining(s) <= 0) { finish(s, 'time-expired'); return; }
    const visible = visibleSession();
    const isRunning = !!s && !stale(s);
    const isDone = !isRunning && !!visible && visible.status === 'completed' && !stale(visible);
    $('mock-dashboard').hidden = isRunning;
    $('mock-running').hidden = !isRunning;
    $('mock-completed').hidden = !isDone;
    if (bankError || !storageOK || (s && stale(s)) || (visible && stale(visible))) {
      $('mock-error').hidden = false;
      $('mock-error').textContent = bankError || (!storageOK ?
        'This browser cannot persist exam answers. Enable site storage to use full-length timed exams.' :
        'The saved exam has an unrecognized question version. Its answers are preserved; scoring and review are blocked to prevent using changed questions.');
      return;
    }
    $('mock-error').hidden = true;
    if (isRunning) renderRunning(s);
    if (isDone) renderResults(visible);
    const active = activeSession();
    $('mock-message').textContent = active ?
      formName(active.form) + ' is active. Finish it before starting the other form; its timer continues even if you leave this page.' :
      'Four disjoint EFGH mixes reuse the 480 E–H questions. Their histories are separate from the original forms and earlier mixes.';
  }
  function openForm(form) {
    if (validateBank() || !storageOK) return;
    const active = activeSession();
    if (active && active.form !== form) return;
    const current = state.current[form];
    if (stale(current)) return;
    state.visibleAttemptId = null;
    if (current && current.status === 'completed') {
      state.visibleForm = form; save(); render(); return;
    }
    if (!current) {
      if (!window.confirm('Start ' + formName(form) + '? You will have 150 continuous minutes. No backtracking or in-exam explanations.')) return;
      state.current[form] = newSession(form);
    }
    state.activeForm = form;
    state.visibleForm = form;
    state.visibleAttemptId = null;
    save(); render();
    $('mock-running-title').scrollIntoView({block: 'start', behavior: 'auto'});
  }
  function retake() {
    const form = state.visibleForm, session = state.current[form];
    if (!session || session.status !== 'completed' || activeSession() || stale(session) || state.visibleAttemptId) return;
    if (!window.confirm('Retake ' + formName(form) + '? Your completed attempt is saved in history. The new 150-minute clock starts immediately.')) return;
    state.history.push(JSON.parse(JSON.stringify(session)));
    state.current[form] = newSession(form);
    state.activeForm = form;
    state.visibleForm = form;
    state.visibleAttemptId = null;
    save(); render();
  }
  function downloadResult() {
    const session = visibleSession();
    if (!session || session.status !== 'completed' || stale(session)) return;
    const payload = {schema: 'MA_MPJE_CH30_MOCK120_RESULT', version: 1, exportedAt: new Date().toISOString(),
      manifestVersion: manifest.version, bankSignature: session.bankSignature, orderSignature: session.orderSignature, sourceSignatures: manifest.sourceSignatures,
      revisionReview: versions?.describe(session) || {bankSignature: session.bankSignature, excludedQuestionIds: []},
      session: JSON.parse(JSON.stringify(session)), stats: statsFor(session),
      note: 'Reused E–H retention practice; raw score only, never independent readiness or official NABP scoring.'};
    const blob = new Blob([JSON.stringify(payload, null, 2)], {type: 'application/json'});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url; a.download = 'mpje-ch30-mock-' + session.form + '-' +
      session.completedAt.slice(0, 10) + '.json';
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  for (const form of FORMS) $('mock-open-'+form.toLowerCase()).addEventListener('click',()=>openForm(form));
  $('mock-next').addEventListener('click', nextQuestion);
  $('mock-finish-early').addEventListener('click', () => {
    const s = activeSession();
    if (s && window.confirm('Finish now? Unsubmitted questions will count as incorrect. This attempt cannot be resumed.')) {
      finish(s, 'early');
    }
  });
  $('mock-latest-attempt').addEventListener('click', () => {
    state.visibleAttemptId = null; save(); render();
  });
  $('mock-retake').addEventListener('click', retake);
  $('mock-download').addEventListener('click', downloadResult);
  $('mock-review-picker').addEventListener('change', () => {
    const session = visibleSession();
    if (session && session.status === 'completed' && !stale(session)) reviewQuestion(session, Number($('mock-review-picker').value));
  });
  window.addEventListener('storage', event => {
    if (event.key !== KEY || !event.newValue) return;
    try {
      const next = JSON.parse(event.newValue);
      if (next && next.version === 1 && next.current) { state = next; render(); }
    } catch (_) {}
  });
  // A saved active session cannot be silently replaced by a new form.
  if (!state.activeForm) {
    for (const form of FORMS) {
      if (state.current[form]?.status === 'active') { state.activeForm = form; state.visibleForm = form; break; }
    }
  }
  if (validateBank()) {
    $('mock-error').hidden = false;
    $('mock-error').textContent = validateBank();
    for (const form of FORMS) $('mock-open-'+form.toLowerCase()).disabled = true;
  } else {
    render();
    setInterval(updateTimer, 1000);
    const wanted = new URLSearchParams(window.location.search).get('form');
    if (FORMS.includes(wanted) && !activeSession() && !state.current[wanted]) {
      $('mock-open-' + wanted.toLowerCase()).focus({preventScroll: true});
    }
  }
})();
