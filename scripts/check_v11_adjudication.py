"""Adversarial checks for the V11 legal review join. No disk mutations."""
import json
from copy import deepcopy
from pathlib import Path

from v11_adjudication import adjudicate, adjudicate_revisions, digest


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    root = Path('docs/retake-v11')
    all_rules = {r['requirementId']: r for f in (root.parent/'retake-v10/census').glob('*.json')
                 for r in load(f).get('requirements', [])}
    rules = {k:r for k,r in all_rules.items() if r['legalStatus'] == 'HOLD'}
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
    result = deepcopy(baseline)
    for index, meta in enumerate(manifest.get('amendments', [])):
        review = load(root/'reviews'/meta['review'])
        proposals = {name: load(root/'reviews'/name) for name in meta['inputs']}
        preceding = deepcopy(result)
        adjudicate_revisions(result, all_rules, manifest, meta, review, proposals)
        assert set(result) == set(baseline)
        for k, row in result.items():
            assert row['reviewerVerdict'] == baseline[k]['reviewerVerdict']
            assert row['examDate'] == 'HOLD' and row['scoring'] == row['mock'] == 'EXCLUDED'
            if row['currentLegalStatus'] == 'INDEPENDENT_KEEP' and row['revisionFile']:
                assert row['revisionVerdict'] == row['revisionEditor'] == 'KEEP'
        attacks = ['new text', 'old hash', 'new reviewer', 'release']
        if any('previousHash' in i for p in proposals.values() for i in p['items']):
            attacks.append('skip prior rejection')
        for attack in attacks:
            m, p, rev = deepcopy((manifest, proposals, review))
            altered = m['amendments'][index]
            name = next(iter(p))
            item = p[name]['items'][0]
            if attack == 'new text':
                item['proposedText'] += ' changed'
                altered['inputs'][name] = digest(p[name])
            elif attack == 'old hash':
                rev['items'][0]['hash'] = item['baseHash']
                altered['sha256'] = digest(rev)
            elif attack == 'new reviewer':
                rev['auditor_instance'] += ' changed'
            elif attack == 'skip prior rejection':
                preceding = deepcopy(baseline)
            else:
                p[name]['scoring'] = 'APPROVED'
                altered['inputs'][name] = digest(p[name])
            try:
                adjudicate_revisions(deepcopy(preceding), all_rules, m, altered, rev, p)
            except AssertionError:
                continue
            raise AssertionError(attack)
        print(f'PASS {len(attacks)} revision attacks rejected. Original votes preserved.')


if __name__ == '__main__':
    main()
