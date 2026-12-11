import {dayNY,empty as studyEmpty,clean as studyClean} from './study-engine.mjs';
import {empty as baselineEmpty,clean as baselineClean} from './diagnostic-engine.mjs';
import {snapshot,filterRows} from './mastery-engine.mjs';
const $=id=>document.getElementById(id), e=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;");
const focus=id=>'recall.html?card='+encodeURIComponent(id);
let data,packet;
const errors=[];
function load(key,make,validate,label){try{const raw=localStorage.getItem(key);return raw?validate(JSON.parse(raw)):make()}catch(err){errors.push(label+' record unavailable or incompatible; restore a valid backup from its own page.');return null}}
function render(){
  errors.length=0;
  const study=load('oddments.mpje.retake.study.v1',studyEmpty,studyClean,'Study'),baseline=load('oddments.mpje.retake.diagnostic.v1',()=>baselineEmpty(packet),v=>baselineClean(packet,v),'Diagnostic');
  const s=snapshot(data,study,packet,baseline,dayNY()),t=s.totals;
  $('mastery-warning').hidden=!errors.length;$('mastery-warning').textContent=errors.join(' ');
  $('reviewed-count').textContent=s.reviewed===null?'Study record unavailable':s.reviewed+' / '+s.groups.length+' sessions reviewed';
  $('rated-count').textContent=t?t.rated+' / '+t.total+' current prompts rated':'Recall evidence unavailable';
  $('due-total').textContent=t?t.due+' due now':'Due count unavailable';
  $('weak-total').textContent=t?t.weak+' latest Again / Hard':'Weakness count unavailable';
  $('delayed-total').textContent=t?t.delayed+' delayed Good self-ratings':'Delayed evidence unavailable';
  const next=$('mastery-next');
  if(s.bstate==='not-started'||s.bstate==='in-progress'){$('next-heading').textContent='Complete your first-attempt baseline';$('next-explanation').textContent='Submit all '+s.baselineTotal+' items before reviewing the diagnostic answers.';next.href='diagnostic.html';next.textContent='Start or resume baseline'}
  else if(t?.due){$('next-heading').textContent='Review '+t.due+' due prompts';$('next-explanation').textContent='Attempt each requirement before revealing it; correct Again and Hard before new material.';next.href='recall.html?mode=due';next.textContent='Review due now'}
  else if(s.diag?.review.length){$('next-heading').textContent='Correct first-attempt weaknesses';$('next-explanation').textContent='Start with the prioritized diagnostic rules below, then continue guided study.';next.href='#baseline-review';next.textContent='Review missed rules'}
  else if(s.next){$('next-heading').textContent=s.next.title;$('next-explanation').textContent=s.next.objective;next.href=s.next.guide;next.textContent='Open next guide'}
  else{$('next-heading').textContent='Continue recall and fresh assessment';$('next-explanation').textContent=study?'Reading marks do not establish mastery. Revisit difficult prompts and take fresh assessments when available.':'Study records are unavailable. Restore them or use the study path.';next.href='study.html';next.textContent='Open study path'}
  $('baseline-status').textContent=s.bstate==='complete'?s.diag.right+' / '+s.diag.total+' correct · first attempt':s.bstate==='unavailable'?'Baseline record unavailable; no score displayed.':s.submitted+' / '+s.baselineTotal+' submitted · no score or feedback until complete';
  $('mastery-areas').innerHTML=s.diag?s.diag.areas.map(a=>'<article class="panel"><h3>'+e(a.title)+'</h3><strong>'+a.right+' / '+a.total+'</strong><p class="smallprint">'+a.confidentWrong+' confident wrong · '+a.uncertain+' uncertain</p><progress value="'+a.right+'" max="'+a.total+'" aria-label="'+e(a.title)+' correct answers"></progress></article>').join(''):'';
  $('baseline-review').hidden=!s.diag;
  $('baseline-rules').innerHTML=s.diag?s.diag.review.map(r=>'<article class="mastery-row"><div><strong>'+e(r.topic)+'</strong><p class="smallprint">'+['Confident wrong','Wrong answer','Correct but uncertain'][r.priority]+' · Area '+r.area+' · '+e(r.competency)+'</p></div><div class="actions"><a href="'+e(r.guide)+'">Study exact rule</a>'+r.related.map(id=>'<a href="'+focus(id)+'">Related recall '+e(id)+'</a>').join('')+'</div></article>').join('')||'<p>No wrong or uncertain answers in this baseline. This does not establish mastery.</p>':'';
  $('mastery-sessions').innerHTML=s.groups.map(g=>'<tr><td><a href="'+e(g.guide)+'">'+e(g.title)+'</a></td><td>'+ (g.reviewed===null?'—':g.reviewed?'Reviewed':'Not marked')+'</td><td>'+(g.counts?g.counts.rated:'—')+' / '+g.total+'</td><td>'+(g.counts?.due??'—')+'</td><td>'+(g.counts?.weak??'—')+'</td><td>'+(g.counts?.delayed??'—')+'</td><td><a href="recall.html?session='+encodeURIComponent(g.id)+'">Recall</a></td></tr>').join('');
  const select=$('mastery-session');if(select.options.length===1)for(const g of s.groups){const op=document.createElement('option');op.value=g.id;op.textContent=g.title;select.append(op)}
  const rows=filterRows(s.rows,select.value,$('mastery-filter').value,$('mastery-search').value);
  $('mastery-matches').textContent=(t?rows.length+' matching prompts of '+s.eligible:'Records unavailable. Select All eligible prompts to browse.')+' · '+s.held+' source comparisons excluded.';
  $('mastery-cards').innerHTML=rows.map(r=>'<article class="mastery-row"><div><strong>'+e(r.q)+'</strong><p class="smallprint">'+e(r.title)+' · '+e(r.id)+' · '+e(r.status==='new'?'Never rated':r.status==='unavailable'?'Rating unavailable':r.rating==='good'?'Latest Good':r.rating==='hard'?'Hard':'Again')+(r.due?' · Due '+e(r.due):'')+(r.delayedGoodDay?' · Delayed Good '+e(r.delayedGoodDay):'')+'</p></div><div class="actions"><a href="'+e(r.guide)+'">Read rule</a><a href="'+focus(r.id)+'">Recall this prompt</a></div></article>').join('')||'<p>No matching prompts. Try Never rated or All eligible prompts.</p>';
}
Promise.all(['study-data.json','diagnostic-data.json'].map(x=>fetch(x).then(r=>{if(!r.ok)throw Error('Content unavailable');return r.json()}))).then(([d,p])=>{data=d;packet=p;render();for(const id of ['mastery-session','mastery-filter'])$(id).addEventListener('change',render);$('mastery-search').addEventListener('input',render);window.addEventListener('storage',render);window.addEventListener('pageshow',render);}).catch(()=>{$('mastery-warning').hidden=false;$('mastery-warning').textContent='Learning data could not be loaded. Your saved records were not changed.';});
