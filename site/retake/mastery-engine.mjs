import {key,clean as cleanStudy,queue,nextSession,validDay} from './study-engine.mjs';
import {clean as cleanBaseline,result,validatePacket} from './diagnostic-engine.mjs';
// Curated topic associations; not equivalence, answer keys, or demonstrated mastery.
export const related={
  "MA-RT-R1-01": [
    "RT-LICENSE-06"
  ],
  "MA-RT-R1-02": [
    "RT-LICENSE-06"
  ],
  "MA-RT-R1-03": [
    "RT-LICENSE-08"
  ],
  "MA-RT-R1-04": [
    "RT-LICENSE-08"
  ],
  "MA-RT-R1-05": [
    "RT-LICENSE-08"
  ],
  "MA-RT-R1-06": [
    "RT-STAFF-06"
  ],
  "MA-RT-R1-07": [
    "RT-STAFF-12"
  ],
  "MA-RT-R1-08": [
    "RT-STAFF-12"
  ],
  "MA-RT-R2-02": [
    "RT-RX-03"
  ],
  "MA-RT-R2-03": [
    "RT-RX-02"
  ],
  "MA-RT-R2-04": [
    "RT-ADMIN-01"
  ],
  "MA-RT-R2-05": [
    "RT-ADMIN-01"
  ],
  "MA-RT-R2-06": [
    "RT-CARE-07"
  ],
  "MA-RT-R2-07": [
    "RT-CARE-07"
  ],
  "MA-RT-R2-08": [
    "RT-PACK-11"
  ],
  "MA-RT-R3-01": [
    "RT-RX-09"
  ],
  "MA-RT-R3-02": [
    "RT-DISP-05",
    "RT-DISP-06"
  ],
  "MA-RT-R3-03": [
    "RT-DISP-07"
  ],
  "MA-RT-R3-04": [
    "RT-DISP-08"
  ],
  "MA-RT-R3-05": [
    "RT-DISP-14"
  ],
  "MA-RT-R3-08": [
    "RT-DISP-01"
  ],
  "MA-RT-R3-10": [
    "RT-DISP-03"
  ],
  "MA-RT-R3-11": [
    "RT-LABEL-01"
  ],
  "MA-RT-R3-13": [
    "RT-COMPOUND-10"
  ],
  "MA-RT-R3-14": [
    "RT-PACK-02",
    "RT-PACK-03"
  ],
  "MA-RT-R3-15": [
    "RT-PACK-01"
  ],
  "MA-RT-R3-17": [
    "RT-SAFE-05"
  ],
  "MA-RT-R3-18": [
    "RT-SAFE-10"
  ],
  "MA-RT-R4-02": [
    "RT-OPS-02"
  ],
  "MA-RT-R4-04": [
    "RT-OPS-07"
  ],
  "MA-RT-R4-06": [
    "RT-OPS-04"
  ],
  "MA-RT-R4-07": [
    "RT-OPS-05"
  ],
  "MA-RT-R4-09": [
    "RT-OPS-10",
    "RT-OPS-11"
  ],
  "MA-RT-R4-10": [
    "RT-OPS-13"
  ],
  "MA-RT-R4-11": [
    "RT-PACK-09"
  ],
  "MA-RT-R4-13": [
    "RT-STOCK-02"
  ],
  "MA-RT-R4-15": [
    "RT-COMPOUND-03"
  ],
  "MA-RT-R4-16": [
    "RT-OPS-14"
  ],
  "MA-RT-R4-17": [
    "RT-OPS-20"
  ],
  "MA-RT-R4-18": [
    "RT-INSPECT-04"
  ],
  "MA-RT-R4-19": [
    "RT-INSPECT-12"
  ],
  "MA-RT-R4-20": [
    "RT-FAC-05"
  ]
};
export function snapshot(data,study,packet,baseline,day){
  if(!validDay(day))throw Error('Invalid review date.');
  validatePacket(packet);
  const s=study===null?null:cleanStudy(study), b=baseline===null?null:cleanBaseline(packet,baseline);
  const eligible=data.cards.filter(c=>c.status==='study'), held=data.cards.filter(c=>c.status!=='study').length;
  const sessions=new Map(data.sessions.map(x=>[x.id,x]));
  const rows=eligible.map(c=>{const r=s?.ratings[key(c)]||null;return {id:c.id,session:c.session,title:sessions.get(c.session)?.title||c.session,q:c.q,guide:c.guide,rating:r?.value||null,due:r?.due||null,delayedGoodDay:r?.delayedGoodDay||null,status:!s?'unavailable':!r?'new':r.value,attention:!!r&&(r.due<=day||r.value!=='good'),isDue:!!r&&r.due<=day};});
  const sums=xs=>({total:xs.length,rated:xs.filter(x=>x.rating).length,due:xs.filter(x=>x.isDue).length,weak:xs.filter(x=>x.rating==='again'||x.rating==='hard').length,delayed:xs.filter(x=>x.delayedGoodDay).length});
  const totals=s?sums(rows):null;
  const groups=data.sessions.map(x=>({id:x.id,title:x.title,guide:x.guide,reviewed:s?!!s.sessions[x.id]?.reviewed:null,competencies:x.competencies,counts:s?sums(rows.filter(r=>r.session===x.id)):null,total:rows.filter(r=>r.session===x.id).length}));
  const reviewed=s?groups.filter(g=>g.reviewed).length:null, next=s?nextSession(data,s):null;
  const bstate=!b?'unavailable':b.answers.length===0?'not-started':b.answers.length===packet.questions.length?'complete':'in-progress';
  let diag=null;
  if(bstate==='complete'){const r=result(packet,b), rules=new Map(packet.rules.map(x=>[x.id,x])), cards=new Map(eligible.map(c=>[c.id,c]));diag={right:r.right,total:r.total,areas:r.areas,review:r.review.map(x=>{const rule=rules.get(x.q.ruleId);return {id:rule.id,topic:rule.topic,area:x.q.area,competency:rule.competency,guide:rule.guide,priority:x.priority,related:(related[rule.id]||[]).filter(id=>cards.has(id))}})};}
  return {rows,held,groups,totals,reviewed,next,bstate,submitted:b?.answers.length??null,baselineTotal:packet.questions.length,diag,eligible:eligible.length};
}
export function filterRows(rows,session='all',status='attention',search=''){
  const term=search.trim().toLowerCase();
  return rows.filter(r=>(session==='all'||r.session===session)&&
    (status==='all'||status==='attention'&&r.attention||status==='due'&&r.isDue||status==='delayed'&&r.delayedGoodDay||r.status===status)&&
    (!term||[r.q,r.title,r.id].some(x=>x.toLowerCase().includes(term))))
    .sort((a,b)=>{const rank=r=>r.rating==='again'?0:r.rating==='hard'?1:r.isDue?2:r.status==='new'?3:4;return rank(a)-rank(b);});
}
