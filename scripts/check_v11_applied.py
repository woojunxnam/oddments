"""Validate new preview rows and audit visible distractor cues without inferring exam difficulty."""
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup
from v11_adjudication import digest, official
from v11_applied import applied, packets, corrections
from v11_sata import load, revisions, ROOT


def rows(name):
    with (ROOT.parent/name).open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))


def ledger(name, columns):
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\n').writerows(columns)
    path = ROOT.parent/name
    if '--write' in sys.argv:
        path.write_bytes(buf.getvalue().encode())
    assert buf.getvalue() == path.read_text(encoding='utf8'), name


def audit_evidence(progress):
    reports = progress['appliedReview']['reports']
    assert len(reports) == 36
    assert {'dec16-injection-review.json','dec16-chemical-review.json',
            'applied-reader-wholesale.json','applied-reader-wholesale-final.json'} <= reports.keys()
    reviewers = set()
    for name, record in reports.items():
        report = load(name)
        assert record['sha256'] == digest(report) and record['instance'] == report['auditor_instance']
        assert record['fork'] == 'none' and record['session'].startswith('/root/')
        assert report['checked'] == '2026-12-16' and report['method']
        assert record['instance'] and record['instance'] not in reviewers
        reviewers.add(record['instance'])
    assert len({r['session'] for r in reports.values()}) == len(reports)
    status = {i['requirementId']:i for i in rows('legal-dispositions.csv')}
    open_ids = {k for k, r in status.items() if r['currentLegalStatus'] != 'INDEPENDENT_KEEP'}
    investigated = set()
    for name in ('dec16-other-audit.json','dec16-c06-audit.json'):
        assert name in reports
        for item in load(name)['items']:
            key = item['id']
            assert key not in investigated and item['ruleHash'] == status[key]['ruleHash']
            evidence = load(item.get('priorFile') or item['evidenceFile'])
            prior, = [q for q in evidence['items'] if q['id'] == key]
            assert digest(prior) == (item.get('priorItemHash') or item['evidenceHash'])
            assert item['citation'] and item['reason'] and item['sources']
            if key in open_ids:
                assert item['verdict'] in ('HOLD', 'REVISE') and item['remaining']
            else:
                assert key == 'MA10-R-001887' and item['verdict'] == 'KEEP'
            investigated.add(key)
    assert len(investigated) == 89 and investigated == open_ids | {'MA10-R-001887'}
    assert 'dec16-six-audit.json' in reports
    votes = {i['id']:i for i in load('dec16-six-audit.json')['items']}
    assert len(votes) == 6
    for packet in load('partial-r2.json')['items']:
        source = packet['question']
        vote = votes.pop(source['id'])
        assert vote['hash'] == digest(packet) and vote['solvable'] == 'YES'
        assert vote['verdict'] == 'KEEP' and ''.join(vote['choice']) == ''.join(source['answer'])
        assert vote['reason'] and vote['remaining'] and vote['sources']
    assert not votes
    return open_ids


def checks(progress):
    open_ids = audit_evidence(progress)
    info = progress['appliedReview']
    assert info['examDate'] == 'HOLD' and info['scoring'] == info['mock'] == 'EXCLUDED'
    assert info['status'] == 'STUDY_PREVIEW'
    current = {q['id']:q for items in applied().values() for q in items}
    speed = load('applied-speed.json')['items']
    assert len(current) == info['audits']['originalNew'] == 290
    assert len(speed) == info['audits']['speedRevised'] == 14
    current.update({i['id']:i for i in speed})
    versions = {digest(q):q for q in [*packets(), *corrections(), *speed]}
    superseded = {q['previousHash']:q for q in corrections()}
    assert len(superseded) == len(list(corrections()))
    proof = {}
    for name in progress['appliedReview']['reports']:
        if not name.startswith('applied-audit-'):
            continue
        for vote in load(name)['items']:
            h = vote['hash']
            assert h in versions and h not in proof, (name, vote['id'])
            q = versions[h]
            assert vote['id'] == q['id'] and vote['reason'] and vote['citation']
            assert vote['sources'] and all(official(s) for s in vote['sources']), q['id']
            if h == digest(current[q['id']]):
                assert vote['verdict'] == 'KEEP' and not vote['remaining'], vote
                assert vote['solvable'] == 'YES'
                assert ''.join(vote['choice']) == ''.join(o['id'] for o in q['options'] if o['correct'])
            else:
                assert superseded[h]['id'] == q['id']
                if q['id'] == 'V11-APPLY-C0709-SPECIAL-LOGS':
                    # Patient identification was already valid. The new text removes the example number.
                    assert vote['verdict'] == 'KEEP' and vote['solvable'] == 'YES'
                else:
                    assert vote['verdict'] in ('HOLD','REVISE') and vote['remaining']
            proof[h] = name
    assert len(versions)-len(current) == info['audits']['revisionVotes'] == 31
    assert all(proof[h] != proof[digest(q)] for h,q in superseded.items())
    assert proof.keys() == versions.keys(), [v['id'] for h,v in versions.items() if h not in proof]
    out = [['id','unit','target','options','kind','itemHash','lessonHash','report','status']]
    for key, q in sorted(current.items()):
        assert not open_ids.intersection(f'MA10-R-{i:06}' if isinstance(i,int) else i for i in q['refs'])
        unit_path = ROOT.parent/'units'/(q['unit']+'.json')
        lesson = (json.loads(unit_path.read_text(encoding='utf8')) if unit_path.exists()
                  else json.loads((ROOT.parent/'units/C07.json').read_text(encoding='utf8'))[q['unit']])
        part, = [s for s in lesson['sections'] if s['anchor'] == q['anchor']]
        assert q['lessonHash'] == digest(part) and part['refs'] == q['refs']
        assert part['citation'] == q['citation'] and all(official(s) for s in q['sources'])
        target = f"learn/{q['unit']}.html#{q['anchor']}"
        out.append([key,q['unit'],target,len(q['options']),'SPEED_REVISION' if not key.startswith('V11-') else 'NEW',
                    digest(q),q['lessonHash'],proof[digest(q)],'UNSCORED_PREVIEW'])
    ledger('applied-review.csv',out)
    print('PASS',len(current),'visible decisions,',len(proof),'independent votes,',len(open_ids),'open rules')
    return current


def audit_cards(current):
    # Reconstruct the pre-batch selection text only for the changed Speed Run IDs.
    catalog = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
    old = {q['id']:q for group in catalog['sets'] for q in group['questions']}
    old.update(revisions())
    out = [['unit','id','cohort','type','choices','keySize','longestIsKey','absoluteWrong','absoluteRight','textHash']]
    cue = re.compile(r'\b(?:only|always|never|automatically|solely|every|all|any)\b',re.I)
    def audit(uid, key, cohort, answer, texts):
        lengths = [len(t.split()) for t in texts]
        single = len(answer)==1
        flags = [int(bool(cue.search(t))) for t in texts]
        hit = [chr(65+i) in answer for i in range(len(texts))]
        longest = lengths.index(max(lengths))
        out.append([uid,key,cohort,'SBA' if single else 'SATA',len(texts),len(answer),
                    int(hit[longest] and lengths.count(max(lengths))==1) if single else '',
                    sum(f for f,h in zip(flags,hit) if not h),sum(f for f,h in zip(flags,hit) if h),digest(texts)])
    found = set()
    for page in sorted(Path('site/learn').glob('C??.??.html')):
        soup = BeautifulSoup(page.read_text(encoding='utf8'),'html.parser')
        for card in soup.select('article[data-answer]'):
            key = card['id']
            assert key not in found
            found.add(key)
            texts = [x.get_text() for x in card.select(':scope > ol > li')]
            if key in current:
                q = current[key]
                assert q['unit'] == page.stem and q['stem'] in card.h3.get_text()
                assert texts == [x['text'] for x in q['options']]
                assert card['data-answer'] == ''.join(x['id'] for x in q['options'] if x['correct'])
                assert card.select_one('details a')['href'] == '#'+q['anchor']
                if key in old:
                    audit(page.stem,key,'before',card['data-answer'],[x['text'] for x in old[key]['options']])
            audit(page.stem,key,('revised' if key in old else 'new') if key in current else 'unchanged',
                  card['data-answer'], texts)
    assert set(current) <= found
    assert len(found)==1374 and len(out)==1389
    ledger('choice-screen.csv',out)
    for label, cohorts in [('base',('before','unchanged')),('before',('before',)),('after',('revised',)),('added',('new',))]:
        group = [r for r in out[1:] if r[2] in cohorts]
        single = [r for r in group if r[3]=='SBA']
        print(label,len(group),len(single),sum(r[6] for r in single),
              sum(r[7] for r in group),sum(r[4]-r[5] for r in group),
              sum(r[8] for r in group),sum(r[5] for r in group),
              dict(Counter(r[5] for r in group if r[4]==8)))


if __name__ == '__main__':
    progress = json.loads((ROOT.parent/'progress.json').read_text(encoding='utf8'))
    audit_cards(checks(progress))
