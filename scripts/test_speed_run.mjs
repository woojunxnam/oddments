import assert from 'node:assert/strict';import fs from 'node:fs';import {validate,grade,recordRun,answerIds,isCorrect,remainingSeconds,examRun} from '../site/retake/speed-run/speed-engine.mjs';const d=JSON.parse(fs.readFileSync(new URL('../site/retake/speed-run/catalog.json',import.meta.url),'utf8'));
assert.equal(validate(d),true);
assert.equal(d.sets.length,54);assert.equal(d.sets.reduce((n,s)=>n+s.questions.length,0),1080);assert.equal(d.cmrChapters.length,15);assert.equal(d.cmr9.length,25);assert.equal(d.cmr9.filter(s=>s.setId).length,25);
assert.equal(d.sets.flatMap(s=>s.questions).filter(q=>q.type==='SATA').length,305);
for(const s of d.sets){const all=s.questions.map(q=>({id:q.id,selected:q.answer,confidence:'sure'}));assert.equal(grade(s,all,'full').right,20);const first=recordRun(s,null,all,'full',1000,600),later=recordRun(s,first,all,'full',1000+48*3600000,500);assert.equal(first.delayedRecall,false);assert.equal(later.delayedRecall,true);assert.equal(later.firstFull.at,1000);const m=all.map((a,i)=>i===0?{...a,confidence:'unsure'}:i===1?{...a,selected:s.questions[i].options.find(o=>!answerIds(s.questions[i]).includes(o.id)).id}:a);const one=recordRun(s,null,m,'full',1000,600);assert.equal(one.lastFull.right,19);assert.equal(one.weak.length,2);const retry=recordRun(s,one,all.slice(0,2),'retry',2000,60);assert.equal(retry.weak.length,0);assert.equal(retry.firstFull.right,19);assert.equal(retry.delayedRecall,false);assert.throws(()=>grade(s,[all[0],all[0]],'retry'));assert.throws(()=>grade(s,all.slice(0,19),'full'));assert.equal(remainingSeconds(s,1000,1000),1500);assert.equal(remainingSeconds(s,1000,1501000),0);const ex=examRun(s,null,all.slice(0,10),1000,1501000,'timeout');assert.equal(ex.first.right,10);assert.equal(ex.first.total,20);assert.equal(ex.first.unanswered,10);const ex2=examRun(s,ex,all,2000,3000,'complete');assert.equal(ex2.first.right,10);assert.equal(ex2.last.right,20);assert.equal(ex2.attempts,2);assert.throws(()=>examRun(s,null,all.slice(0,19),1000,2000,'complete'));assert.throws(()=>examRun(s,null,[],1000,2000,'timeout'));assert.throws(()=>recordRun(s,null,all,'exam',1000,100));for(const q of s.questions.filter(q=>q.type==='SATA')){const k=answerIds(q),wrong=q.options.find(o=>!k.includes(o.id)).id;assert.ok(isCorrect(q,[...k].reverse()));assert.ok(!isCorrect(q,k.slice(0,-1)));assert.ok(!isCorrect(q,[...k,wrong]));assert.ok(!isCorrect(q,[...k,k[0]]));assert.ok(!isCorrect(q,[]));assert.equal(grade(s,[{id:q.id,selected:[...k,wrong],confidence:'sure'}],'retry').right,0)}}
for(const s of d.sets.slice(3))for(const q of s.questions){assert.ok(d.sources[q.source]?.url);assert.ok(q.competency);assert.ok(q.options.every(o=>o.rationale))}
const bad=JSON.parse(JSON.stringify(d));bad.sets[3].questions[0].source='missing';assert.throws(()=>validate(bad));const bad2=JSON.parse(JSON.stringify(d));delete bad2.sets[3].questions[0].options[0].rationale;assert.throws(()=>validate(bad2));const bad3=JSON.parse(JSON.stringify(d));const item=bad3.sets.flatMap(s=>s.questions).find(q=>q.type==='SATA');item.answer=[item.answer[0],item.answer[0]];assert.throws(()=>validate(bad3));
console.log('Speed Run S3-C: counts, keys, exact-match SATA, weak retry, delayed recall, timeout, unanswered handling, separate exam first attempt passed');

for(const u of d.cmr9){assert.ok(u.setId);assert.ok((u.setIds||[u.setId]).every(id=>d.sets.some(s=>s.id===id)))}

for(const h of d.holds){assert.ok(Array.isArray(h.sources));assert.ok(h.sources.every(id=>d.sources[id]?.url))}

assert.equal(d.s2Sections.length,99);for(const u of d.s2Sections){assert.ok(u.setIds.length);assert.ok(u.setIds.every(id=>d.sets.some(s=>s.id===id)))}
assert.equal(d.cmrChapters.filter(c=>c.status==='AUTHOR_SET_READY_REVIEW_OPEN').length,15);

assert.equal(d.s2Sections.filter(u=>u.section.startsWith('6.')).length,18);

assert.equal(d.s2Sections.filter(u=>u.section.startsWith('8.')).length,8);
assert.equal(d.sets.filter(s=>s.chapter==='247 CMR 8.00').length,5);

for(const [ch,n] of [['7.',4],['11.',13],['21.',12]])assert.equal(d.s2Sections.filter(u=>u.section.startsWith(ch)).length,n);

for(const [ch,n] of [['10.',8],['14.',1],['15.',3],['20.',7]])assert.equal(d.s2Sections.filter(u=>u.section.startsWith(ch)).length,n);

for(const [ch,n] of [['13.',6],['16.',5]])assert.equal(d.s2Sections.filter(u=>u.section.startsWith(ch)).length,n);

// Q1–Q2 study notes and revisions: every active set has a matching, cited note.
assert.equal(Object.keys(d.studyNotes).length,d.sets.length);
assert.equal(d.quality.changed,17);assert.equal(d.progress.noteOnlyPurposeSections,5);
for(const s of d.sets){const n=d.studyNotes[s.id];assert.ok(n.title&&n.intro&&n.trap&&n.example);assert.equal(n.basisRevision,s.revision);assert.ok(n.rules.length>=4);for(const r of n.rules){const q=s.questions.find(q=>q.id===r.questionId);assert.ok(q&&r.text&&d.sources[r.source]?.url);assert.equal(r.citation,q.section);assert.equal(r.source,q.source||s.source);}}
assert.equal(d.sets.filter(s=>s.previousRevisions?.length).length,14);assert.equal(d.s2Sections.filter(s=>s.status==='NOTE_ONLY_CONTEXT').length,5);
assert.ok(!d.sets.flatMap(s=>s.questions).some(q=>/^(what does 247 CMR \d+\.00 (principally regulate|establish)|what process is principally described by 247 CMR|what is the primary purpose of 247 CMR|what is the purpose of 4\.00)/i.test(q.stem)));
console.log('Q2 note coverage, source anchors, revised-item history and low-value title screen passed');

assert.equal(Object.values(d.studyNotes).reduce((n,s)=>n+s.rules.length,0),276);
assert.ok(!d.sets.flatMap(s=>s.questions).some(q=>/^(which Massachusetts regulation is expressly referenced for emergency Schedule II|which sets of 9\.04 paragraphs|to which Massachusetts regulation does the definition of electronically transmitted prescription)/i.test(q.stem)));
