#!/usr/bin/env python3
"""Apply the reviewed F11/F12 delta; fail closed on changed scope, inputs or markup.

This script performs arithmetic and structural checks, not an independent legal
review. It never commits or pushes; the staging workflow owns those operations.
"""
from __future__ import annotations
import argparse, base64, collections, copy, gzip, hashlib, json, lzma, posixpath, re, subprocess
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from lxml import etree, html
AUD = 'docs/umpje/audits/2026-12-09-final/'

def need(ok: bool, message: str) -> None:
    if not ok: raise RuntimeError(message)

def dump(x: object) -> str: return json.dumps(x, ensure_ascii=False, indent=2)+'\n'
def load(p: Path): return json.loads(p.read_text())
def sha(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def blob(b: bytes) -> str: return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def git(root: Path,*args: str) -> str:
    r=subprocess.run(['git','-C',str(root),*args],text=True,capture_output=True)
    need(r.returncode==0,r.stderr); return r.stdout.strip()
def count(rows):
    c=collections.Counter(x['current_disposition'] for x in rows.values())
    need(set(c)<={'PASS','HOLD','REVISE'},'Unexpected disposition')
    return {k:c[k] for k in ['PASS','HOLD','REVISE']}|{'total':len(rows)}

def reconcile(root: Path,payload: dict):
    for p,h in payload['frozen_blobs'].items():need(blob((root/p).read_bytes())==h,'Frozen input changed: '+p)
    matrix=load(root/'docs/umpje/coverage-matrix.json')
    units=[u for c in matrix['chapters'] for u in c['units']]
    need(len(units)==300 and len({u['id'] for u in units})==300,'Coverage IDs')
    scopes={u['id']:u['scope_target'] for u in units}
    pairs=re.findall(r'^\| (CH\d{2}-U\d{2}) \| [^|]+ \| ([A-Z_]+) \|',(root/'docs/umpje/LEGAL_COVERAGE_MATRIX.md').read_text(),re.M)
    need(len(pairs)==300 and scopes=={'UMPJE-'+i:s for i,s in pairs},'Frozen scopes differ between registers')
    base=load(root/AUD/'objective_dispositions.json');prior=load(root/AUD/'f9-objective-adjudication.json')
    need(len(base['objectives'])==300,'Baseline size')
    rows={r['objective_id']:copy.deepcopy(r) for r in base['objectives']}
    need(set(rows)==set(scopes) and count(rows)=={'PASS':68,'HOLD':232,'REVISE':0,'total':300},'Baseline ID/count mismatch')
    overrides=copy.deepcopy(prior['overrides'])
    need(len(overrides)==len({o['objective_id'] for o in overrides})==24,'Prior override uniqueness')
    for o in overrides:
        i=o['objective_id'];need(o['frozen_scope']==scopes[i],'Prior override scope')
        rows[i]['current_disposition']=o['current_disposition']; rows[i]['prior_cumulative_adjudication']=copy.deepcopy(o)
    need(count(rows)=={'PASS':92,'HOLD':208,'REVISE':0,'total':300},'F9 reconciliation')
    d11=json.loads(payload['files'][AUD+'f11-objective-adjudication-delta.json'])
    need(len(d11['objectives'])==len({d['objective_id'] for d in d11['objectives']})==26,'F11 unique decisions')
    for d in d11['objectives']:
        i=d['objective_id'];need(scopes[i]==d['frozen_scope']=='FEDERAL','F11 frozen scope')
        need(rows[i]['current_disposition']==d['previous_disposition']=='HOLD','F11 prior decision')
        rows[i]['current_disposition']=d['current_disposition'];rows[i]['f11_decision']=copy.deepcopy(d)
        if d['current_disposition']=='PASS':
            need(not d['material_edit_required'],'Self-authored F11 correction cannot pass')
            overrides.append(dict(objective_id=i,objective=d['objective'],previous_disposition='HOLD',current_disposition='PASS',frozen_scope='FEDERAL',bounded_scope=d['finding'],independent_evidence=['f11-independent-review.md','f11-objective-adjudication-delta.json'],formal_release_approval=False))
        else:need(d['current_disposition']=='HOLD' and d['blocker_category']=='independent_review','F11 remaining blocker')
    need(count(rows)==payload['expected_f11_counts'],'F11 totals')
    need(len(overrides)==len({o['objective_id'] for o in overrides})==38,'F11 overrides')
    for i,r in rows.items():r['frozen_scope']=scopes[i]
    l11=dict(schema_version='1.0',review_date='2026-12-10',review_batch='F11',frozen_baseline={'path':'objective_dispositions.json','git_blob_sha':payload['frozen_blobs'][AUD+'objective_dispositions.json'],'modified':False},prior_adjudication={'path':'f9-objective-adjudication.json','git_blob_sha':payload['frozen_blobs'][AUD+'f9-objective-adjudication.json']},overrides=copy.deepcopy(overrides),objectives=copy.deepcopy([rows[i] for i in sorted(rows)]),current_counts=count(rows),remaining_hold_counts_by_frozen_scope=dict(collections.Counter(scopes[i] for i,r in rows.items() if r['current_disposition']=='HOLD')),state_evidence=copy.deepcopy(prior['state_evidence']),state_cells_changed=0,new_F11_objective_ids=[d['objective_id'] for d in d11['objectives'] if d['current_disposition']=='PASS'],author_corrected_pending_independent_review=[d['objective_id'] for d in d11['objectives'] if d['current_disposition']=='HOLD'],formal_guide_approval=False,canonical_verified_complete_flags_changed=False,questions_changed=False,publication='Not established by ledger generation; verify the exact resulting commit and live deployment separately.')
    d12=json.loads(payload['files'][AUD+'f12-objective-delta.json'])
    need(len(d12['objectives'])==len({d['objective_id'] for d in d12['objectives']})==10,'F12 unique decisions')
    for d in d12['objectives']:
        i=d['objective_id'];need(scopes[i]==d['frozen_scope']=='FEDERAL','F12 frozen scope')
        need(rows[i]['current_disposition']==d['previous_disposition']=='HOLD','F12 prior decision')
        rows[i]['current_disposition']=d['current_disposition'];rows[i]['f12_decision']=copy.deepcopy(d)
        if d['current_disposition']=='PASS':
            need(not d['material_teaching_edit'],'Self-authored F12 correction cannot pass')
            overrides.append(dict(objective_id=i,objective=d['objective'],previous_disposition='HOLD',current_disposition='PASS',frozen_scope='FEDERAL',bounded_scope=d['finding'],independent_evidence=['f12-federal-continuation.md','f12-objective-delta.json','f12-source-register.json'],formal_release_approval=False))
        else:need(d['current_disposition']=='HOLD' and d['blocker_category'] and d['required_action'],'Missing precise HOLD action')
    need(count(rows)==payload['expected_counts']=={'PASS':111,'HOLD':189,'REVISE':0,'total':300},'F12 totals')
    need(len(overrides)==len({o['objective_id'] for o in overrides})==43,'F12 override uniqueness')
    l12=copy.deepcopy(l11);l12.update(review_batch='F12',prior_adjudication={'path':'f11-objective-adjudication.json','integration':'Generated from the unchanged baseline, F9 and original F11 delta in this commit.'},overrides=overrides,objectives=[rows[i] for i in sorted(rows)],current_counts=count(rows),remaining_hold_counts_by_frozen_scope=dict(collections.Counter(scopes[i] for i,r in rows.items() if r['current_disposition']=='HOLD')),new_F12_objective_ids=[d['objective_id'] for d in d12['objectives'] if d['current_disposition']=='PASS'],method=d12['method'])
    l12['author_corrected_pending_independent_review'] += [d['objective_id'] for d in d12['objectives'] if d['material_teaching_edit']]
    l12['remaining_federal_holds']=[dict(objective_id=i,objective=r['objective'],blocker=r.get('f12_decision',r.get('f11_decision',{}))) for i,r in rows.items() if scopes[i]=='FEDERAL' and r['current_disposition']=='HOLD']
    need(len(l12['remaining_federal_holds'])==17,'Federal HOLD count')
    return l11,l12

def state_count(path: Path) -> dict:
    s=load(path);c=collections.Counter(v['status'] for r in s['propositions'] for v in r['adopter_review'].values())
    need(len(s['propositions'])==91 and c=={'AUTHOR_SOURCE_REVIEW_CONDITIONAL':706,'HOLD':210,'PENDING':358},'State ledger differs')
    return dict(source='docs/umpje/v2/adopter-coverage-v4.json on research',git_blob_sha=blob(path.read_bytes()),propositions=91,conditional=706,HOLD=210,PENDING=358,total=sum(c.values()),changes=0)

def question_check(root: Path) -> dict:
    found={};packets={}
    for p in sorted((root/'docs/umpje').glob('phase*/**/*.json')):
        j=load(p)
        if not isinstance(j,dict):continue
        qs=j.get('questions',[])
        for q in qs:
            if not isinstance(q,dict) or 'stem' not in q:continue
            i=q['id'];need(i not in found,'Duplicated question: '+i)
            found[i]=q;packets[str(p.relative_to(root))]=blob(p.read_bytes())
    need(len(found)==272,'Expected exactly 272 canonical draft questions')
    return dict(unique_question_ids=272,canonical_packet_count=len(packets),packet_blobs=packets,question_semantic_sha256=sha(dump(found).encode()),new_questions=0)

def status(text: str,prefix: str) -> str:
    need('## Current F12 ' not in text,'Status already integrated')
    text=re.sub(r'(?m)^## Current (F[89] )',r'## Historical \1',text)
    p='\n## Current F12 federal continuation — December 10, 2026\n\n**111 bounded PASS / 189 HOLD / 0 REVISE out of 300.** Actual full-register reconciliation integrates F11\'s fourteen earlier acceptances and five additional federal acceptances. All 300 original IDs/scopes and prior decisions are preserved; 43 unique cumulative overrides are applied once. Twelve F11 author corrections and two new F12 teaching additions remain HOLD for genuinely separate exact-text review. This continuation is not independent approval of its own edits.\n\nState evidence was separately recounted: **706 conditional / 210 HOLD / 358 PENDING out of 1,274**, unchanged. All 272 frozen question drafts and original Massachusetts materials are preserved. Formal whole-guide approval remains HOLD; Study Preview continues.\n\n'+f'[Review]({prefix}f12-federal-continuation.md) · [All 300 dispositions]({prefix}f12-objective-adjudication.json) · [Exact sources]({prefix}f12-source-register.json) · [Integration checks]({prefix}f12-integration-qa.json). CI and live publication require observation for the exact resulting main commit; a source commit alone is not deployment evidence.\n\n'
    n=text.index('\n');return text[:n+1]+p+text[n+1:]

def apply(root: Path,branch: str,payload: dict,state_file: Path) -> dict:
    need(branch in ['main','research'],'Branch selector')
    l11,l12=reconcile(root,payload);state=state_count(state_file);l12['state_evidence_recount']=state
    questions=question_check(root);before={p.name:p.read_bytes() for p in (root/'site/umpje').glob('*.html')}
    need(len(before)==40,'HTML page inventory')
    originals={};changed=set();applied=[]
    for op in payload['operations']:
        if branch not in op.get('branches',['main','research']):continue
        need(re.fullmatch(r'site/umpje/(chapter-(03|04|08|10|11|14)|appendix-a05)\.html',op['path']) is not None,'Unexpected learner edit path')
        p=root/op['path'];s=p.read_text();need(s.count(op['old'])==1,'Snippet mismatch: '+branch+' '+op['article'])
        if op['path'] not in originals:originals[op['path']]=s
        p.write_text(s.replace(op['old'],op['new'],1));changed.add(op['path']);applied.append(op)
    for path,s in originals.items():
        restored=(root/path).read_text()
        for op in reversed(applied):
            if op['path']==path:
                need(restored.count(op['new'])==1,'Reverse patch uniqueness: '+path)
                restored=restored.replace(op['new'],op['old'],1)
        need(restored==s,'Unrelated learner text changed: '+path)
    files=dict(payload['files']);files[AUD+'f11-objective-adjudication.json']=dump(l11);files[AUD+'f12-objective-adjudication.json']=dump(l12)
    for p,c in files.items():
        need(p.startswith(AUD+'f11-') or p.startswith(AUD+'f12-'),'Evidence allowlist')
        dest=root/p;need(not dest.exists(),'Would overwrite evidence: '+p);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(c);changed.add(p)
    for p,prefix in [('docs/umpje/FINAL_ACCEPTANCE.md','audits/2026-12-09-final/'),(AUD+'README.md','')]:
        dest=root/p;dest.write_text(status(dest.read_text(),prefix));changed.add(p)
    p=root/'site/umpje/index.html';s=p.read_text()
    old='92 bounded PASS, 208 HOLD, 0 unresolved REVISE findings';need(s.count(old)==1,'Index count mismatch')
    s=s.replace(old,'111 bounded PASS, 189 HOLD, 0 unresolved REVISE findings',1)
    old='F9 adds two existing federal objectives covering recall authority and conventional-packaging requests. Four other revised objectives await separate exact-draft review.'
    need(s.count(old)==1,'Index narrative mismatch')
    s=s.replace(old,'F9 added two federal objectives. F11 adds fourteen accepted objectives, now reconciled against all 300 rows; F12 accepts five further existing federal objectives. Twelve F11 author corrections and two new F12 additions remain HOLD for a genuinely separate exact-text review.',1)
    s=s.replace('f9-federal-source-review.md">latest federal review record','f12-federal-continuation.md">latest federal review record',1);p.write_text(s);changed.add('site/umpje/index.html')
    # Static HTML checks and exact MA/recall preservation.
    docs={p.name:html.fromstring(p.read_bytes()) for p in (root/'site/umpje').glob('*.html')};ids=0;newids=0;ma=0;recall=0;tables=0;links=0;outside=set();routes=[]
    for name,d in docs.items():
        old=html.fromstring(before[name]);oi=old.xpath('//@id');ni=d.xpath('//@id')
        need(len(ni)==len(set(ni)) and set(oi)<=set(ni),'Anchor loss/duplication: '+name);ids+=len(oi);newids+=len(ni)
        need(d.get('lang')=='en' and d.xpath('//meta[@name="viewport"]') and len(d.xpath('//main'))==len(d.xpath('//h1'))==1,'HTML structure: '+name)
        for cls in ['ma-comparison','recall']:
            xp='//*[contains(concat(" ",normalize-space(@class)," ")," '+cls+' ")]'
            a=[etree.tostring(x) for x in old.xpath(xp)];b=[etree.tostring(x) for x in d.xpath(xp)]
            need(a==b,'MA/recall change: '+name)
            if cls=='ma-comparison':ma+=len(a)
            else:recall+=len(a)
        for t in d.xpath('//table'):
            need(t.xpath('ancestor::*[contains(concat(" ",normalize-space(@class)," ")," table-scroll ")]'),'Unwrapped table: '+name);tables+=1
        for n in d.xpath('//*[@href] | //*[@src]'):
            raw=n.get('href') or n.get('src');u=urlsplit(urljoin('https://woojunxnam.github.io/oddments/umpje/'+name,raw))
            if u.netloc!='woojunxnam.github.io' or not u.path.startswith('/oddments/umpje/'):
                outside.add(raw);continue
            target=unquote(u.path.removeprefix('/oddments/umpje/')) or 'index.html';dest=root/'site/umpje'/target
            need(dest.is_file(),'Missing UMPJE destination: '+name+' '+raw);links+=1
            if u.fragment:
                need(target in docs and unquote(u.fragment) in docs[target].xpath('//@id'),'Broken fragment: '+name+' '+raw)
    # Every newly recorded legal-review locator must really exist in the final branch text.
    for d in json.loads(files[AUD+'f12-objective-delta.json'])['objectives']:
        for locator in d['learner_locations']:
            path,sep,anchor=locator.partition('#');need((root/path).is_file(),'Evidence file locator')
            if sep:need(anchor in docs[Path(path).name].xpath('//@id'),'Evidence anchor: '+locator)
    need(question_check(root)==questions,'Question packet changed')
    need(state_count(state_file)==state,'State evidence changed')
    for path,h in payload['frozen_blobs'].items():need(blob((root/path).read_bytes())==h,'Frozen governance modified')
    qa=dict(schema_version=1,review_date='2026-12-10',branch=branch,source_head=git(root,'rev-parse','HEAD'),static_result='PASS',legal_certification=False,counts=l12['current_counts'],prior_F9={'PASS':92,'HOLD':208,'REVISE':0,'total':300},F11=l11['current_counts'],cumulative_unique_overrides=43,original_scopes_preserved=300,hold_by_frozen_scope=l12['remaining_hold_counts_by_frozen_scope'],state_evidence=state,questions=questions,html_pages=len(docs),old_ids_preserved=ids,final_ids=newids,MA_comparison_blocks_preserved=ma,recall_sections_preserved=recall,scroll_wrapped_tables=tables,internal_umpje_destinations_checked=links,external_or_other_site_destinations_not_exhaustively_checked=len(outside),learner_edit_reversal='PASS: every byte outside exact surgical operations preserved; index is separately updated',frozen_historical_hashes=payload['frozen_blobs'],changed_files=sorted(changed),learner_fingerprints={name:{'before_sha256':sha(before[name]),'after_sha256':sha((root/'site/umpje'/name).read_bytes())} for name in sorted(docs)},limitations=['Static checks are not browser/visual accessibility checks.','External and non-UMPJE destinations not exhaustively fetched.','Same-session corrections remain HOLD; no invented independent reviewer.','CI, Pages and actual live bytes require separate observation.'])
    dest=root/AUD/'f12-integration-qa.json';need(not dest.exists(),'QA would overwrite');dest.write_text(dump(qa));changed.add(str(dest.relative_to(root)))
    # The workflow checks full-tree diff again after committing. This guard also catches untracked spillover.
    actual=set(git(root,'diff','--name-only').splitlines())|set(git(root,'ls-files','--others','--exclude-standard').splitlines())
    need(actual==changed,'Unexpected repository mutation: '+str(actual^changed))
    print(dump({k:qa[k] for k in ['branch','counts','state_evidence','html_pages','old_ids_preserved','MA_comparison_blocks_preserved','recall_sections_preserved','internal_umpje_destinations_checked']}))
    return qa

def main():
    ap=argparse.ArgumentParser();ap.add_argument('repository',type=Path);ap.add_argument('branch',choices=['main','research']);ap.add_argument('payload',type=Path);ap.add_argument('--state-file',type=Path,required=True);ap.add_argument('--payload-sha256',required=True);a=ap.parse_args()
    raw=a.payload.read_bytes();need(sha(raw)==a.payload_sha256,'Payload digest mismatch')
    data=lzma.decompress(raw) if raw.startswith(b'\xfd7zXZ') else gzip.decompress(raw)
    apply(a.repository.resolve(),a.branch,json.loads(data),a.state_file.resolve())
if __name__=='__main__':main()
