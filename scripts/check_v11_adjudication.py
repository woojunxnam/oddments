"""Adversarial checks for the V11 legal review join. No disk mutations."""
import json
from copy import deepcopy
from pathlib import Path

from v11_adjudication import adjudicate, digest


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    root = Path('docs/retake-v11')
    rules = {r['requirementId']: r for f in (root.parent/'retake-v10/census').glob('*.json')
             for r in load(f).get('requirements', []) if r['legalStatus'] == 'HOLD'}
    findings = load(root/'hold-review.json')
    manifest = load(root/'reviews/hold-adjudication.json')
    packets = {name: load(root/'reviews'/name) for name in manifest['reviews']}
    baseline = adjudicate(rules, findings, manifest, packets)
    assert all(r['examDate'] == 'HOLD' and r['mock'] == r['scoring'] == 'EXCLUDED'
               for r in baseline.values())
    keep = next(k for k, row in baseline.items() if row['currentLegalStatus'] == 'INDEPENDENT_KEEP')
    name = baseline[keep]['review']
    blocked = next(k for k, row in baseline.items() if row['reviewerVerdict'] in ('REVISE', 'HOLD'))
    for attack in ('edited rule', 'changed scope', 'edited report', 'changed evidence',
                   'duplicate vote', 'missing editor', 'self review', 'override', 'exam date'):
        r, f, m, p = deepcopy((rules, findings, manifest, packets))
        report = p[name]
        item = next(x for x in report['items'] if x['id'] == keep)
        if attack == 'edited rule':
            r[keep]['ruleText'] += ' changed'
        elif attack == 'changed scope':
            f[keep]['scope'] += ' changed'
        elif attack == 'edited report':
            report['method'] += ' changed'
        elif attack == 'changed evidence':
            item['citation'] += ' changed'
            m['reviews'][name]['sha256'] = digest(report)
        elif attack == 'duplicate vote':
            report['items'].append(item)
            m['reviews'][name]['sha256'] = digest(report)
        elif attack == 'missing editor':
            del m['decisions'][keep]
        elif attack == 'self review':
            m['editor'] = m['reviews'][name]['session']
        elif attack == 'override':
            m['decisions'][blocked] = m['decisions'][keep]
        elif attack == 'exam date':
            f[blocked]['examDate'] = 'PASS'
        try:
            adjudicate(r, f, m, p)
        except AssertionError:
            continue
        raise AssertionError(attack)
    print('PASS 9 invalid reviews rejected. Exam date, scoring and mock remain gated.')


if __name__ == '__main__':
    main()
