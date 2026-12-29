import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {validate,fingerprint,start,clean,remaining,settle,submit,finish,merge,results} from '../site/retake/mock-engine.mjs';
const p=JSON.parse(fs.readFileSync(new URL('../site/retake/mock-a-data.json',import.meta.url)));
const data=JSON.parse(fs.readFileSync(new URL('../site/retake/study-data.json',import.meta.url)));
const t=1000000;
test('120 source-linked questions, 22 competencies, 109 SBA and 11 SATA',()=>{assert.equal(validate(p),true);assert.equal(p.questions.filter(q=>q.type==='SATA').length,11);assert.equal(p.rules.length,116);for(const r of p.rules){const [f,id]=r.guide.split('#');const html=fs.readFileSync(new URL('../site/retake/'+f,import.meta.url),'utf8');if(id)assert.ok(html.includes('id="'+id+'"'),r.id);assert.equal(r.status,'study')}assert.equal(data.cards.length,600);assert.equal(data.sessions.length,41);assert.equal(data.cards.filter(c=>c.status==='study').length,593)});
test('deadline persists; no early feedback; confidence and exact choices required',()=>{const s=start(p,t);assert.equal(remaining(p,s,t),9000);assert.equal(remaining(p,s,t+100000),8900);assert.throws(()=>results(p,s));assert.throws(()=>submit(p,s,[],'sure',t+1));assert.throws(()=>submit(p,s,p.questions[0].answer,'bad',t+1));const next=submit(p,s,p.questions[0].answer,'sure',t+1);assert.equal(s.answers.length,0);assert.equal(next.answers.length,1);assert.equal(clean(p,next).startedAt,t);assert.equal(remaining(p,next,t+100000),8900)});
test('timeout, early finish and unanswered counts',()=>{const s=submit(p,start(p,t),p.questions[0].answer,'sure',t+1);const f=settle(p,s,t+9000001);assert.equal(f.reason,'timeout');assert.equal(f.finishedAt,t+9000000);const r=results(p,f);assert.equal(r.right,1);assert.equal(r.total,120);assert.equal(r.areas.reduce((v,a)=>v+a.unanswered,0),119);assert.equal(finish(p,s,t+2).reason,'early');assert.equal(submit(p,f,['A'],'sure',t+9000002).answers.length,1)});
test('all answers, exact-match SATA and uncertainty priority',()=>{let s=start(p,t);const idx=p.questions.findIndex(q=>q.type==='SATA');for(const [i,q] of p.questions.entries())s=submit(p,s,i===idx?q.answer.slice(0,-1):q.answer,i===idx?'sure':i===((idx+1)%120)?'guess':'sure',t+i+1);const r=results(p,s);assert.equal(s.reason,'completed');assert.equal(r.right,119);assert.equal(r.review.length,2);assert.equal(r.review[0].priority,0);assert.equal(r.review[1].priority,2)});
test('first-attempt backup restore and conflicts',()=>{const a=start(p,t),b=submit(p,a,p.questions[0].answer,'sure',t+1);assert.deepEqual(merge(p,a,b),b);assert.throws(()=>merge(p,b,start(p,t+1)));assert.throws(()=>merge(p,b,submit(p,a,p.questions[0].answer,'guess',t+1)));assert.throws(()=>clean(p,{...b,packet:'old'}));assert.throws(()=>merge(p,finish(p,a,t+1),b));assert.notEqual(fingerprint(p),fingerprint({...p,version:'changed'}))});

const forms=['b','c'].map(form=>JSON.parse(fs.readFileSync(new URL('../site/retake/mock-'+form+'-data.json',import.meta.url))));
test('Mock B/C full packets, all source links, SATA, separate first attempts',()=>{
 const seen=new Set(p.questions.map(q=>q.stem.toLowerCase().replace(/[^a-z0-9]/g,'')));
 for(const file of ['diagnostic-data.json','v3-content.json','content.json']){
  const bank=JSON.parse(fs.readFileSync(new URL('../site/retake/'+file,import.meta.url)));
  for(const q of bank.questions??[])seen.add((q.stem??q.question??'').toLowerCase().replace(/[^a-z0-9]/g,''));
 }
 for(const [index,form] of forms.entries()){
  assert.equal(validate(form),true);assert.equal(form.questions.length,120);
  assert.equal(form.questions.filter(q=>q.type==='SATA').length,[9,17][index]);
  for(const r of form.rules){const [file,id]=r.guide.split('#');const html=fs.readFileSync(new URL('../site/retake/'+file,import.meta.url),'utf8');if(id)assert.ok(html.includes('id="'+id+'"'),r.id);}
  for(const q of form.questions){const stem=q.stem.toLowerCase().replace(/[^a-z0-9]/g,'');assert.ok(!seen.has(stem),'duplicate '+q.id);seen.add(stem);}
  let state=start(form,t);assert.throws(()=>results(form,state));assert.throws(()=>clean(p,state));assert.throws(()=>clean(forms[1-index],state));
  for(const [i,q] of form.questions.entries())state=submit(form,state,q.answer,'sure',t+i+1);
  assert.equal(results(form,state).right,120);assert.equal(results(form,state).review.length,0);
  assert.throws(()=>merge(p,start(p,t),state));assert.equal(clean(form,JSON.parse(JSON.stringify(state))).reason,'completed');
 }
});

test('B/C timeout, wrong or incomplete SATA and balanced SBA positions',()=>{for(const form of forms){const counts=['A','B','C','D'].map(k=>form.questions.filter(q=>q.type==='SBA'&&q.answer[0]===k).length);assert.ok(Math.max(...counts)-Math.min(...counts)<=1);const idx=form.questions.findIndex(q=>q.type==='SATA');let s=start(form,t);for(const [i,q] of form.questions.entries())s=submit(form,s,i===idx?q.answer.slice(0,-1):q.answer,'sure',t+i+1);assert.equal(results(form,s).right,119);const timed=settle(form,submit(form,start(form,t),form.questions[0].answer,'sure',t+1),t+9000001);assert.equal(timed.reason,'timeout');assert.equal(results(form,timed).areas.reduce((n,a)=>n+a.unanswered,0),119)}});

test('Mock D: case questions, live lesson links, separate record',()=>{
 const d=JSON.parse(fs.readFileSync(new URL('../site/retake/mock-d-data.json',import.meta.url)));
 assert.equal(validate(d),true);assert.equal(d.questions.filter(q=>q.type==='SATA').length,17);
 const seen=new Set([p,...forms].flatMap(f=>f.questions.map(q=>q.stem)));
 for(const q of d.questions){assert.ok(!seen.has(q.stem),q.id);assert.doesNotMatch(q.stem,/\u00a7|\bCMR\b|\bCFR\b|M\.G\.L/,q.id)}
 for(const r of d.rules){const [f,id]=r.guide.split('#');assert.ok(fs.readFileSync(new URL('../site/retake/'+f,import.meta.url),'utf8').includes('id="'+id+'"'),r.id)}
 let s=start(d,t);for(const [i,q] of d.questions.entries())s=submit(d,s,q.answer,'sure',t+i+1);
 assert.equal(results(d,s).right,120);assert.throws(()=>clean(p,s));
});
