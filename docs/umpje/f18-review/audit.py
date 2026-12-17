"""Recount structural links and question-writing signals without adjudicating any law."""
import argparse
import csv
import io
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
DOC = HERE.parent
ROOT = DOC.parents[1]
SITE = ROOT / 'site/umpje'
AUDIT = DOC / 'audits/2026-12-09-final'
WRITE = argparse.ArgumentParser()
WRITE.add_argument('--write', action='store_true')
UPDATE = WRITE.parse_args().write


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def save(name, rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    path = HERE / name
    if UPDATE:
        path.write_bytes(buf.getvalue().encode())
    if path.read_text(encoding='utf8') != buf.getvalue():
        raise SystemExit('Outdated report ' + name)


def flags(values):
    return '|'.join(sorted(values))


def tags_for(q):
    index = 'ABC'.index(q['correct'])
    lengths = [len(s.split()) for s in q['options']]
    others = [n for i,n in enumerate(lengths) if i != index]
    return (lengths[index] > max(others), lengths[index] < min(others))


matrix = read(DOC/'coverage-matrix.json')
units = {u['id']:u for c in matrix['chapters'] for u in c['units']}
reviews = read(AUDIT/'f16-objective-adjudication.json')['objectives']
decisions = {o['objective_id']:o['current_disposition'] for o in reviews}
assert len(reviews) == len(units) == 300 and units.keys() == decisions.keys()
assert Counter(decisions.values()) == {'HOLD':138, 'PASS':162}
baseline_decisions = decisions
plan = read(DOC/'resume-plan.json')
current = read(AUDIT/'f18-objective-adjudication.json')
reviews = current['objectives']
decisions = {o['objective_id']:o['current_disposition'] for o in reviews}
assert len(reviews) == len(decisions) == 300 and units.keys()==decisions.keys()
assert Counter(decisions.values())=={'HOLD':123,'PASS':177}
assert all(decisions[uid]=='PASS' for uid,value in baseline_decisions.items() if value=='PASS')
assert {uid for uid in decisions if decisions[uid]!=baseline_decisions[uid]}==set(current['new_F18_objective_ids'])
before_f19 = decisions
current = read(AUDIT/'f19-objective-adjudication.json')
reviews = current['objectives']
decisions = {o['objective_id']:o['current_disposition'] for o in reviews}
assert len(reviews) == len(decisions) == 300 and units.keys() == decisions.keys()
assert Counter(decisions.values()) == {'HOLD':111, 'PASS':189}
assert all(decisions[uid]=='PASS' for uid,value in before_f19.items() if value=='PASS')
assert {uid for uid in decisions if decisions[uid]!=before_f19[uid]}==set(current['new_F19_objective_ids'])
before_f20 = decisions
current = read(AUDIT/'f20a-objective-adjudication.json')
reviews = current['objectives']
decisions = {o['objective_id']:o['current_disposition'] for o in reviews}
assert units.keys()==decisions.keys() and len(reviews)==300
assert all(decisions[uid]=='PASS' for uid,value in before_f20.items() if value=='PASS')
assert {uid for uid in decisions if decisions[uid]!=before_f20[uid]}==set(current['new_F20A_objective_ids'])
assert Counter(decisions.values())=={k:v for k,v in current['current_counts'].items() if k!='total' and v}
assert current['current_counts']=={'HOLD':102,'PASS':198,'REVISE':0,'total':300}
for batch in ['f20b', 'f22', 'f23']:
    before = decisions
    current = read(AUDIT/(batch+'-objective-adjudication.json'))
    reviews = current['objectives']
    decisions = {o['objective_id']:o['current_disposition'] for o in reviews}
    assert units.keys()==decisions.keys() and len(reviews)==300
    assert all(decisions[uid]=='PASS' for uid,value in before.items() if value=='PASS')
    assert {uid for uid in decisions if decisions[uid]!=before[uid]}==set(current['new_'+batch.upper()+'_objective_ids'])
    assert Counter(decisions.values())=={k:v for k,v in current['current_counts'].items() if k!='total' and v}
    assert current['formal_guide_approval']=='HOLD' and not current['questions_changed']
assert current['current_counts']==plan['current_adjudication']['counts']
assert current['formal_guide_approval']=='HOLD' and not current['questions_changed']
batches = {o['id']:b['id'] for b in plan['batches'] for o in b['objectives']}
work = {r['id']:r for r in read(DOC/'closure-worklist-v2.json')['rows']}
assert len(batches) == sum(len(b['objectives']) for b in plan['batches']) == current['current_counts']['HOLD']
assert batches.keys() == {k for k,r in work.items() if r['current_disposition']=='HOLD'} == {uid for uid in decisions if decisions[uid]=='HOLD'}
f18 = {uid for uid,b in batches.items() if b=='F18'}
assert f18 == set(plan['f18cf']['remaining_holds']) and len(f18)==14
f18 |= set(current['new_F18_objective_ids'])
assert len(f18)==29
for uid in f18:
    batches[uid]='F18'
for uid in plan['f19']['reviewed']:
    batches[uid]='F19'
for uid in plan['f20a']['reviewed']:
    batches[uid]='F21' if uid[8:10]=='28' else 'F20A'
for batch in ['f20b', 'f22', 'f23']:
    for uid in plan[batch]['reviewed']:
        batches[uid] = ('F17-RESIDUAL' if uid[8:10]!='21' else 'F23-FEDERAL-BLOCKER') if batch=='f23' else 'F21' if uid[8:10] in ('08','15','29') else batch.upper()
assert Counter(work[uid]['substatus'] for uid,d in decisions.items() if d=='HOLD')==plan['worklist_status']
packets = read(AUDIT/'f16/question-preservation-baseline.json')['packets']
rules, drafts = {}, {}
for p in packets:
    path = p['path']
    blob = subprocess.check_output(['git','hash-object','--path='+path,path],cwd=ROOT,text=True).strip()
    assert blob == p['git_blob'], path
    packet = read(ROOT/path)
    assert len(packet['questions']) == p['questions']
    for r in packet['rules']:
        assert r['rule_id'] not in rules and set(r['unit_ids']) <= units.keys()
        rules[r['rule_id']] = r
    for q in packet['questions']:
        assert q['id'] not in drafts
        drafts[q['id']] = q
assert (len(packets),len(rules),len(drafts)) == (26,390,272)
domains = {c['number']:c['domain'] for c in matrix['chapters']}
items_by_unit = defaultdict(set)
screen = []
seen = Counter(' '.join(q['stem'].lower().split()) for q in drafts.values())
for key,q in sorted(drafts.items()):
    assert q['status']=='AUDIT_PENDING' and q['release_eligible'] is False
    assert q['type']=='SBA' and q['correct'] in ('A','B','C')
    assert len(q['options']) == len(q['rationales']) == 3
    touched = {uid for rid in q['rule_ids'] for uid in rules[rid]['unit_ids']}
    for uid in touched:
        items_by_unit[uid].add(key)
    longest,shortest = tags_for(q)
    screen.append(dict(id=key,chapter=q['chapter'],domain=domains[q['chapter']],scope=q['scope'],
                       kind=q.get('kind','UNSPECIFIED'),rule_path_units=flags(touched),
                       f18_path=flags(f18 & touched),hold_path=flags(u for u in touched if decisions[u]=='HOLD'),
                       key_uniquely_longest=int(longest),key_uniquely_shortest=int(shortest),
                       repeated_stem=int(seen[' '.join(q['stem'].lower().split())]>1),
                       empty_rationale=int(not all(s.strip() for s in q['rationales'])),status=q['status']))
save('draft-screen.csv',screen)
lesson_docs = {p.name:BeautifulSoup(p.read_text(encoding='utf8'),'html.parser') for p in SITE.glob('*.html')}
assert len(lesson_docs)==40
def historical_digest(filename):
    # Rebuild the exact reviewed F18/F19 byte stream. Only the new lesson,
    # list entry and cases plus the two navigation/footer strings may differ.
    text = (SITE/filename).read_text(encoding='utf8')
    # Restore the F23 baseline to verify older signatures independently.
    n = filename[8:10]
    if n in ('01', '08', '09', '20'):
        for old, revised in read(DOC/'f23-review/teaching-edits.json').get(n, []):
            assert text.count(revised) == 1
            text = text.replace(revised, old)
        if n in ('08', '09'):
            prior, total = (4, 10) if n == '08' else (22, 31)
            text = text.replace(f'{total} unscored cases', f'{prior} unscored cases')
            for section in lesson_docs[filename].select('.decision-lesson[data-review="f23b"]'):
                text = re.sub(fr'<li><a href="#{section["id"]}">[^<]*</a></li>', '', text, count=1)
            text = re.sub(r'\n<section class="decision-lesson" id="[^"]+" data-review="f23b".*?</section>', '', text, flags=re.S)
            text = re.sub(r'<section class="recall" data-review="f23b".*?</section>\n', '', text, flags=re.S)
            text = text.replace('\n<nav class="pager"', '<nav class="pager"', 1)
        assert hashlib.sha256(text.encode()).hexdigest()==read(DOC/'f23-review/f23-public.json')['sha256'][filename], filename
    # Undo only the F23 insertions before checking prior independent hashes.
    if filename in ('chapter-02.html','chapter-21.html','chapter-28.html','chapter-29.html'):
        prior, total = {'02':(8,12),'21':(5,9),'28':(20,28),'29':(17,28)}[filename[8:10]]
        text = text.replace(f'{total} unscored cases',f'{prior} unscored cases')
        for section in lesson_docs[filename].select('.decision-lesson[data-review="f23"]'):
            text = re.sub(fr'<li><a href="#{section["id"]}">[^<]*</a></li>', '', text, count=1)
        text = re.sub(r'\n<section class="decision-lesson" id="[^"]+" data-review="f23".*?</section>', '', text, flags=re.S)
        text = re.sub(r'\n<section class="recall" data-review="f23".*?</section>', '', text, flags=re.S)
        text = text.replace('\n<nav class="pager"', '<nav class="pager"', 1)
        for old, new in {"Separate offsite nonphysical work authorization not established.":"See <a href=\"#remote-dispensing-site\">R4-23-621(F)</a> for conditional outside database access. It does not authorize physical dispensing from home.","Retrieve full interim-box and controlled authority.":"See the <a href=\"#kit-or-box\">interim box conditions</a>. Confirm separate approval for controlled-kit placement.","Exact kit, access, reconciliation and inventory subrules require further review.":"See <a href=\"#entry-or-withdrawal\">Ohio entry and kit records</a>. Keep the separate inventory and reconciliation rules in view."}.items():
            text = text.replace(new,old)
    if filename in ('chapter-14.html','chapter-24.html'):
        n = filename[8:10]
        anchor, prior, total = ('compounded-stage',12,14) if n=='14' else ('dual-waste',8,11)
        text = text.replace(f'{total} unscored cases',f'{prior} unscored cases')
        text = re.sub(fr'<li><a href="#{anchor}">[^<]*</a></li>', '', text, count=1)
        text = re.sub(fr'\n<section class="decision-lesson" id="{anchor}".*?</section>', '', text, count=1, flags=re.S)
        first = text.index(f'\n<section class="recall" id="UMPJE-RECALL-{n}-{prior+1:02}"')
        text = text[:first]+text[text.index('<nav class="pager"',first):]
        if n=='14':
            text = text.replace('Review flags stay on this browser','No learner records stored')
    return hashlib.sha256(text.encode()).hexdigest()


checked = set()
reviewed = set()
for group in ('cd','e','f'):
    evidence=read(HERE/f'f18{group}-independent.json')
    assert not evidence['formal_release_approval']
    for vote in evidence['objectives']:
        uid=vote['objective_id']
        assert uid not in checked and uid in f18 and decisions[uid]==vote['decision']
        assert vote['prior_reason']==work[uid]['prior_reason']
        checked.add(uid)
        chapter=uid[8:10]
        filename=f'chapter-{chapter}.html'
        lesson=lesson_docs[filename]
        for target in vote['anchors']:
            assert lesson.find(id=target.split('#')[-1]), target
        # The research branch retains two historical V2 introductions.
        published=SITE/filename
        if not (DOC/'v2/adopter-coverage-v4.json').exists() or chapter in ('12','14'):
            digest=historical_digest(filename)
            assert digest==vote.get('normalized_sha256',vote.get('sha256_lf')), filename
    for item in evidence['reviewed_items']:
        key=item['id']
        assert key not in reviewed
        reviewed.add(key)
        card=next(doc.find(id=key) for doc in lesson_docs.values() if doc.find(id=key))
        answer=card.select_one('details:last-of-type strong').get_text()[8]
        assert answer==(item.get('independent_answer') or item.get('blind_answer') or item.get('editorial_answer')),key
assert checked==set(plan['f18cf']['reviewed']) and len(checked)==18
assert len(reviewed)==61 and sum(k.startswith('UMPJE-RECALL-') for k in reviewed)==46
print('F18C–F adjudications',len(checked),'preview keys',len(reviewed))
f19_seen, f19_items, traces = set(), set(), []
research = (DOC/'v2/adopter-coverage-v4.json').exists()
for name in ('operations','returns','pdmp'):
    report = read(DOC/'f19-review'/(name+'.json'))
    assert report['formal_release_approval'] is False
    sources = {src['id'] for src in report['sources'] if src['url'].startswith('https://') and src['pinpoint']}
    for vote in report['objectives']:
        uid = vote['objective_id']
        assert uid not in f19_seen and decisions[uid] == vote['decision']
        assert work[uid]['prior_reason'] == vote['prior_reason'] and work[uid]['scope'] == vote['scope']
        assert vote['source_ids'] and set(vote['source_ids']) <= sources,uid
        f19_seen.add(uid)
        filename = 'chapter-'+uid[8:10]+'.html'
        page = lesson_docs[filename]
        for anchor in vote['anchors']:
            assert page.find(id=anchor.split('#')[-1]), anchor
        if not research:
            assert historical_digest(filename)==vote['page_sha256_lf'],uid
        lesson = page.select_one(f'.decision-lesson[data-unit="{uid}"]')
        assert lesson and lesson.select_one('mark.key') and lesson.select_one('.sources a[href^=https]')
        linked = [x for x in page.select('#practice-set ~ section.recall') if x.select_one(f'a[href="#{lesson["id"]}"]')]
        assert linked
        for case in linked:
            traces.append(dict(unit=uid, code=units[uid]['outline_code'], scope=vote['scope'], status=vote['decision'],
                anchor=lesson['id'], decision=lesson.h3.get_text(), case=case['id'], question=case.h3.get_text(),
                qualifier=lesson.select_one('mark.key').get_text(), evidence=name+'.json'))
    for item in report['reviewed_items']:
        key = item['id']
        assert key not in f19_items
        f19_items.add(key)
        card = next(doc.find(id=key) for doc in lesson_docs.values() if doc.find(id=key))
        answer = card.select_one('details:last-of-type strong').get_text()[8]
        assert answer == item['independent_answer'] and item['reason'], key
        assert len(card.select(':scope > ol > li'))==len(card.select('details:last-of-type ol > li'))==3
assert f19_seen == set(plan['f19']['reviewed']) and len(f19_seen)==20
assert len(f19_items)==60 and sum(k.startswith('UMPJE-RECALL-') for k in f19_items)==51
assert {t['case'] for t in traces} == {k for k in f19_items if k.startswith('UMPJE-RECALL-')}
save('../f19-review/traces.csv',sorted(traces,key=lambda r:r['case']))
print('F19 adjudications',len(f19_seen),'preview keys',len(f19_items))
f20_seen, f20_items, traces = set(), set(), []
research = (DOC/'v2/adopter-coverage-v4.json').exists()
for name in ('nonsterile','sterile','technology'):
    report = read(DOC/'f20-review'/(name+'.json'))
    assert report['formal_release_approval'] is False
    sources = {src['id'] for src in report['sources'] if src['url'].startswith('https://') and src['pinpoint']}
    for vote in report['objectives']:
        uid = vote['objective_id']
        assert uid not in f20_seen and decisions[uid] == vote['decision']
        assert work[uid]['prior_reason'] == vote['prior_reason'] and work[uid]['scope'] == vote['scope']
        assert vote['source_ids'] and set(vote['source_ids']) <= sources,uid
        f20_seen.add(uid)
        filename = 'chapter-'+uid[8:10]+'.html'
        page = lesson_docs[filename]
        for anchor in vote['anchors']:
            assert page.find(id=anchor.split('#')[-1]), anchor
        if not research:
            assert historical_digest(filename)==vote['page_sha256_lf'],uid
        for lesson in page.select(f'.decision-lesson[data-unit="{uid}"]'):
            assert lesson.select_one('mark.key') and lesson.select_one('.sources a[href^=https]')
            linked = [x for x in page.select('#practice-set ~ section.recall') if x.select_one(f'a[href="#{lesson["id"]}"]')]
            assert linked
            for case in linked:
                traces.append(dict(unit=uid, code=units[uid]['outline_code'], scope=vote['scope'], status=vote['decision'],
                    anchor=lesson['id'], decision=lesson.h3.get_text(), case=case['id'], question=case.h3.get_text(),
                    qualifier=lesson.select_one('mark.key').get_text(), evidence=name+'.json'))
    if name=='sterile':
        appendix=report['appendix_review']
        assert set(appendix['source_ids'])<=sources
        assert lesson_docs['appendix-a06.html'].select_one('#decision-index')
        if not research:
            assert hashlib.sha256((ROOT/appendix['path']).read_text(encoding='utf8').encode()).hexdigest()==appendix['page_sha256_lf']
    for item in report['reviewed_items']:
        key = item['id']
        assert key not in f20_items
        f20_items.add(key)
        card = next(doc.find(id=key) for doc in lesson_docs.values() if doc.find(id=key))
        answer = card.select_one('details:last-of-type strong').get_text()[8]
        assert answer == item['independent_answer'] and item['reason'], key
        assert len(card.select(':scope > ol > li'))==len(card.select('details:last-of-type ol > li'))==3
assert f20_seen == set(plan['f20a']['reviewed']) and len(f20_seen)==33
assert len(f20_items)==51 and sum(k.startswith('UMPJE-RECALL-') for k in f20_items)==47
assert len(traces)==47
assert f20_items=={card['id'] for n in ('04','05','06','28') for card in lesson_docs[f'chapter-{n}.html'].select('#practice-set ~ section.recall:not([data-review=f23])')}
assert {t['case'] for t in traces} == {k for k in f20_items if k.startswith('UMPJE-RECALL-')}
save('../f20-review/traces.csv',sorted(traces,key=lambda r:r['case']))
print('F20A + F21 CH28 adjudications',len(f20_seen),'preview keys',len(f20_items))
for batch, names, total, fresh in [('f20b', ('hazards', 'storage'), 55, 47), ('f22', ('practice',), 54, 46)]:
    accepted, checked_items, traces = set(), set(), []
    group = DOC/'f20b-review'
    for name in names:
        report = read(group/(name+'.json'))
        assert report['formal_release_approval'] is False
        sources = {src['id'] for src in report['sources'] if src['url'].startswith('https://') and src['pinpoint']}
        for vote in report['objectives']:
            uid = vote['objective_id']
            assert uid not in accepted and decisions[uid] == vote['decision']
            assert work[uid]['prior_reason'] == vote['prior_reason'] and work[uid]['scope'] == vote['scope']
            assert vote['source_ids'] and set(vote['source_ids']) <= sources,uid
            assert vote['decision']=='PASS' or vote['residual']
            accepted.add(uid)
            filename = 'chapter-'+uid[8:10]+'.html'
            page = lesson_docs[filename]
            for anchor in vote['anchors']:
                assert page.find(id=anchor.split('#')[-1]), anchor
            if not research or uid[8:10] not in ('07','24'):
                digest=historical_digest(filename) if filename not in ("chapter-14.html","chapter-24.html") else hashlib.sha256((SITE/filename).read_text(encoding="utf8").encode()).hexdigest()
                assert digest==vote['page_sha256_lf'],uid
            for lesson in page.select(f'.decision-lesson[data-unit="{uid}"]'):
                assert lesson.select_one('mark.key') and lesson.select_one('.sources a[href^=https]')
                linked = [x for x in page.select('#practice-set ~ section.recall') if x.select_one(f'a[href="#{lesson["id"]}"]')]
                assert linked
                for case in linked:
                    traces.append(dict(unit=uid,code=units[uid]['outline_code'],scope=vote['scope'],status=vote['decision'],
                        anchor=lesson['id'],decision=lesson.h3.get_text(),case=case['id'],question=case.h3.get_text(),
                        qualifier=lesson.select_one('mark.key').get_text(),evidence=name+'.json'))
        for item in report['reviewed_items']:
            key = item['id']
            assert key not in checked_items
            checked_items.add(key)
            card = next(doc.find(id=key) for doc in lesson_docs.values() if doc.find(id=key))
            answer = card.select_one('details:last-of-type strong').get_text()[8]
            assert answer == item['independent_answer'] and item['reason'],key
            assert len(card.select(':scope > ol > li'))==len(card.select('details:last-of-type ol > li'))==3
    assert accepted == set(plan[batch]['reviewed']) and len(accepted)==25
    assert len(checked_items)==total and len(traces)==fresh
    assert {t['case'] for t in traces} == {k for k in checked_items if k.startswith('UMPJE-RECALL-')}
    save('../f20b-review/'+batch+'-traces.csv',sorted(traces,key=lambda r:r['case']))
    print(batch, 'adjudications',len(accepted),'preview keys',len(checked_items))
reports = DOC/'f23-review'
agreed = set()
item_ids = set()
traces = []
for label, chapters in [('authority', ('18','21','28')), ('access', ('02','27','29'))]:
    report = read(reports/(label+'.json'))
    assert report['formal_release_approval'] is False
    sources = {r['id'] for r in report['sources'] if r['url'].startswith('https://') and r['pinpoint'] and r['version']}
    for vote in report['objectives']:
        uid = vote['objective_id']
        assert uid not in agreed and uid[8:10] in chapters
        agreed.add(uid)
        assert vote['scope'] == work[uid]['scope'] and vote['prior_reason'] == work[uid]['prior_reason']
        assert vote['decision'] == decisions[uid] and vote['reason']
        assert vote['decision']=='PASS' or vote['residual']
        assert vote['source_ids'] and set(vote['source_ids']) <= sources, uid
        filename = 'chapter-'+uid[8:10]+'.html'
        assert hashlib.sha256((SITE/filename).read_text(encoding='utf8').encode()).hexdigest()==vote['page_sha256_lf'], uid
        assert vote['anchors'] and all(lesson_docs[filename].find(id=k.split('#')[-1]) for k in vote['anchors'])
    items = {item['id']:item for item in report['reviewed_items']}
    actual = set()
    for n in chapters:
        page = lesson_docs[f'chapter-{n}.html']
        lessons = page.select('.decision-lesson[data-review=f23]')
        assert lessons
        for lesson in lessons:
            assert lesson.select_one('mark.key') and lesson.select_one('.sources a[href^=https]')
            assert page.select_one(f'section.recall[data-review=f23] a[href="#{lesson["id"]}"]')
        cards = page.select('section.recall[data-review=f23]' if n not in ('18','27') else '#practice-set ~ section.recall')
        for card in cards:
            cid = card['id']
            assert cid not in item_ids and items[cid]['reason'],cid
            item_ids.add(cid)
            actual.add(cid)
            answer = card.select_one('details:last-of-type')
            assert answer.strong.get_text()[8] == items[cid]['independent_answer'],cid
            assert len(card.select(':scope > ol > li'))==len(answer.select('ol > li'))==3
            anchor = answer.select_one('a[href^="#"]')['href'][1:]
            target = page.find(id=anchor)
            assert target
            uid = target.get('data-unit','')
            if cid.startswith('UMPJE-RECALL-'):
                assert uid in units
            traces.append(dict(id=cid,chapter=n,anchor=anchor,unit=uid,objective_status=decisions.get(uid,''),
                               question=card.h3.get_text(strip=True),review=label+'.json',release='UNSCORED'))
    assert len(items)==len(report['reviewed_items']) and actual==set(items)
assert agreed==set(plan['f23']['reviewed']) and len(agreed)==6
assert len(item_ids)==49 and sum(x.startswith('UMPJE-RECALL-') for x in item_ids)==43
save('../f23-review/lesson-traces.csv',sorted(traces,key=lambda r:r['id']))
print('F17 residual / F23',len(agreed),'objectives',len(item_ids),'cases, 364 interactive at first deployment')
traces = []
for name, n, size in [('privacy','08',6), ('epcs','09',9)]:
    report = read(reports/(name+'.json'))
    assert report['formal_release_approval'] is False and report['method'] and report['findings']
    assert report['sources'] and all(s['url'].startswith('https://') and s['pinpoint'] and s['version'] for s in report['sources'])
    filename = f'chapter-{n}.html'
    page = lesson_docs[filename]
    assert hashlib.sha256((SITE/filename).read_text(encoding='utf8').encode()).hexdigest()==report['page_sha256_lf']
    historical_digest(filename)
    lessons = {l['id']:l for l in page.select('.decision-lesson[data-review=f23b]')}
    reviews_by_id = {i['id']:i for i in report['reviewed_items']}
    cards = page.select('section.recall[data-review=f23b]')
    assert len(cards)==len(reviews_by_id)==size and len(lessons)==size//3
    links = Counter()
    for card in cards:
        key = card['id']
        assert len(page.find_all(id=key))==1
        item = reviews_by_id[key]
        answer = card.select_one('details:last-of-type')
        assert item['reason'] and item['independent_answer']==answer.strong.get_text()[8]
        assert len(card.select(':scope > ol > li'))==len(answer.select('ol > li'))==3
        anchor = answer.select_one('a[href^="#"]')['href'][1:]
        lesson = lessons[anchor]
        assert lesson.select_one('mark.key') and lesson.select_one('.sources a[href^=https]')
        links[anchor] += 1
        uid = lesson['data-unit']
        assert uid == ('UMPJE-CH08-U06' if n=='08' else 'UMPJE-CH09-U09')
        traces.append(dict(id=key,unit=uid,anchor=anchor,objective_status=decisions[uid],
                           question=card.h3.get_text(),review=name+'.json',release='UNSCORED'))
    assert links=={anchor:3 for anchor in lessons}
    if n=='09':
        assert report['decision']==decisions[uid]=='HOLD' and report['residual']
        assert work[uid]['next_action']==report['residual']
save('../f23-review/f23b-traces.csv',traces)
patches = read(reports/'operations-review.json')['page_sha256_lf']
assert set(patches)=={'site/umpje/chapter-01.html','site/umpje/chapter-20.html'}
for name, digest in patches.items():
    assert hashlib.sha256((ROOT/name).read_text(encoding='utf8').encode()).hexdigest()==digest
assert sum(len(h.select('#practice-set ~ section.recall:has(> ol)')) for h in lesson_docs.values())==379
assert plan['f23b']['enhanced_cases_total']==379 and plan['f23b']['new_unscored_cases']==len(traces)
print('F23B', len(traces), 'new cases, 379 interactive')

paths = []
for row in sorted(reviews,key=lambda r:r['objective_id']):
    uid = row['objective_id']
    links = row['public_anchors']
    missing = []
    for url in links:
        link = urlsplit(url)
        page = lesson_docs.get(Path(link.path).name)
        if not page or (link.fragment and not page.find(id=link.fragment)):
            missing.append(url)
    paths.append(dict(id=uid,chapter=row['chapter'],outline_code=units[uid]['outline_code'],
                      objective=row['objective'],scope=units[uid]['scope_target'],legal=decisions[uid],
                      batch=batches.get(uid,''),draft_paths=len(items_by_unit[uid]),
                      draft_ids=flags(items_by_unit[uid]),anchors=flags(links),unresolved_targets=flags(missing),
                      prior_issue=work[uid]['prior_reason'] if uid in f18 else ''))
save('objective-paths.csv',paths)
chapter_rows=[]
for c in matrix['chapters']:
    n = c['number']
    page = lesson_docs[f'chapter-{n:02}.html']
    bank = [x for x in screen if x['chapter']==n]
    objectives = [x for x in paths if x['chapter']==n]
    chapter_rows.append(dict(chapter=n,title=c['title'],domain=c['domain'],objectives=len(objectives),
        legal_pass=sum(o['legal']=='PASS' for o in objectives),f18=sum(o['batch']=='F18' for o in objectives),
        draft_items=len(bank),target=c['practice_target'],objectives_with_draft_path=sum(bool(o['draft_paths']) for o in objectives),
        marked_keys=len(page.select('mark.key')),toggles=len(page.select('#highlight-toggle')),
        reveal_summaries=sum(bool(re.search(r'answer|reasoning|solution',tag.get_text(),re.I)) for tag in page.select('details > summary')),
        response_controls=len(page.select('input[type=radio],input[type=checkbox]')),
        key_uniquely_longest=sum(x['key_uniquely_longest'] for x in bank)))
save('chapters.csv',chapter_rows)
for label,group in [('all',paths),('F18',[r for r in paths if r['batch']=='F18'])]:
    print(label,len(group),'with draft path',sum(bool(r['draft_paths']) for r in group),
          'unresolved anchors',sum(bool(r['unresolved_targets']) for r in group))
for k in ['domain','scope','key_uniquely_longest','key_uniquely_shortest','empty_rationale','repeated_stem']:
    print(k,Counter(r[k] for r in screen))
print('Drafts touching F18',sum(bool(r['f18_path']) for r in screen),'touching HOLD',sum(bool(r['hold_path']) for r in screen))
print('Chapter sums',{k:sum(r[k] for r in chapter_rows) for k in ['toggles','marked_keys','reveal_summaries','response_controls']})

with (HERE/'f18-design.csv').open(encoding='utf8') as source:
    design = list(csv.DictReader(source))
assert len(design) == len(f18) and {r['id'] for r in design} == f18
by_id = {x['id']:x for x in paths}
for item in design:
    actual = by_id[item['id']]
    assert item['code'] == actual['outline_code'] and item['scope'] == actual['scope']
    assert int(item['draft_paths']) == actual['draft_paths']
    assert item['prior_issue'] == actual['prior_issue'] and item['anchors'] == actual['anchors']
    assert item['review_question'] and item['change_one_fact']
print('F18 groups',Counter(r['group'] for r in design))
jurisdiction_items = [drafts[x['id']]['stem'] for x in screen if x['f18_path'] and x['scope']=='STATE_VARIABLE']
print('F18 state-variable stems',len(jurisdiction_items),'Ohio',sum('Ohio' in t for t in jurisdiction_items),
      'Washington',sum('Washington' in t for t in jurisdiction_items))
for domain in range(1,5):
    group = [r for r in chapter_rows if r['domain']==domain]
    print('Domain',domain,{k:sum(r[k] for r in group) for k in
          ('objectives','legal_pass','objectives_with_draft_path','draft_items','target')})
