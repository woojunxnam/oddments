"""Require the exact released base, unchanged answer identity and separate preview drafts."""
import json
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding='utf8'))


packet = read('docs/retake-v12/replacement-candidates.json')
assert packet['status'] == 'PROPOSED_ONLY' and packet['scoring'] == 'EXCLUDED'
assert packet['examDate'] == 'HOLD' and packet['formalReaudit'] == 'PENDING'
bank = {q['question_id']: q for q in read('site/generated/questions.json')['questions']}
mixed = {qid: digest for qid, digest, _ in read('site/mixed-120.json')}
seen = set()
for item in packet['items']:
    qid = item['id']
    assert qid not in seen
    seen.add(qid)
    original = bank[qid]
    assert original['question_content_hash'] == mixed[qid] == item['baseHash']
    assert original['rule_ids'] == item['rules']
    assert original['correct_choice_ids'] == item['correct_choice_ids']
    assert [c['id'] for c in original['choices']] == list('ABCDE')
    assert item['stem'] != original['stem']
    for field in ['choices', 'why']:
        assert len(set(item[field])) == len(item[field]) == 5
        assert all(x.strip() for x in item[field])
    for note in item['notes']:
        page, anchor = note.split('#')
        assert f'id="{anchor}"' in Path('site', page).read_text(encoding='utf8')
    assert item['sources'] and all(s.startswith('https://www.ecfr.gov/') for s in item['sources'])
    pos = ord(item['correct_choice_ids'][0]) - ord('A')
    sizes = list(map(len, item['choices']))
    print(qid, 'key length minus longest distractor', sizes[pos] - max(sizes[:pos] + sizes[pos+1:]))
assert len(seen) == 6
print('PASS six draft bases, dependencies, anchors and preserved keys. Formal reaudit pending.')
