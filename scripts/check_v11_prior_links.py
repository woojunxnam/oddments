"""Check author evidence for the 562 links already present before gap repair."""
from collections import Counter
import csv
import io
import json
from pathlib import Path
import subprocess


root = Path('docs/retake-v11')


def rows(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def check():
    path = root / 'rule-matrix.csv'
    base = subprocess.check_output(['git', 'show', 'bdb6cd5:' + path.as_posix()], encoding='utf8')
    expected = {r['requirementId']: r['ownerUnit'][:3] for r in csv.DictReader(io.StringIO(base))
                if r['legalStatus'] == 'SOURCE_CHECKED' and r['noteTargets']}
    assert len(expected) == 562
    matrix = {r['requirementId']: r for r in rows(path)}
    lessons = {r['target']: r['sha256'] for r in rows(root / 'lesson-map.csv')}
    results = {}
    for file in sorted((root / 'reviews').glob('C??-prior-links.csv')):
        for row in rows(file):
            key = row['requirementId']
            assert expected[key] == file.name[:3] and key not in results, key
            targets = set(row['target'].split('|'))
            assert targets <= set(matrix[key]['noteTargets'].split('|')) and targets <= lessons.keys(), key
            assert row['verdict'] in {'EXPLAINED', 'MISSING', 'PARTIAL', 'COMPARISON_ONLY'}, key
            assert row['reason'].strip(), key
            results[key] = row['verdict']
    assert results.keys() == expected.keys(), expected.keys() - results.keys()
    print('Prior anchor review', Counter(results.values()))
    repairs = json.loads((root / 'reviews/prior-repairs.json').read_text(encoding='utf8'))
    for key, repair in repairs.items():
        assert results[key] in {'PARTIAL', 'MISSING'}, key
        assert repair['reason'] and repair['targets'], key
        for target, digest in repair['targets'].items():
            assert target in matrix[key]['noteTargets'].split('|') and lessons[target] == digest, key
        results[key] = 'EXPLAINED'
    print('After recorded repairs', Counter(results.values()))
    return results


if __name__ == '__main__':
    check()
