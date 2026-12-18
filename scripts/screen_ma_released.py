"""Screen released choice text independent of shuffle. Never change exam eligibility."""
import csv
import json
from pathlib import Path


def read(path):
    return json.loads(Path('site', path).read_text(encoding='utf8'))


def screen():
    mixed = {qid: digest for qid, digest, _ in read('mixed-120.json')}
    held = {r['question_id'] for r in read('verified-law/delivery-holds.json')['holds']}
    for q in read('generated/questions.json')['questions']:
        qid = q['question_id']
        if qid in mixed:
            assert mixed[qid] == q['question_content_hash'] and qid not in held
        single = q['question_type'] == 'SBA'
        row = dict(id=qid, area=q['area'], kind=q['question_type'], mixed=int(qid in mixed),
                   deliveryHold=int(qid in held), keyLeadChars='', keyLeadWords='',
                   family=q['family_id'], digest=q['question_content_hash'])
        if single:
            key, = q['correct_choice_ids']
            for field, measure in [('keyLeadChars', len), ('keyLeadWords', lambda s: len(s.split()))]:
                lengths = {c['id']: measure(c['text']) for c in q['choices']}
                row[field] = lengths.pop(key) - max(lengths.values())
        yield row


if __name__ == '__main__':
    rows = list(screen())
    def priority(r):
        gap = r['keyLeadChars'] or 0
        return (r['deliveryHold'], gap <= 0, not r['mixed'], r['area'] not in (3, 4), -gap, r['id'])
    with Path('docs/retake-v12/released-screen.csv').open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(sorted(rows, key=priority))
    for scope in (rows, [r for r in rows if r['mixed'] and r['area'] in (3, 4)]):
        singles = [r for r in scope if r['kind'] == 'SBA']
        print(len(scope), 'items,', len(singles), 'SBA,',
              sum(r['keyLeadChars'] > 0 for r in singles), 'unique longest keys by character count')
