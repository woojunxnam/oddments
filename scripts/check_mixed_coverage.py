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

# These observations identify concrete decisions for duplicate screening.
# They do not change the delivery, legal or independent review status of any item.
def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


inventory = {(r['kind'], r['recordId']): r for r in rows(root/'inventory.csv')}
canonical = {q['question_id']: q for q in read('site/generated/questions.json')['questions']}
packets = {}
blocked = {q['question_id'] for q in read('site/verified-law/delivery-holds.json')['holds']}
lessons = read(root/'units/C07.json')
for path in (root/'units').glob('C??.??.json'):
    lessons[path.stem] = read(path)
notes = {f"learn/{unit}.html#{s['anchor']}": s
         for unit, lesson in lessons.items() for s in lesson['sections']}
other = rows(root/'reviews/other-decisions.csv')
pairs = set()
for row in other:
    kind, qid, rid = row['bank'], row['questionId'], row['requirementId']
    assert rid in matrix and (qid, rid) not in pairs and (qid, rid) not in seen
    pairs.add((qid, rid))
    assert row['finding'] == 'AUTHOR_PARTIAL_DECISION' and row['decision'].strip()
    item = inventory[kind, qid]
    assert kind in ('canonical', 'retake', 'expansion') and qid not in blocked
    if kind == 'canonical':
        question = read(item['path'])
        assert question['lifecycle_status'] == 'RELEASED'
        assert canonical[qid]['question_content_hash'] == row['revision']
        assert all(canonical[qid][key] == val for key, val in question.items())
    else:
        path = item['path']
        if path not in packets:
            packet = read(path)
            records = packet['questions']
            index = {q.get('question_id', q.get('id')): q for q in records}
            assert len(index) == len(records) and None not in index
            packets[path] = packet, index
        packet, index = packets[path]
        question = index[qid]
        if kind == 'expansion':
            assert packet['edition'] == row['revision']
            assert item['sourceStatus'] == 'PUBLISHED_PRACTICE'
    assert row['revision'] == item['revision']
    assert fingerprint(question) == row['questionHash'] == item['sha256']
    source = inventory['requirement', rid]
    rule = next(r for r in read(source['path'])['requirements'] if r['requirementId'] == rid)
    assert fingerprint(rule) == row['ruleHash'] == source['sha256']
    assert row['target'] in current[rid]['noteTargets'].split('|')
    section = notes[row['target']]
    assert fingerprint(section) == row['noteHash']
    assert rid in {ref if isinstance(ref, str) else f'MA10-R-{ref:06d}'
                   for ref in section['refs']}
additional = {rid for _, rid in pairs} - direct
print('Other decision matches', Counter(r['bank'] for r in other),
      'items', len({q for q, _ in pairs}), 'distinct requirements', len({r for _, r in pairs}),
      'additional', len(additional))
print('Without evidence from either screen or direct links',
      sum(current[rid]['nextAction'] == 'CHECK_OTHER_BANKS'
          for rid in set(matrix) - direct - additional))

# Reopen the two clause-level reviews when a dependency changes.
proposals = read(root/'reviews/partial-rule-candidates.json')
assert (proposals['status'], proposals['independent'], proposals['examDate']) == (
    'PROPOSED_ONLY', 'PENDING', 'HOLD')
pdfs = read(root/'reviews/prior-repair-sources.json')['sha256']
speed = {q['id']: q for packet in read('site/retake/speed-run/catalog.json')['sets']
         for q in packet['questions']}
drafts = {q['id']: q for lesson in lessons.values() for q in lesson['cases']}
dispositions = {r['questionId']: r for r in rows(root/'solvability.csv')}
assert {r['requirementId'] for r in proposals['changes']} == {
    'MA10-R-000757', 'MA10-R-002182'}
for change in proposals['changes']:
    rid = change['requirementId']
    source = inventory['requirement', rid]
    rule = next(r for r in read(source['path'])['requirements'] if r['requirementId'] == rid)
    assert fingerprint(rule) == change['baseHash']
    assert rule['sourceURL'] == change['url'] and pdfs[change['url']] == change['pdfHash']
    assert set(change['notes']) == set(current[rid]['noteTargets'].split('|'))
    for target, digest in change['notes'].items():
        assert fingerprint(notes[target]) == digest
    linked = {i for field in ('speedRefs', 'originalRefs')
              for i in current[rid][field].split('|') if i}
    assert linked == set(change['decisions'])
    for qid, evidence in change['decisions'].items():
        assert evidence['scope'] and qid not in manifest
        if qid in speed:
            assert dispositions[qid]['newMockEligibility'] == 'EXCLUDED'
            assert fingerprint(speed[qid]) == evidence['hash']
        else:
            assert drafts[qid]['status'] == 'AUDIT_PENDING'
            assert fingerprint(drafts[qid]) == evidence['hash']
print('PASS pinned partial-rule proposals and dependent questions')

# A released question can still point to a lesson that needs more teaching.
boundaries = read(root/'reviews/C04-mixed-boundaries.json')
assert boundaries['scoring'] == boundaries['publication'] == 'EXCLUDED'
assert boundaries['independent'] == 'PENDING' and boundaries['examDate'] == 'HOLD'
sources = read(root/'reviews/C04-hold-texts.json')['sha256']
assert len(boundaries['officialFiles']) == 3
for url, digest in boundaries['officialFiles'].items():
    assert sources[url] == digest
assert len(boundaries['reviews']) == 3
for row in boundaries['reviews']:
    qid = row['questionId']
    assert manifest[qid] == (row['hash'], row['target'])
    assert qid not in blocked and row['hash'] == canonical[qid]['question_content_hash']
    assert canonical[qid]['independent_audit_status'] == 'PASSED'
    assert canonical[qid]['lifecycle_status'] == 'RELEASED'
    assert row['finding'] == 'INCOMPLETE_AT_TARGET'
    assert fingerprint(notes[row['target']]) == row['noteHash']
    assert row['holdIds'] and all(current[rid]['legalStatus'] == 'HOLD' for rid in row['holdIds'])
    assert all(row[k].strip() for k in ('missing', 'candidate', 'changedFact', 'requiredReview'))
print('PASS separate teaching gaps on released items', len(boundaries['reviews']))

pickup = read(root/'reviews/C04-pickup-proposals.json')
assert pickup['status'] == 'AUTHOR_PROPOSAL' and pickup['independent'] == 'PENDING'
assert all(pickup[key] == 'EXCLUDED' for key in ('publication', 'mock', 'scoring'))
assert all(anchor in notes for anchor in pickup['anchors'])
expected_ids = {f'MA-CASE-{i:04}' for i in range(208, 217)}
assert len({record['stem'] for record in pickup['proposals']}) == len(expected_ids)
for proposal in pickup['proposals']:
    qid = proposal['questionId']
    expected_ids.remove(qid)
    original = inventory['expansion', qid]
    base = packets[original['path']][1][qid]
    assert proposal['baseHash'] == fingerprint(base)
    assert proposal['baseEdition'] == original['revision']
    assert qid not in manifest and 'A agent' not in proposal['stem']
    assert [proposal['proposedKey']] == base['correct_choice_ids']
    options = proposal['options']
    assert set(options) == {choice['id'] for choice in base['choices']}
    for field in ('text', 'reason'):
        assert len({option[field].strip() for option in options.values()}) == 4
    assert proposal.pop('proposalHash') == fingerprint(proposal)
assert not expected_ids
print('PASS nine separate pickup revisions with unchanged base IDs and keys')

transfer = read(root/'reviews/C04-transfer-scope.json')
assert transfer['independent'] == 'PENDING' and transfer['examDate'] == 'HOLD'
assert transfer['scoring'] == transfer['publication'] == 'EXCLUDED'
assert len(transfer['sourceHashes']) == 3
assert {row['id'] for row in transfer['holds']} == {
    rid for rid, rule in current.items()
    if rule['ownerUnit'] == 'C04.03' and rule['legalStatus'] == 'HOLD'}
for row in transfer['holds']:
    assert row['baseHash'] == inventory['requirement', row['id']]['sha256']
    assert row['target'] in notes and row['remaining'] and row['proposed']
expected_ids = {f'MA-CASE-{i:04}' for start in (190, 217) for i in range(start, start+9)}
for row in transfer['comparisons']:
    qid = row['questionId']
    expected_ids.remove(qid)
    original = inventory['expansion', qid]
    case = packets[original['path']][1][qid]
    assert row['baseHash'] == original['sha256'] == fingerprint(case)
    assert row['edition'] == original['revision']
    assert current[row['relatedHold']]['legalStatus'] == 'HOLD'
    if qid in ('MA-CASE-0193', 'MA-CASE-0196'):
        assert row['action'] == 'CLARIFY' and [row['key']] == case['correct_choice_ids']
        assert 'real-time' in row['stem'] and set(row['options']) == set('ABCD')
        for index in (0, 1):
            assert len({value[index] for value in row['options'].values()}) == 4
assert not expected_ids
print('PASS three transfer holds, 18 base items and two separate proposals')
