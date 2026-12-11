import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {empty,clean,grade,submit,queue,stats,key} from '../site/retake/advanced-engine.mjs';
const read=f=>JSON.parse(fs.readFileSync(new URL('../site/retake/'+f,import.meta.url),'utf8'));
const p=read('v3-content.json'),d=read('study-data.json');
const byRule=new Map(p.rules.map(r=>[r.id,r]));
test('182 source-linked practice items, 19 sessions and current recall mappings',()=>{
  assert.equal(p.modules.length,19);assert.equal(p.rules.length,182);assert.equal(p.questions.length,182);
  assert.equal(p.questions.filter(q=>q.type==='SATA').length,35);
  assert.equal(new Set(p.questions.map(q=>q.id)).size,182);
  assert.equal(new Set(p.questions.map(q=>q.ruleId)).size,182);
  assert.equal(d.cards.length,486);
  assert.equal(d.sessions.length,41);
  assert.equal(d.cards.filter(c=>c.status==='study').length,479);
  for(const m of p.modules){assert.equal(d.sessions.find(s=>s.id===m.id).guide,m.file);assert.equal(d.sessions.find(s=>s.id===m.id).practice,'advanced-practice.html?session='+m.id)}
  for(const q of p.questions){const r=byRule.get(q.ruleId);assert.ok(r);assert.equal(r.session,q.session);assert.equal(r.competency,q.competency);assert.equal(r.status,'study');
    assert.ok(q.answer.length>0&&q.answer.length<q.options.length);assert.equal(q.type==='SBA',q.answer.length===1);
    assert.equal(new Set(q.options.map(o=>o.id)).size,q.options.length);assert.equal(new Set(q.answer).size,q.answer.length);
    assert.ok(q.options.every(o=>o.text&&o.rationale));assert.ok(r.sourceIds.length&&r.sourceIds.every(id=>p.sources[id]?.[1].startsWith('https://')));
    assert.equal(grade(q,q.answer).correct,true);
    const [file,anchor]=r.guide.split('#');assert.ok(fs.readFileSync(new URL('../site/retake/'+file,import.meta.url),'utf8').includes('id="'+anchor+'"'));
    const card=d.cards.find(c=>c.id===r.cardId);assert.equal(card.guide,r.guide);assert.equal(card.a,r.a);assert.equal(card.session,r.session);
  }
});
test('SATA exact match exposes omissions and extra choices; invalid choices rejected',()=>{
 const q=p.questions.find(q=>q.type==='SATA'),wrong=q.options.find(o=>!q.answer.includes(o.id)).id;
 assert.equal(grade(q,q.answer.slice(1)).correct,false);
 assert.deepEqual(grade(q,q.answer.slice(1)).missing,[q.answer[0]]);
 assert.deepEqual(grade(q,[...q.answer,wrong]).extra,[wrong]);assert.throws(()=>grade(q,[]));assert.throws(()=>grade(q,[q.answer[0],q.answer[0]]));
 assert.throws(()=>grade(q,['ZZ']));assert.throws(()=>grade(p.questions.find(q=>q.type==='SBA'),['A','B']));
});
test('immutable first attempt, confidence review, revision isolation and export validation',()=>{
 const q=p.questions[0],wrong=[q.options.find(o=>!q.answer.includes(o.id)).id],t='2026-12-11T15:00:00Z';
 let s=empty();assert.equal(queue(p,s,'all','new').length,182);
 assert.throws(()=>submit(s,q,wrong,'invalid',t));s=submit(s,q,wrong,'sure',t);assert.equal(queue(p,s,'all','review').length,1);
 s=submit(s,q,q.answer,'unsure',t);assert.equal(queue(p,s,'all','review').length,1);
 s=submit(s,q,q.answer,'sure',t);assert.equal(queue(p,s,'all','review').length,0);assert.deepEqual(s.records[key(q)].first.selected,wrong);
 assert.equal(stats(p,s).firstCorrect,0);assert.equal(stats(p,s).latestSure,1);assert.equal(s.records[key(q)].count,3);
 assert.deepEqual(clean(JSON.parse(JSON.stringify(s))),s);assert.throws(()=>clean({schema:0}));
 const changed={...q,stem:q.stem+' revised'};assert.notEqual(key(changed),key(q));assert.equal(stats({...p,questions:[changed]},s).answered,0);
 assert.equal(queue(p,s,'S25','all').length,12);
});

test('V4 session coverage and preservation counts',()=>{for(const [id,n] of [['S30',10],['S31',12],['S32',8]]){assert.equal(queue(p,empty(),id,'all').length,n);assert.equal(d.cards.filter(c=>c.session===id).length,n)}assert.equal(p.questions.filter(q=>['S25','S26','S27','S28','S29'].includes(q.session)).length,48);assert.equal(d.cards.filter(c=>!['S30','S31','S32','S33','S34','S35','S36','S37','S38','S39','S40','S41','S42','S43'].includes(c.session)).length,352);});

test('V5–V7 session mappings and preservation',()=>{for(const [id,n] of [['S33',12],['S34',12],['S35',7],['S36',6],['S37',8]]){assert.equal(queue(p,empty(),id,'all').length,n);assert.equal(d.cards.filter(c=>c.session===id).length,n)}});

test('V8 final source sessions and preserved earlier practice',()=>{for(const [id,n] of [
  [
    "S38",
    6
  ],
  [
    "S39",
    12
  ],
  [
    "S40",
    8
  ],
  [
    "S41",
    9
  ],
  [
    "S42",
    14
  ],
  [
    "S43",
    10
  ]
]){assert.equal(queue(p,empty(),id,'all').length,n);assert.equal(d.cards.filter(c=>c.session===id).length,n)}assert.equal(p.questions.filter(q=>['S33','S34','S35','S36','S37'].includes(q.session)).length,45)});
