'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const dir='site/mpje-side-notes/exam-simulation-30/', ctx={window:{}};
vm.createContext(ctx);
const sources=['E','F','G','H'],files=[...Array.from({length:6},(_,i)=>'form-e-batch0'+(i+1)+'-questions.js'),...Array.from({length:4},(_,i)=>'form-f-batch0'+(i+1)+'-questions.js'),'form-g-questions.js','form-h-questions.js',...sources.map(f=>'form-'+f.toLowerCase()+'-manifest.js'),'efgh-mix-manifest.js'];
for(const file of files)vm.runInContext(fs.readFileSync(dir+file,'utf8'),ctx);
const banks=sources.map(f=>JSON.parse(JSON.stringify(ctx.window['MPJE_CH30_FORM_'+f+'_QUESTIONS'])));
const sourceManifests=sources.map(f=>JSON.parse(JSON.stringify(ctx.window['MPJE_CH30_FORM_'+f+'_MOCK'])));
const manifest=JSON.parse(JSON.stringify(ctx.window.MPJE_CH30_EFGH_MIX_MOCK));
function fingerprint(x){let h=2166136261;const s=JSON.stringify(x);for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return(h>>>0).toString(16).padStart(8,'0');}
assert.equal(manifest.schema,'MPJE_CH30_EFGH_MIX_MOCK');assert.equal(manifest.minutes,150);
assert.equal(manifest.bankSignature,'eb00f246');assert.equal(manifest.orderSignature,'22ccd5cd');
for(const [i,f] of sources.entries()){
 const bank=banks[i],src=sourceManifests[i];
 assert.equal(bank.length,120);assert.equal(new Set(bank.map(q=>q.id)).size,120);
 assert.equal(fingerprint(bank),src.bankSignature);assert.equal(fingerprint(bank),manifest.sourceSignatures[f]);
 assert.deepEqual([...src.forms[f]].sort(),bank.map(q=>q.id).sort());
}
const bank=banks.flat(),byId=new Map(bank.map(q=>[q.id,q]));
assert.equal(bank.length,480);assert.equal(byId.size,480);assert.equal(fingerprint(bank),manifest.bankSignature);
assert.equal(fingerprint(manifest.forms),manifest.orderSignature);
const quota=[[7,10,7,6],[6,10,8,6],[7,10,7,6],[6,10,7,7]],ids=[];
for(let i=0;i<4;i++){
 const order=manifest.forms['EFGH'+(i+1)],q=order.map(id=>byId.get(id));assert.equal(order.length,120);assert.equal(new Set(order).size,120);assert.ok(q.every(Boolean));
 assert.deepEqual([1,2,3,4].map(a=>q.filter(x=>x.area===a).length),[26,40,29,25]);
 for(const [j,f] of sources.entries()){const subset=q.filter(x=>x.id.startsWith(f));assert.equal(subset.length,30);assert.deepEqual([1,2,3,4].map(a=>subset.filter(x=>x.area===a).length),quota[(i+j)%4]);}
 assert.equal(new Set(q.map(x=>x.competency)).size,22);
 assert.equal(q.filter(x=>x.kind==='single').length,[68,69,68,68][i]);
 assert.equal(q.filter(x=>x.kind==='multi').length,[52,51,52,52][i]);
 assert.ok(q.every(x=>x.choices.length===5&&x.choices.every(c=>typeof c.text==='string'&&typeof c.why==='string'&&c.why.length)&&x.correct.length&&new Set(x.correct).size===x.correct.length&&x.correct.every(c=>'ABCDE'.includes(c))));
 ids.push(...order);
}
assert.equal(ids.length,480);assert.equal(new Set(ids).size,480);assert.deepEqual(ids.sort(),bank.map(q=>q.id).sort());
const index=fs.readFileSync(dir+'index.html','utf8');for(let i=1;i<=4;i++)assert.ok(index.includes('mock-120-efgh.html?form=EFGH'+i));
console.log('PASS: 480 unchanged source items, four source hashes, combined bank and order hashes, disjoint partition, rotating area quotas, inherited tags, SBA/SATA and navigation.');
