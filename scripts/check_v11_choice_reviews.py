"""Verify every December 16 reader decision against the exact draft a reviewer saw."""
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from v11_adjudication import digest, official
from v11_sata import PACKETS, REPAIRS, load, questions, revisions


def check():
    root = Path('docs/retake-v11')
    tracker = json.loads((root/'progress.json').read_text(encoding='utf8'))['submissionReview']
    assert tracker['scoring'] == tracker['mock'] == 'EXCLUDED' and tracker['examDate'] == 'HOLD'
    catalog = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
    bank = {q['id']: q for s in catalog['sets'] for q in s['questions']}
    with (root/'delivery.csv').open(encoding='utf8') as stream:
        speed = {r['recordId']:r for r in csv.DictReader(stream) if r['kind']=='speed' and r['noteTarget']}
    assert len(speed) == 742
    with (root/'legal-dispositions.csv').open(encoding='utf8') as stream:
        holds = {int(r['requirementId'].split('-')[-1]) for r in csv.DictReader(stream)
                 if r['currentLegalStatus'] != 'INDEPENDENT_KEEP'}
    current = {k: bank[k] for k in speed}
    drafts = {}
    for name in PACKETS:
        for q in load('sata-'+name+'.json')['items']:
            assert q['id'] not in drafts
            assert holds.isdisjoint(int(str(ref).split('-')[-1]) for ref in q['refs']), q['id']
            drafts[q['id']] = q
    current.update(drafts)
    variants = {digest(q):q for q in current.values()}
    for file in REPAIRS:
        for q in load(file+'.json')['items']:
            assert q['previousHash'] == digest(current[q['id']])
            variants[digest(q)] = q
    current.update(revisions())
    assert len(current) == 822 and len(drafts) == 80
    assert all(current[q['id']] == q for group in questions().values() for q in group)
    first, auditors, decisions, original_sata = {}, set(), defaultdict(list), {}
    exposed = {'ma247-9-01-01', 'ma247-9-11-12-01', 'ma247-3-01', 'ma247-13-a-01'}
    for name, record in tracker['reports'].items():
        report = load(name)
        session = report['auditor_instance']
        assert digest(report) == record['sha256'] and report['method']
        assert session and session not in auditors and report['checked'] == '2026-12-16'
        auditors.add(session)
        ids = set()
        for item in report['items']:
            k, h = item['id'], item['hash']
            assert k not in ids and item['reason'] and item['citation']
            ids.add(k)
            assert item['sources'] and all(official(s) for s in item['sources'])
            assert bool(item['remaining']) == (item['verdict'] != 'KEEP')
            row = variants[h]
            assert row['id'] == k
            if k in drafts and digest(drafts[k]) == h:
                assert k not in original_sata
                original_sata[k] = item['verdict']
            key = ''.join(row['answer']) if k in bank else ''.join(o['id'] for o in row['options'] if o['correct'])
            if name.startswith('speed-dec16-'):
                assert report['base'] == tracker['baseline']
                assert k in speed and h == speed[k]['sha256'] and k not in first
                first[k] = item
                if item.get('exposed'):
                    exposed.add(k)
            if item['verdict'] == 'KEEP':
                assert item['choice'] == key and item['solvable'] == 'YES', k
                decisions[h].append((session,name))
    assert first.keys() == speed.keys() and len(exposed) == 54
    assert Counter(v['verdict'] for v in first.values()) == {'KEEP':728,'REVISE':14}
    assert Counter(original_sata.values()) == {'KEEP':69,'REVISE':11}
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(['id','target','revisionHash','options','initial','readerReview','report','examDate','scoring','mock'])
    final_five = {r['id'] for r in load('speed-followup.json')['items']} | {'ma247-9-06-20','ma247-8-c-12'}
    for key,q in sorted(current.items()):
        h = digest(q)
        votes = [name for _,name in decisions[h] if key not in exposed or not name.startswith('speed-dec16-')]
        if key in final_five:
            votes = [name for name in votes if name == 'independent-sata-lastfive.json']
        assert votes, (key, 'missing independent check of this version')
        target = speed[key]['noteTarget'] if key in speed else f"learn/{q['unit']}.html#{q['anchor']}"
        writer.writerow([key,target,h,len(q['options']),first[key]['verdict'] if key in speed else
                         original_sata[key],
                         'SCOPED_KEEP',votes[-1],'HOLD','EXCLUDED','EXCLUDED'])
    path = root/'submission-review.csv'
    if '--write' in sys.argv:
        path.write_bytes(output.getvalue().encode())
    assert path.read_text(encoding='utf8') == output.getvalue()
    print('PASS 742 linked Speed Run, 80 eight-option cases, 54 independent retries, no release credit')


if __name__ == '__main__':
    check()
