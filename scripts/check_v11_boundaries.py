"""Check coverage and isolation. --worksheet prints the six unkeyed review candidates."""
import csv
import hashlib
import json
from pathlib import Path
import sys

root = Path('docs/retake-v11')
reviews = root / 'reviews'


def load(path):
    return json.loads(path.read_text(encoding='utf8'))


def rows(path):
    with path.open(encoding='utf-8-sig') as handle:
        return list(csv.DictReader(handle))


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def verify():
    evidence = load(reviews/'teaching-evidence.json')
    assert evidence['formalHoldsCleared'] == 0 and evidence['publication'] == 'EXCLUDED'
    rules = {r['requirementId']:r for f in (root.parent/'retake-v10/census').glob('*.json')
             for r in load(f).get('requirements', [])}
    cards = load(reviews/'teaching-boundaries.json')['cards']
    assert len(cards) == 20
    original = {}
    repairs = load(reviews/'prior-repairs.json')
    for path in [*reviews.glob('C??-gap-resolution.csv'), *reviews.glob('C??-prior-links.csv')]:
        for row in rows(path):
            key = row['requirementId']
            status = row.get('after', row.get('verdict'))
            if status in ('COMPARISON_ONLY','PARTIAL') and key not in repairs:
                original[key] = status
                for target in row['target'].split('|'):
                    assert any(c['target'] == target.replace('learn/','').replace('.html','')
                               and key in c['refs'] for c in cards), (key,target)
    assert len(original) == 23 and original == {r['id']:r['original'] for r in evidence['gaps']}
    for item in evidence['gaps']:
        key = item['id']
        assert item['baseHash'] == digest(rules[key])
        assert item['lessons'] == {c['target']:digest(c) for c in cards if key in c['refs']}
    assert len({h['id'] for h in evidence['holds']}) == 10
    for hold in evidence['holds']:
        rule = rules[hold['id']]
        assert rule['legalStatus'] == 'HOLD' and digest(rule) == hold['hash']
        assert hold['remaining'] and set(hold['sources']) <= evidence['sourceHashes'].keys()

    packet = load(reviews/'partial-r2.json')
    assert packet['independent'] == 'PENDING' and packet['status'] == 'LEGAL_HOLD'
    assert packet['publication'] == packet['scoring'] == packet['mock'] == 'EXCLUDED'
    old = {p['questionId']:p for p in load(reviews/'partial-revisions.json')['proposals']}
    partial = {r['questionId']:r for r in rows(root/'solvability.csv') if r['noteOnly']=='PARTIAL'}
    assert len(packet['items']) == len(partial) == 6
    bank = {q['id']:(p['revision'],q) for p in load(Path('site/retake/speed-run/catalog.json'))['sets']
            for q in p['questions']}
    public = load(Path('site/assets/decision-drills.json'))
    drills = {i['id']:i for t in public.values() for s in t.values() for i in s['items']}
    pages = Path('site/study-boundaries.html').read_text(encoding='utf8')
    worksheet = []
    for item in packet['items']:
        q = item['question']
        key = q['id']
        base = partial.pop(key)
        version, frozen = bank[key]
        assert version == base['revision'] == item['baseRevision'] != q['revision']
        assert digest(frozen) == base['sha256'] == item['baseHash']
        assert item['priorProposal'] == old[key]['proposalSha256']
        assert digest(q) == item['questionHash']
        assert key not in drills and q['stem'] not in pages and q['stem'] not in json.dumps(public,ensure_ascii=False)
        lesson, = [c for c in cards if c['target']==item['target'] and digest(c)==item['lessonHash']]
        assert set(base['ruleRefs'].split('|')) <= set(lesson['refs'])
        options = {o['id']:o['text'] for o in q['options']}
        assert set(options) == set('ABCD') and len(set(options.values())) == 4
        assert set(q['answer']) <= options.keys() and all(o['rationale'] for o in q['options'])
        worksheet.append(dict(id=key,revision=q['revision'],stem=q['stem'],options=options,
                              lesson=item['target'],reading=[lesson['case'],lesson.get('table',[]),lesson['rule']]))
    matrix = {r['requirementId']:r for r in rows(root/'rule-matrix.csv')}
    screened = {r['requirementId'] for f in ['other-decisions.csv','mixed-120-evidence.csv'] for r in rows(reviews/f)}
    base = load(reviews/'decision-applications.json')['items']
    focus = load(reviews/'decisions-focus.json')['items']
    assert len(base) == 24 and len(focus) == 27
    for item in base + focus:
        key = item['requirementId']
        assert key not in screened and key not in original
        assert matrix[key]['nextAction'] == 'CHECK_OTHER_BANKS' and rules[key]['legalStatus']=='SOURCE_CHECKED'
        assert not matrix[key]['speedRefs'] and not matrix[key]['originalRefs']
        assert drills['V11-APPLY-'+key]['q'] == item['q']
    assert sum(i['kind']=='Practice decisions' for i in drills.values()) == len(base) + len(focus)
    if '--worksheet' not in sys.argv:
        audit = load(reviews/'independent-six.json')
        proof = load(root/'progress.json')['legalReview']['candidateAudit']
        assert proof['reportHash'] == digest(audit)
        assert proof['instance'] == audit['auditor_instance'] and audit['method']
        assert proof['publication'] == proof['mock'] == proof['scoring'] == 'EXCLUDED'
        assert proof['examDate'] == 'HOLD'
        votes = {i['id']:i for i in audit['items']}
        assert len(votes) == len(audit['items']) == len(worksheet)
        for question, prompt in zip(packet['items'], worksheet):
            vote = votes[prompt['id']]
            assert vote['hash'] == question['questionHash'] and vote['worksheetHash'] == digest(prompt)
            assert vote['blindAnswer'] == ''.join(sorted(question['question']['answer']))
            assert vote['solvable'] == 'YES' and vote['verdict'] == 'KEEP'
            assert vote['reason'] and vote['sources'] and vote['citation']
    return worksheet


if __name__ == '__main__':
    sheet = verify()
    if '--worksheet' in sys.argv:
        print(json.dumps(sheet, ensure_ascii=False, indent=2))
    else:
        print('PASS 23 teaching comparisons, 10 held records, 6 isolated revisions and 51 practice links')
