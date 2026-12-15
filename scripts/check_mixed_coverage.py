import csv
import hashlib
import io
import json
import subprocess
from collections import Counter
from pathlib import Path

root = Path('docs/retake-v11')


def read(p):
    return json.loads(Path(p).read_text(encoding='utf8'))


def rows(p):
    with p.open(encoding='utf8') as f:
        return list(csv.DictReader(f))


manifest = {qid: (digest, target) for qid, digest, target in read('site/mixed-120.json')}
# Match the 1,271 decisions at the time of this audit, even after new questions
# move some of these decisions out of the live authoring queue.
baseline = subprocess.check_output(
    ['git', 'show', '04f4bf62f03e1fb846c90c732535f19dd839cced:docs/retake-v11/rule-matrix.csv'],
    encoding='utf8')
matrix = {r['requirementId']: r for r in csv.DictReader(io.StringIO(baseline))
          if r['nextAction'] == 'CHECK_OTHER_BANKS'}
assert len(matrix) == 1271
current = {r['requirementId']: r for r in rows(root/'rule-matrix.csv')}
observations = rows(root/'reviews/mixed-120-evidence.csv')
expected = {(qid, rid) for qid, (_, target) in manifest.items()
            for rid, rule in matrix.items() if target in rule['noteTargets'].split('|')}
seen = set()
direct = set()
for row in observations:
    qid, rid = row['questionId'], row['requirementId']
    assert (qid, rid) not in seen
    seen.add((qid, rid))
    assert manifest[qid] == (row['questionHash'], row['target'])
    assert row['target'] in current[rid]['noteTargets'].split('|')
    assert row['finding'] in {'TESTS_DECISION', 'RELATED_ONLY'} and row['reason'].strip()
    if row['finding'] == 'TESTS_DECISION':
        direct.add(rid)
assert expected == seen
print('Mixed 120 anchor comparisons', len(seen), Counter(r['finding'] for r in observations))
print('Distinct requirements screened', len({r for _, r in seen}), 'tested in part', len(direct))
print('Without direct evidence from this pass', len(set(matrix) - direct))
print('Remaining after new direct item links',
      sum(current[rid]['nextAction'] == 'CHECK_OTHER_BANKS' for rid in set(matrix) - direct))

# Held replacements must never be counted against the original note-only gap.
held = read(root/'reviews/partial-revisions.json')
assert held['status'] == 'LEGAL_HOLD' and held['independent'] == 'PENDING'
assert all(held[field] == 'EXCLUDED' for field in ('mock', 'publication', 'scoring'))
partial = {r['questionId']: r for r in rows(root/'solvability.csv') if r['noteOnly'] == 'PARTIAL'}
assert len(partial) == len(held['proposals']) == 6
for item in held['proposals']:
    original = partial.pop(item['questionId'])
    assert item['baseHash'] == original['sha256'] and item['baseRevision'] == original['revision']
    assert original['mode'] == 'NOT_IN_READER'
    assert item['questionId'] not in manifest
    assert set(item['choiceAnalysis']) == set(item['proposedOptions']) == set('ABCD')
    assert len(set(item['choiceAnalysis'].values())) == 4
    assert set(item['proposedAnswer']) <= set(item['proposedOptions'])
    for url in item['sources']:
        assert len(held['officialPDFs'][url.split('#')[0]]) == 64
    digest = item.pop('proposalSha256')
    assert hashlib.sha256(json.dumps(item, sort_keys=True, ensure_ascii=False).encode()).hexdigest() == digest
print('PASS separate, unscored candidate revisions', len(held['proposals']))
