'use strict';
(() => {
  const STORAGE_KEY = 'oddments.mpje.retake.v1';
  const $ = id => document.getElementById(id);
  const unitMap = $('unit-map') ? JSON.parse($('unit-map').textContent) : null;
  const emptyState = () => ({schema:1,read:{},attempts:[],notes:{}});
  const escapeHTML = v => String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  let state=emptyState(), storageAvailable=true, data, currentId, selected=[], confidence='', displayedAttempt=null;
  try { const raw=localStorage.getItem(STORAGE_KEY); if(raw) state=validateState(JSON.parse(raw)); if(!unitMap)localStorage.setItem(STORAGE_KEY,JSON.stringify(state)); }
  catch { storageAvailable=false; }
  function validateState(value) {
    if(!value||value.schema!==1||!Array.isArray(value.attempts)||value.attempts.length>20000) throw Error('This is not a retake progress backup.');
    const result=emptyState();
    const ids=/^MA-RETAKE-[A-Z]+-\d{3}$/;
    for(const item of value.attempts) {
      if(!item||!ids.test(item.questionId)||typeof item.revision!=='string'||item.revision.length>80||!Array.isArray(item.selected)||!item.selected.length||item.selected.length>8||!item.selected.every(x=>/^[A-H]$/.test(x))||new Set(item.selected).size!==item.selected.length||!['sure','unsure','guess'].includes(item.confidence)||typeof item.at!=='string'||!Number.isFinite(Date.parse(item.at))) throw Error('The backup has an invalid attempt.');
      result.attempts.push({questionId:item.questionId,revision:item.revision,selected:[...item.selected].sort(),confidence:item.confidence,at:item.at});
    }
    result.attempts.sort((a,b)=>a.at.localeCompare(b.at));
    if(value.read&&typeof value.read==='object')for(const [id,at] of Object.entries(value.read))if(id==='labeling-core'&&typeof at==='string'&&Number.isFinite(Date.parse(at)))result.read[id]=at;
    if(value.notes&&typeof value.notes==='object')for(const [id,n] of Object.entries(value.notes))if(ids.test(id)&&n&&typeof n==='object')result.notes[id]={reason:typeof n.reason==='string'?n.reason.slice(0,40):'',text:typeof n.text==='string'?n.text.slice(0,1000):''};
    return result;
  }
  function syncAttempts() {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw && state.attempts.length) throw Error('Storage changed');
    if (raw) state = validateState(JSON.parse(raw));
  }
  function save(noteId) {
    if(storageAvailable) try {
      if(unitMap) {
        const note = state.notes[noteId], attempt = state.attempts.at(-1);
        const raw = localStorage.getItem(STORAGE_KEY);
        if(raw) {
          const latest = validateState(JSON.parse(raw));
          if(noteId) latest.notes[noteId] = note;
          else latest.attempts.push(attempt);
          state = validateState(latest);
        }
      }
      localStorage.setItem(STORAGE_KEY,JSON.stringify(state));
    } catch { storageAvailable=false; }
    storageMessage();
  }
  function storageMessage(){const el=$('storage-warning');if(el){el.hidden=storageAvailable;el.textContent='Progress is available for this visit only because browser storage is unavailable. Export a backup before closing this page.';}}
  function attempts(q){return state.attempts.filter(a=>a.questionId===q.id&&a.revision===q.revision);}
  function correct(q,a){return !!a&&a.selected.length===q.answer.length&&q.answer.every(id=>a.selected.includes(id));}
  function needsReview(q){const a=attempts(q).at(-1);return !!a&&(!correct(q,a)||a.confidence!=='sure');}
  function sourceLinks(ids){return (ids||[]).map(id=>data.sources.find(s=>s.id===id)).filter(Boolean).map(s=>`<a href="${escapeHTML(s.url)}" target="_blank" rel="noopener noreferrer">${escapeHTML(s.section||s.title)}</a>`).join('');}
  function updateStats(){
    if($('practice-mode'))document.querySelectorAll('.topnav a').forEach(a=>{const active=$('practice-mode').value==='review'?'practice.html?mode=review':'practice.html';if(a.getAttribute('href')===active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    const answered=data.questions.filter(q=>attempts(q).length), firstRight=answered.filter(q=>correct(q,attempts(q)[0])).length, review=data.questions.filter(needsReview).length;
    if($('stat-answered'))$('stat-answered').textContent=`${answered.length} / ${data.questions.length}`;
    if($('stat-first'))$('stat-first').textContent=answered.length?`${firstRight} / ${answered.length}`:'—';
    if($('stat-review'))$('stat-review').textContent=String(review);
    if($('practice-progress'))$('practice-progress').textContent=`${answered.length} of ${data.questions.length} checks answered`;
    if($('progress-bar'))$('progress-bar').style.width=`${answered.length/data.questions.length*100}%`;
    if($('practice-first'))$('practice-first').textContent=answered.length?`First attempts: ${firstRight}/${answered.length} correct. ${review} to review.`:'No attempts yet. Start with the first question.';
    if($('read-module'))$('read-module').checked=!!state.read[data.id];
    if($('read-status'))$('read-status').textContent=state.read[data.id]?'Labeling lesson marked as read':'Labeling lesson ready to read';
  }
  function visibleQuestions(){return $('practice-mode')?.value==='review'?data.questions.filter(needsReview):data.questions;}
  function renderNavigator(){const host=$('question-dots');if(!host)return;host.replaceChildren();data.questions.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=String(i+1);b.className=[q.id===currentId?'active':'',attempts(q).length?'done':'',needsReview(q)?'review':''].filter(Boolean).join(' ');b.setAttribute('aria-label',`Question ${i+1}${needsReview(q)?', needs review':attempts(q).length?', answered':''}`);if(q.id===currentId)b.setAttribute('aria-current','step');b.addEventListener('click',()=>{if($('practice-mode'))$('practice-mode').value='all';showQuestion(q.id);});host.append(b);});}
  function showQuestion(id, fresh=false){
    const q=data.questions.find(x=>x.id===id); if(!q)return;
    currentId=q.id;displayedAttempt=fresh?null:attempts(q).at(-1)||null;selected=displayedAttempt?[...displayedAttempt.selected]:[];confidence=displayedAttempt?.confidence||'';
    const index=data.questions.indexOf(q)+1;
    $('question-host').innerHTML=`<article class="question-card" aria-labelledby="question-title"><div class="question-header"><span class="pill">${escapeHTML(q.type==='SATA'?'Select all that apply':'Single best answer')}</span><span class="qid">${index} / ${data.questions.length} · ${escapeHTML(q.id)}</span></div><p class="eyebrow">${escapeHTML(q.topic)}</p><h2 id="question-title" tabindex="-1">${escapeHTML(q.stem)}</h2><fieldset id="answer-fieldset"><legend>${q.type==='SATA'?'Select every correct option. Practice scoring requires the complete correct set.':'Choose one answer.'}</legend><div class="choices">${q.options.map(o=>`<label class="choice" data-option="${o.id}"><input type="${q.type==='SATA'?'checkbox':'radio'}" name="answer" value="${o.id}" ${selected.includes(o.id)?'checked':''} ${displayedAttempt?'disabled':''}><span class="letter">${o.id}</span><span>${escapeHTML(o.text)}</span></label>`).join('')}</div></fieldset><fieldset class="confidence" id="confidence-fieldset"><legend>How confident are you?</legend><div class="confidence-row">${[['sure','I know the rule'],['unsure','Between options'],['guess','I am guessing']].map(([v,t])=>`<label><input type="radio" name="confidence" value="${v}" ${confidence===v?'checked':''} ${displayedAttempt?'disabled':''}>${t}</label>`).join('')}</div></fieldset><div class="actions"><button type="button" class="button" id="check-answer" ${displayedAttempt?'hidden':''} disabled>Check answer</button><button type="button" class="button secondary" id="retry-question" ${displayedAttempt?'':'hidden'}>Try this again</button><button type="button" class="button secondary" id="next-question">Next question →</button></div><p class="smallprint" id="answer-hint">${displayedAttempt?'Previous attempt restored. Your first attempt stays recorded.':'Choose an answer and your confidence to check the rule.'}</p><div id="feedback" class="feedback" hidden aria-live="polite"></div></article>`;
    $('answer-fieldset').addEventListener('change',()=>{selected=[...document.querySelectorAll('input[name="answer"]:checked')].map(e=>e.value);updateCheck();});
    $('confidence-fieldset').addEventListener('change',()=>{confidence=document.querySelector('input[name="confidence"]:checked')?.value||'';updateCheck();});
    $('check-answer').addEventListener('click',()=>grade(q));
    $('retry-question').addEventListener('click',()=>showQuestion(q.id,true));
    $('next-question').addEventListener('click',()=>{const qs=visibleQuestions();const i=qs.findIndex(x=>x.id===currentId);if(!qs.length){renderEmpty();return;}showQuestion(qs[(i+1)%qs.length].id);$('question-title')?.focus({preventScroll:true});});
    if(displayedAttempt)renderFeedback(q,displayedAttempt);
    updateStats();renderNavigator();
    const u=new URL(location.href);u.searchParams.set('q',q.id);history.replaceState(null,'',u);
  }
  function updateCheck(){if($('check-answer'))$('check-answer').disabled=!selected.length||!confidence;}
  function grade(q){if(displayedAttempt||!selected.length||!confidence)return;const a={questionId:q.id,revision:q.revision,selected:[...selected].sort(),confidence,at:new Date().toISOString()};state.attempts.push(a);displayedAttempt=a;save();showQuestion(q.id);$('feedback-heading')?.focus({preventScroll:true});}
  function renderFeedback(q,a){
    const ok=correct(q,a),f=$('feedback');f.hidden=false;f.className=`feedback ${ok?'correct':'incorrect'}`;
    document.querySelectorAll('.choice').forEach(el=>{const id=el.dataset.option;if(q.answer.includes(id))el.classList.add('is-correct');else if(a.selected.includes(id))el.classList.add('is-wrong');});
    f.innerHTML=`<h3 id="feedback-heading" tabindex="-1">${ok?'Correct':'Review this rule'}</h3><p><strong>Answer: ${q.answer.join(', ')}.</strong> ${escapeHTML(q.explanation)}</p>${ok&&a.confidence!=='sure'?'<div class="callout">Correct with uncertainty: this question stays in your review list.</div>':''}<div class="source-links">${sourceLinks(q.sourceIds)}</div><div class="rationale"><strong>Every option, explained</strong>${q.options.map(o=>`<p><span class="verdict ${q.answer.includes(o.id)?'yes':'no'}">${o.id} · ${q.answer.includes(o.id)?'Correct':'Incorrect'}</span><br>${escapeHTML(o.explanation)}</p>`).join('')}</div><div class="note-fields"><label for="error-reason">What should you revisit?</label><select id="error-reason"><option value="">Choose a reason (optional)</option value="knowledge">The rule itself</option><option value="jurisdiction">Federal vs. Massachusetts</option><option value="document">Order vs. record vs. label</option><option value="exception">An exception or condition</option><option value="clock">A number or triggering event</option><option value="wording">Question or option wording</option></select><label for="personal-note">Your takeaway</label><textarea id="personal-note" maxlength="1000" placeholder="Write the rule you want to remember. Saved only in this browser."></textarea><p class="smallprint">Notes save automatically. Repeating this question is practice, not a new unseen assessment.</p></div>`;
    if (unitMap) {
      const link = document.createElement('a');
      link.href = '#' + unitMap.routes[q.id][0];
      link.className = 'back';
      link.textContent = 'Review this exact rule';
      const count = document.createElement('p');
      count.textContent = 'First attempt: ' + (correct(q, attempts(q)[0]) ? 'correct' : 'incorrect') +
        ' · Repeats: ' + (attempts(q).length - 1);
      f.querySelector('h3').after(count, link);
    }
    const note=state.notes[q.id]||{};$('error-reason').value=note.reason||'';$('personal-note').value=note.text||'';
    const saveNote=()=>{state.notes[q.id]={reason:$('error-reason').value,text:$('personal-note').value};save(q.id);};$('error-reason').addEventListener('change',saveNote);$('personal-note').addEventListener('input',saveNote);
  }
  function renderEmpty(){$('question-host').innerHTML='<div class="empty"><p class="eyebrow">Review list</p><h2>No review items yet</h2><p>Missed answers and answers marked uncertain or guessed appear here. This does not establish mastery.</p><button type="button" class="button" id="open-all">Open all labeling checks</button></div>';$('open-all').addEventListener('click',()=>{$('practice-mode').value='all';showQuestion(data.questions[0].id);});updateStats();renderNavigator();}
  function download(name,body,type){const url=URL.createObjectURL(new Blob([body],{type}));const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1500);}
  function setupBackup(){document.querySelectorAll('[data-import]').forEach(b=>b.addEventListener('click',()=>$('import-progress')?.click()));document.querySelectorAll('[data-export]').forEach(b=>b.addEventListener('click',()=>download('ma-mpje-retake-progress.json',JSON.stringify(state,null,2),'application/json')));document.querySelectorAll('[data-export-csv]').forEach(b=>b.addEventListener('click',()=>{const quote=v=>'"'+String(v).replaceAll('"','""')+'"';const rows=[['Question ID','Topic','First answer','Correct answer','First result','First confidence','Latest result','Needs review','Takeaway']];for(const q of data.questions){const a=attempts(q),first=a[0],last=a.at(-1);if(!first)continue;rows.push([q.id,q.topic,first.selected.join(' '),q.answer.join(' '),correct(q,first)?'Correct':'Incorrect',first.confidence,correct(q,last)?'Correct':'Incorrect',needsReview(q)?'Yes':'No',state.notes[q.id]?.text||'']);}download('ma-mpje-retake-review.csv','\uFEFF'+rows.map(r=>r.map(quote).join(',')).join('\r\n'),'text/csv;charset=utf-8');}));
    $('import-progress')?.addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;const status=$('backup-status');try{if(file.size>5*1024*1024)throw Error('Backup exceeds the 5 MB limit.');const incoming=validateState(JSON.parse(await file.text()));const merged=[...state.attempts,...incoming.attempts];const seen=new Set();state.attempts=merged.filter(a=>{const key=[a.questionId,a.revision,a.at,a.selected.join(''),a.confidence].join('|');if(seen.has(key))return false;seen.add(key);return true;}).sort((a,b)=>a.at.localeCompare(b.at));state.read={...incoming.read,...state.read};state.notes={...incoming.notes,...state.notes};save();updateStats();if($('question-host'))showQuestion(currentId||data.questions[0].id);status.textContent='Backup restored. Different content revisions are kept in history and excluded from current results.';}catch(err){status.textContent='Import did not complete: '+err.message;}e.target.value='';});
  }
  fetch(unitMap ? '../retake/content.json' : 'content.json').then(r=>{if(!r.ok)throw Error('Content could not load.');return r.json();}).then(d=>{
    if (unitMap) {
      const params = new URLSearchParams(location.search);
      const scope = params.get('scope') || 'mixed';
      const selected = Object.entries(unitMap.routes).filter(([, [, owner]]) =>
        scope === 'mixed' || scope === owner || scope === owner.slice(0,3));
      if (!selected.length) throw Error('No verified selection');
      d.questions = selected.map(([id, [, , revision]]) => {
        const q = d.questions.find(item => item.id === id && item.revision === revision);
        if (!q) throw Error('Revised item requires review');
        return q;
      });
      $('scope').textContent = (scope === 'mixed' ? 'Mixed' : scope) + ' · ' + selected.length + ' reused checks · author preview';
      window.addEventListener('storage', event => {
        if (event.key !== STORAGE_KEY || !storageAvailable) return;
        try { syncAttempts(); updateStats(); renderNavigator(); }
        catch { storageAvailable=false; storageMessage(); }
      });
    }
    data=d;storageMessage();updateStats();setupBackup();
    $('read-module')?.addEventListener('change',e=>{if(e.target.checked)state.read[data.id]=new Date().toISOString();else delete state.read[data.id];save();updateStats();});
    if($('question-host')){const params=new URLSearchParams(location.search);if(params.get('mode')==='review')$('practice-mode').value='review';$('practice-mode').addEventListener('change',()=>{const qs=visibleQuestions();if(qs.length)showQuestion(qs[0].id);else renderEmpty();});const qs=visibleQuestions();const requested=qs.find(q=>q.id===params.get('q'));if(qs.length)showQuestion((requested||qs[0]).id);else renderEmpty();}
  }).catch(err=>{const host=$('question-host')||$('storage-warning');if(host){host.hidden=false;host.textContent='The learning content could not load. Reload the page, or use the linked reading notes. Your saved progress has not been changed.';}console.error(err);});
})();
