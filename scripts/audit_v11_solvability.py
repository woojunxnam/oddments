"""Check evidence against current lesson bytes and preserved Speed Run revisions."""
import argparse
import collections
import csv
import hashlib
import io
import json
from pathlib import Path

root = Path('docs/retake-v11')


def read(name):
    with (root / name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()


def build():
    bank = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
    questions = {q['id']: (p['revision'], q) for p in bank['sets'] for q in p['questions']}
    rules = {r['requirementId']: r for r in read('rule-matrix.csv')}
    refs = {r['recordId']: r['ruleRefs'] for r in read('inventory.csv') if r['kind'] == 'speed'}
    gates = {r['questionId']: r['gate'] for r in read('operations.csv')}
    pages = {p.stem: digest(p.read_text(encoding='utf8')) for p in Path('site/learn').glob('*.html')}
    evidence = {}
    for path in sorted((root / 'reviews').glob('blind-*.csv')):
        if 'original' in path.name:
            continue
        for row in read(path.relative_to(root)):
            key = row['questionId']
            revision, question = questions[key]
            if (pages[row['unit']] != row['siteSha256'] or row['revision'] != revision
                    or row['questionSha256'] != digest(json.dumps(question, sort_keys=True, ensure_ascii=False))):
                continue
            assert row['expected'].replace('|', '') == ''.join(question['answer']), key
            assert key not in evidence and row['reason'].strip(), key
            assert row['verdict'] in ('ANSWERABLE', 'PARTIAL', 'MISSING')
            if row['verdict'] == 'ANSWERABLE':
                assert row['choice'] == row['expected'], key
            evidence[key] = (row, path.name)
    output = []
    for item in read('delivery.csv'):
        if item['kind'] != 'speed':
            continue
        key = item['recordId']
        rev, q = questions[key]
        assert rev == item['revision'] and item['sha256'] == digest(json.dumps(q, sort_keys=True, ensure_ascii=False))
        assert item['newMockEligibility'] == 'EXCLUDED'
        unit = item['readerUnit'] or item['candidateUnits'].split('|')[0]
        row, source = evidence.pop(key, ({}, ''))
        assert row.get('unit', unit) == unit, key
        mapped = [rules[x] for x in refs[key].split('|') if x]
        links = [r['noteTargets'] for r in mapped if r['noteTargets']]
        quality = row.get('verdict', 'UNASSESSED')
        if not mapped:
            action = 'HOLD_MAP_AUTHORITY' if gates.get(key) == 'HOLD' else 'MAP_AUTHORITY'
        elif gates.get(key) == 'HOLD' or any(r['legalStatus'] != 'SOURCE_CHECKED' for r in mapped):
            action = 'LEGAL_HOLD'
        elif item['readerUnit']:
            action = 'KEEP_UNSCORED' if quality == 'ANSWERABLE' else 'RECHECK_EXAMPLE'
        elif not links:
            action = 'LINK_LESSON'
        elif len(links) < len(mapped):
            action = 'COMPLETE_LINKS'
        elif quality in ('PARTIAL', 'MISSING'):
            action = 'REPAIR_TEACHING'
        else:
            action = 'REVIEW_INTEGRATION'
        output.append(dict(questionId=key, revision=rev, sha256=item['sha256'], mode=item['mode'],
                           unit=unit, legacy=item['originalNoteReview'], ruleRefs=refs[key],
                           lessonTargets='|'.join(links), noteOnly=quality, evidence=source,
                           nextAction=action, newMockEligibility='EXCLUDED'))
    assert not evidence and len(output) == len({r['questionId'] for r in output}) == len(questions) == 1080
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    records = build()
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(records[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    target = root / 'solvability.csv'
    if parser.parse_args().write:
        target.write_text(buf.getvalue(), encoding='utf8')
    assert target.read_text(encoding='utf8') == buf.getvalue(), 'Refresh solvability after reviewing changes'
    for column in ('noteOnly', 'nextAction'):
        print(column, collections.Counter(r[column] for r in records))

