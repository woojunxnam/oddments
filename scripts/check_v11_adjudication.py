"""Adversarial checks for the V11 legal review join. No disk mutations."""
import json
from copy import deepcopy
from pathlib import Path

from v11_adjudication import (adjudicate, adjudicate_revisions, check_manager_correction,
                              check_chemical_correction, check_injection_correction, check_transfer_evidence, digest, recheck_evidence)


def test_evidence_limits(root, baseline):
    name = 'transfer-evidence.json'
    for draft in load(root/'reviews'/name)['items']:
        row = baseline[draft['id']]
        # Synthetic fixtures exercise the validator only. They are never adjudicated.
        vote = dict(verdict='KEEP', through=draft['evidenceAsOf'], evidenceResolved=True,
                    sources=draft['sources'])
        checked = dict(checked='2026-12-15')
        check_transfer_evidence(row, draft, vote, checked, name)
        for r, d, v in [
            (dict(requirementId='MA10-R-000646'), {}, {}),
            (dict(revisionHash='prior'), {}, {}),
            ({}, dict(previousReportHash='stale'), {}),
            ({}, {}, dict(through='2025-12-31')),
            ({}, {}, dict(through='2027-01-01')),
            ({}, {}, dict(evidenceResolved=False)),
            ({}, {}, dict(sources=[draft['newEvidence']])),
            ({}, {}, dict(sources=[draft['sources'][0]])),
        ]:
            try:
                check_transfer_evidence(row | r, draft | d, vote | v, checked, name)
            except AssertionError:
                continue
            raise AssertionError((r, d, v))
    print('PASS stale, incomplete or unrelated transfer evidence rejected.')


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
    test_evidence_limits(root, baseline)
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

    reports = {name: load(root/'reviews'/name) for name in manifest['evidenceChecks']}
    prior = deepcopy(result)
    recheck_evidence(result, rules, findings, manifest, packets, reports)
    assert len(result) == len(baseline) == 363
    for key, row in result.items():
        assert row['examDate'] == 'HOLD' and row['scoring'] == row['mock'] == 'EXCLUDED'
        assert row['originalReviewHash'] == baseline[key]['originalReviewHash']
        if row['currentLegalStatus'] != prior[key]['currentLegalStatus']:
            assert row['evidenceEditor'] == row['evidenceVerdict'] == 'KEEP'
    attacks = ['override', 'prior vote', 'new authority', 'incomplete', 'future',
               'edited report', 'duplicate session', 'missing report', 'changed ruling']
    for attack in attacks:
        m, p = deepcopy((manifest, reports))
        name, vote = next((name, i) for name, packet in p.items() for i in packet['items']
                          if i['verdict'] == ('HOLD' if attack == 'override' else 'KEEP'))
        meta = m['evidenceChecks'][name]
        decision = meta['decisions'][vote['id']]
        if attack == 'override':
            decision.update(decision='KEEP', requiredSources=vote['sources'])
        elif attack == 'prior vote':
            decision['originalHash'] = 'stale'
        elif attack == 'new authority':
            vote['newEvidence'] = []
        elif attack == 'incomplete':
            vote['evidenceResolved'] = False
        elif attack == 'future':
            p[name]['checked'] = '2099-01-01'
        elif attack == 'duplicate session':
            meta['session'] = next(iter(m['reviews'].values()))['session']
        elif attack == 'changed ruling':
            vote['hash'] = 'stale'
        decision['reviewHash'] = digest(vote)
        meta['sha256'] = digest(p[name])
        if attack == 'edited report':
            p[name]['method'] += ' changed'
        elif attack == 'missing report':
            del p[name]
        try:
            recheck_evidence(deepcopy(prior), rules, findings, m, packets, p)
        except AssertionError:
            continue
        raise AssertionError(attack)
    print(f'PASS {len(attacks)} invalid evidence changes rejected. All 363 release gates intact.')
    chemical = load(root/'reviews/chemical-scope.json')
    review = load(root/'reviews/dec16-chemical-review.json')
    check_chemical_correction(deepcopy(result), manifest, reports, chemical, review)
    check_injection_correction(deepcopy(result), manifest, load, root/'reviews')
    for attack in ['missing history', 'no proof', 'wrong prior', 'same session', 'wrong scope']:
        m, d, r = deepcopy((manifest, chemical, review))
        meta = m['chemicalCorrection']
        draft, vote = d['items'][0], r['items'][0]
        if attack == 'no proof':
            vote['evidenceResolved'] = False
        elif attack == 'wrong prior':
            draft['previousReportHash'] = draft['originalHash']
        elif attack == 'same session':
            meta['session'] = m['managerCorrection']['session']
        elif attack == 'missing history':
            vote['sources'] = [s for s in vote['sources'] if '1996' not in s]
        else:
            d['scoring'] = 'APPROVED'
        vote['hash'] = digest(draft)
        meta.update(proposalHash=digest(d), voteHash=digest(vote), sha256=digest(r))
        try:
            check_chemical_correction(deepcopy(result), m, reports, d, r)
        except AssertionError:
            continue
        raise AssertionError(attack)
    for field in ('proposalHash','priorVoteHash','session','decision','instance'):
        m = deepcopy(manifest)
        m['injectionCorrection'][field] = 'invalid'
        try:
            check_injection_correction(deepcopy(result), m, load, root/'reviews')
        except AssertionError:
            continue
        raise AssertionError(field)
    print('PASS 10 invalid chemical and injection revisions rejected.')
    if 'managerCorrection' in manifest:
        proposal = load(root/'reviews/manager-correction.json')
        report = load(root/'reviews/independent-manager-correction.json')
        check_manager_correction(deepcopy(result), manifest, reports, proposal, report)
        for attack in ('missing exception', 'stale evidence', 'same reviewer', 'wrong scope',
                       'no contrary policy', 'negative vote', 'unresolved'):
            m, d, r = deepcopy((manifest, proposal, report))
            meta = m['managerCorrection']
            draft, vote = d['items'][0], r['items'][0]
            meta['decision'] = 'KEEP'
            if attack == 'missing exception':
                draft['boundary'] = ''
            elif attack == 'stale evidence':
                draft['previousReportHash'] = draft['originalHash']
            elif attack == 'same reviewer':
                meta['session'] = m['evidenceChecks']['independent-facility-evidence.json']['session']
            elif attack == 'wrong scope':
                d['publication'] = 'APPROVED'
            elif attack == 'no contrary policy':
                vote['sources'] = [s for s in vote['sources'] if '2022-02' not in s]
            elif attack == 'negative vote':
                vote.update(verdict='REVISE', remaining='Unresolved')
            else:
                vote['evidenceResolved'] = False
            vote['hash'] = digest(draft)
            meta.update(proposalHash=digest(d), voteHash=digest(vote), sha256=digest(r))
            try:
                check_manager_correction(deepcopy(result), m, reports, d, r)
            except AssertionError:
                continue
            raise AssertionError(attack)
        print('PASS 7 invalid manager revisions rejected.')


if __name__ == '__main__':
    main()
