"""Join independent decisions to unchanged V10 requirements. Never authorize delivery."""
import hashlib
import json
import re
from collections import Counter
from datetime import date
from urllib.parse import urlsplit


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def official(url):
    parsed = urlsplit(url)
    return (parsed.scheme == 'https' and parsed.hostname and parsed.path.strip('/') and
            (parsed.hostname.endswith(('.gov', '.usp.org')) or
             parsed.hostname == 'masscannabiscontrol.com'))


def adjudicate(rules, findings, manifest, packets):
    held = {k for k, rule in rules.items() if rule['legalStatus'] == 'HOLD'}
    assert held == set(findings)
    assert set(packets) == set(manifest['reviews'])
    assert manifest['editor'] and manifest['checked'] == date.fromisoformat(manifest['checked']).isoformat()
    decisions, instances, sessions = {}, set(), set()
    for filename, packet in packets.items():
        meta = manifest['reviews'][filename]
        instance = packet['auditor_instance']
        assert meta['auditor'] == 'GPT' and meta['fork'] == 'none'
        assert re.fullmatch(r'/root/[a-z0-9_]+', meta['session'])
        assert meta['session'] not in sessions and meta['session'] != manifest['editor']
        assert instance and instance not in instances and instance != manifest['editor']
        assert instance == meta['instance'] and digest(packet) == meta['sha256'], filename
        assert re.fullmatch('[0-9a-f]{40}', packet['base']) and packet['method'] and packet['items']
        assert date.fromisoformat(packet['checked']) <= date.fromisoformat(manifest['checked'])
        sessions.add(meta['session'])
        instances.add(instance)
        for item in packet['items']:
            key = item['id']
            assert key in held and key not in decisions, key
            assert item['hash'] == findings[key]['sha256'] == digest(rules[key]), key
            assert item['verdict'] in ('KEEP', 'HOLD', 'REVISE')
            assert item['citation'].strip() and item['reason'].strip()
            assert item['sources'] and all(official(url) for url in item['sources']), key
            assert bool(item['remaining'].strip()) == (item['verdict'] != 'KEEP'), key
            decisions[key] = (filename, instance, item)

    # A vote alone never clears a hold. Bind each editorial decision to both inputs.
    editor = manifest['decisions']
    assert set(editor) == {k for k, (_, _, item) in decisions.items() if item['verdict'] == 'KEEP'}
    output = {}
    for key in sorted(held):
        finding = findings[key]
        assert finding['examDate'] == 'HOLD'
        assert finding['sha256'] == digest(rules[key])
        filename, instance, item = decisions.get(key, ('', '', {}))
        vote = item.get('verdict', 'PENDING')
        status = 'REVISE' if vote == 'REVISE' else 'HOLD'
        work = item.get('remaining', 'INDEPENDENT_REVIEW')
        if key in editor:
            record = editor[key]
            assert record['findingHash'] == digest(finding) and record['reviewHash'] == digest(item), key
            assert record['reason'].strip() and record['decision'] in ('KEEP', 'HOLD', 'REVISE')
            status = 'INDEPENDENT_KEEP' if record['decision'] == 'KEEP' else record['decision']
            work = 'EXAM_DATE_RECHECK' if status == 'INDEPENDENT_KEEP' else record['reason']
        output[key] = dict(requirementId=key, ownerUnit=rules[key]['ownerUnit'],
                           ruleHash=finding['sha256'], sourceStatus='HOLD',
                           review=filename, auditorInstance=instance, reviewerVerdict=vote,
                           originalReviewHash=digest(item) if item else '',
                           editorDecision=editor.get(key, {}).get('decision', ''),
                           currentLegalStatus=status, nextStep=work, examDate='HOLD',
                           scoring='EXCLUDED', mock='EXCLUDED')
    return output


def check_transfer_evidence(row, draft, item, review, name):
    """Two original reviewers lacked a current federal edition. Require proof of that exact gap."""
    parts = {'MA10-R-000837': '1301', 'MA10-R-000970': '1306'}
    key = row['requirementId']
    assert name == 'transfer-evidence.json' and key in parts
    assert row['reviewerVerdict'] == row['currentLegalStatus'] == 'HOLD'
    assert not row.get('revisionHash') and 'previousHash' not in draft
    assert draft['previousReportHash'] == row['originalReviewHash']
    url = 'https://www.ecfr.gov/current/title-21/chapter-II/part-' + parts[key]
    assert draft['newEvidence'] == url and url in draft['sources']
    assert draft['evidenceAsOf'] == '2026-12-11'
    if item['verdict'] == 'KEEP':
        assert item['evidenceResolved'] is True and url in item['sources']
        assert any(source.startswith('https://www.mass.gov/') for source in item['sources'])
        assert (date.fromisoformat(draft['evidenceAsOf']) <= date.fromisoformat(item['through'])
                <= date.fromisoformat(review['checked']))


def adjudicate_revisions(results, rules, manifest, meta, review, proposals):
    """Adjudicate replacement text only. Never overwrite a vote on the original."""
    assert meta['auditor'] == 'GPT' and meta['fork'] == 'none'
    assert meta['session'] not in {r['session'] for r in manifest['reviews'].values()}
    assert re.fullmatch(r'/root/[a-z0-9_]+', meta['session']) and meta['session'] != manifest['editor']
    assert review['auditor_instance'] == meta['instance'] and review['auditor_instance']
    assert meta['instance'] not in {r['instance'] for r in manifest['reviews'].values()}
    assert digest(review) == meta['sha256'] and review['method']
    assert re.fullmatch('[0-9a-f]{40}', review['base'])
    assert date.fromisoformat(review['checked']) <= date.fromisoformat(manifest['checked'])
    assert {name: digest(p) for name, p in proposals.items()} == meta['inputs']
    drafts = {}
    for name, packet in proposals.items():
        assert packet['scoring'] == packet['mock'] == packet['publication'] == 'EXCLUDED'
        assert packet['examDate'] == 'HOLD'
        for draft in packet['items']:
            key = draft['id']
            assert key not in drafts and draft['baseHash'] == digest(rules[key])
            assert draft['proposedText'].strip() and draft['boundary'].strip()
            drafts[key] = (name, draft)
    votes = {item['id']: item for item in review['items']}
    assert len(votes) == len(review['items']) and set(drafts) == set(votes)
    decisions = meta['decisions']
    assert set(decisions) == {k for k, v in votes.items() if v['verdict'] == 'KEEP'}
    for key, item in votes.items():
        name, draft = drafts[key]
        assert digest(draft) == item['hash'], key
        assert item['verdict'] in ('KEEP', 'HOLD', 'REVISE')
        assert item['reason'].strip() and item['citation'].strip()
        assert item['sources'] and all(official(s) for s in item['sources']), key
        assert bool(item['remaining'].strip()) == (item['verdict'] != 'KEEP')
        accepted = False
        if key in decisions:
            record = decisions[key]
            assert digest(item) == record['reviewHash'] and record['reason'].strip()
            assert record['decision'] in ('KEEP', 'HOLD', 'REVISE')
            accepted = record['decision'] == 'KEEP'
        # A linked source-checked correction is outside the 363 denominator.
        if key not in results:
            assert rules[key]['legalStatus'] == 'SOURCE_CHECKED'
            continue
        row = results[key]
        if row['reviewerVerdict'] == 'HOLD':
            check_transfer_evidence(row, draft, item, review, name)
        else:
            assert row['reviewerVerdict'] == 'REVISE' and row['currentLegalStatus'] == 'REVISE'
            if row.get('revisionHash'):
                assert row['revisionVerdict'] == 'REVISE' and row['revisionHash'] == draft['previousHash']
                assert row['revisionReviewHash'] == draft['previousReportHash']
            else:
                assert 'previousHash' not in draft and 'previousReportHash' not in draft
        row.update(revisionFile=name, revisionHash=item['hash'], revisionVerdict=item['verdict'],
                   revisionReviewHash=digest(item), revisionReviewer=meta['instance'],
                   revisionEditor=decisions.get(key, {}).get('decision', ''))
        if accepted:
            row.update(currentLegalStatus='INDEPENDENT_KEEP', nextStep='REVISED_TEXT_ONLY_EXAM_DATE_RECHECK')
        else:
            if item['verdict'] == 'HOLD' or row['revisionEditor'] == 'HOLD':
                row['currentLegalStatus'] = 'HOLD'
            row['nextStep'] = item['remaining'] or decisions[key]['reason']
    for row in results.values():
        for field in ('revisionFile', 'revisionHash', 'revisionVerdict', 'revisionReviewHash',
                      'revisionReviewer', 'revisionEditor'):
            row.setdefault(field, '')


def recheck_evidence(results, rules, findings, manifest, packets, reports):
    """Resolve an unchanged held proposition only against a documented new authority."""
    prior = [*manifest['reviews'].values(), *manifest['amendments']]
    sessions = {manifest['editor'], *(r['session'] for r in prior)}
    instances = {manifest['editor'], *(r['instance'] for r in prior)}
    seen = set()
    assert reports.keys() == manifest['evidenceChecks'].keys()
    for name, report in reports.items():
        meta = manifest['evidenceChecks'][name]
        assert meta['fork'] == 'none' and meta['auditor'] == 'GPT'
        assert re.fullmatch(r'/root/[a-z0-9_]+', meta['session'])
        assert meta['session'] not in sessions and meta['instance'] not in instances
        assert meta['instance'] == report['auditor_instance'] and meta['instance']
        sessions.add(meta['session'])
        instances.add(meta['instance'])
        assert digest(report) == meta['sha256'] and report['method'].strip()
        assert re.fullmatch('[0-9a-f]{40}', report['base'])
        assert date.fromisoformat(report['checked']) <= date.fromisoformat(manifest['checked'])
        assert report['items'] and set(meta['decisions']) == {i['id'] for i in report['items']}
        for vote in report['items']:
            key = vote['id']
            assert key not in seen
            seen.add(key)
            row = results[key]
            assert row['reviewerVerdict'] == row['currentLegalStatus'] == 'HOLD'
            assert not row['revisionHash'] and row['examDate'] == 'HOLD'
            assert row['scoring'] == row['mock'] == 'EXCLUDED'
            original = next(i for i in packets[row['review']]['items'] if i['id'] == key)
            decision = meta['decisions'][key]
            assert decision['originalHash'] == row['originalReviewHash'] == digest(original)
            assert decision['findingHash'] == digest(findings[key])
            assert decision['reviewHash'] == digest(vote)
            assert vote['hash'] == row['ruleHash'] == digest(rules[key])
            assert vote['verdict'] in ('KEEP', 'REVISE', 'HOLD')
            assert vote['citation'].strip() and vote['reason'].strip() and vote['resolution'].strip()
            # Preserve supplemental state archives on unresolved rows only.
            assert vote['sources'] and any(official(url) for url in vote['sources'])
            for url in vote['sources']:
                if not official(url):
                    assert decision['decision'] == 'HOLD' and vote['verdict'] in ('HOLD', 'REVISE')
                    assert (url == 'https://www.sec.state.ma.us/divisions/bookstore/agencies/247-pharmacy.htm' or
                            url.startswith('https://www.sec.state.ma.us/divisions/pubs-regs/') or
                            re.fullmatch(r'https://www\.sec\.state\.ma\.us/reg_pub/pdf/\d{3}/\d{6}\.pdf', url))
            assert bool(vote['remaining'].strip()) == (vote['verdict'] != 'KEEP')
            assert set(vote['newEvidence']) <= set(vote['sources'])
            assert decision['decision'] in ('KEEP', 'HOLD') and decision['reason'].strip()
            row.update(evidenceFile=name, evidenceVerdict=vote['verdict'],
                       evidenceEditor=decision['decision'])
            if decision['decision'] == 'KEEP':
                assert vote['verdict'] == 'KEEP' and vote['evidenceResolved'] is True
                assert set(vote['newEvidence']) - set(original['sources']) - set(findings[key]['sources'].values())
                assert decision['requiredSources'] and set(decision['requiredSources']) <= set(vote['sources'])
                assert set(decision['requiredSources']).intersection(vote['newEvidence'])
                row.update(currentLegalStatus='INDEPENDENT_KEEP', nextStep='EXAM_DATE_RECHECK')
            else:
                row['nextStep'] = vote['remaining'] or decision['reason']
    for row in results.values():
        for field in ('evidenceFile', 'evidenceVerdict', 'evidenceEditor'):
            row.setdefault(field, '')


def check_manager_correction(results, manifest, reports, proposal, review):
    """Require the earlier adverse inventory finding and a new, exact-text decision."""
    key = 'MA10-R-001014'
    row = results[key]
    assert row['currentLegalStatus'] == row['reviewerVerdict'] == row['evidenceEditor'] == 'HOLD'
    assert row['evidenceVerdict'] == 'REVISE' and not row['revisionHash']
    assert row['evidenceFile'] == 'independent-facility-evidence.json'
    prior = next(i for i in reports[row['evidenceFile']]['items'] if i['id'] == key)
    assert prior['verdict'] == 'REVISE' and prior['remaining'].strip()
    meta = manifest['managerCorrection']
    assert meta['auditor'] == 'GPT' and meta['fork'] == 'none'
    assert re.fullmatch(r'/root/[a-z0-9_]+', meta['session'])
    assert meta['session'] != manifest['editor'] and meta['instance'] == review['auditor_instance']
    for other in [*manifest['reviews'].values(), *manifest['amendments'],
                  *manifest['evidenceChecks'].values()]:
        assert other['session'] != meta['session'] and other['instance'] != meta['instance']
    assert review['base'] == 'b0fc7d394d642d7f60692eeb014ae8508d550799'
    assert review['method'].strip() and review['auditor_instance']
    assert (date.fromisoformat(proposal['checked']) <= date.fromisoformat(review['checked'])
            <= date.fromisoformat(manifest['checked']))
    assert proposal['examDate'] == row['examDate'] == 'HOLD'
    assert proposal['publication'] == proposal['scoring'] == proposal['mock'] == 'EXCLUDED'
    assert meta['proposalHash'] == digest(proposal) and meta['sha256'] == digest(review)
    draft, = proposal['items']
    vote, = review['items']
    assert vote['id'] == draft['id'] == key
    assert draft['baseHash'] == row['ruleHash'] and draft['originalHash'] == row['originalReviewHash']
    assert draft['previousReportHash'] == digest(prior)
    assert draft['proposedText'].strip() and draft['boundary'].strip()
    assert vote['hash'] == digest(draft) and meta['voteHash'] == digest(vote)
    assert vote['verdict'] in ('KEEP', 'REVISE', 'HOLD')
    assert vote['citation'].strip() and vote['reason'].strip() and meta['reason'].strip()
    assert bool(vote['remaining'].strip()) == (vote['verdict'] != 'KEEP')
    archive = 'https://www.sec.state.ma.us/reg_pub/pdf/200/247009.pdf'
    assert vote['sources'] and all(official(s) or s == archive for s in vote['sources'])
    assert meta['decision'] in ('KEEP', 'HOLD')
    if meta['decision'] == 'KEEP':
        assert vote['verdict'] == 'KEEP' and vote['evidenceResolved'] is True
        # Both binding text and contrary policy, plus the checklist that cites both.
        required = {'https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download',
                    'https://www.mass.gov/doc/retail-pharmacy-inspection-template/download',
                    'https://www.mass.gov/doc/2022-02-extended-absence-or-departure-of-a-manager-of-record-or-designated-pharmacist-in-charge-pdf/download'}
        assert required <= set(prior['sources']) & set(draft['sources']) & set(vote['sources'])
        assert archive in prior['newEvidence']
        assert 'https://malegislature.gov/laws/generallaws/parti/titleiii/chapter30a/section6' in {
            s.lower() for s in vote['sources']}
        row.update(currentLegalStatus='INDEPENDENT_KEEP', nextStep='REVISED_TEXT_ONLY_EXAM_DATE_RECHECK')
    else:
        row['nextStep'] = vote['remaining'] or meta['reason']
    row.update(revisionFile='manager-correction.json', revisionHash=vote['hash'],
               revisionVerdict=vote['verdict'], revisionReviewHash=digest(vote),
               revisionReviewer=meta['instance'], revisionEditor=meta['decision'])


def check_chemical_correction(results, manifest, reports, proposal, review):
    """Resolve only the substance of the reporting duty. The erroneous pointer remains."""
    key = 'MA10-R-001887'
    row = results[key]
    assert row['currentLegalStatus'] == row['reviewerVerdict'] == row['evidenceEditor'] == 'HOLD'
    assert row['evidenceVerdict'] == 'HOLD' and not row['revisionHash']
    assert row['evidenceFile'] == 'independent-otc-evidence.json'
    prior = next(i for i in reports[row['evidenceFile']]['items'] if i['id'] == key)
    assert prior['verdict'] == 'HOLD' and prior['remaining'].strip()
    meta = manifest['chemicalCorrection']
    assert meta['auditor'] == 'GPT' and meta['fork'] == 'none'
    assert meta['session'] == '/root/chem_scope_review' and meta['session'] != manifest['editor']
    assert meta['instance'] == review['auditor_instance'] and meta['instance']
    for other in [*manifest['reviews'].values(), *manifest['amendments'],
                  *manifest['evidenceChecks'].values(), manifest['managerCorrection']]:
        assert other['session'] != meta['session'] and other['instance'] != meta['instance']
    assert review['base'] == '1e9eef9245d05bdf1381c93cb39943e32e9d6b54'
    assert review['method'].strip() and proposal['checked'] == review['checked'] == '2026-12-16'
    assert proposal['examDate'] == row['examDate'] == 'HOLD'
    assert proposal['publication'] == proposal['scoring'] == proposal['mock'] == 'EXCLUDED'
    assert meta['proposalHash'] == digest(proposal) and meta['sha256'] == digest(review)
    draft, = proposal['items']
    vote, = review['items']
    assert vote['id'] == draft['id'] == key
    assert draft['baseHash'] == row['ruleHash'] and draft['originalHash'] == row['originalReviewHash']
    assert draft['previousReportHash'] == digest(prior)
    assert draft['proposedText'].strip() and draft['boundary'].strip()
    assert vote['hash'] == digest(draft) and meta['voteHash'] == digest(vote)
    assert vote['citation'].strip() and vote['reason'].strip() and meta['reason'].strip()
    assert vote['verdict'] == meta['decision'] == 'KEEP' and vote['evidenceResolved'] is True
    assert not vote['remaining'].strip() and all(official(s) for s in vote['sources'])
    assert set(draft['sources']) <= set(vote['sources'])
    for suffix in ('section-1310.05','section-1310.06','96-7739.pdf','2016-28966.htm'):
        assert any(s.endswith(suffix) for s in draft['sources'])
    row.update(currentLegalStatus='INDEPENDENT_KEEP', nextStep='REVISED_TEXT_ONLY_EXAM_DATE_RECHECK',
               revisionFile='chemical-scope.json', revisionHash=vote['hash'],
               revisionVerdict=vote['verdict'], revisionReviewHash=digest(vote),
               revisionReviewer=meta['instance'], revisionEditor=meta['decision'])


def check_injection_correction(results, manifest, load, reviews):
    """Original KEEP was rejected by the editor. Bind both later votes to the narrowed text."""
    key = 'MA10-R-000643'
    row = results[key]
    assert row['currentLegalStatus'] == row['editorDecision'] == 'REVISE'
    assert row['reviewerVerdict'] == 'KEEP' and not row['revisionHash']
    def item(packet):
        match, = [q for q in packet['items'] if q['id'] == key]
        return match
    proposal = load(reviews/'boundary-followup.json')
    draft = item(proposal)
    prior = load(reviews/'independent-boundary-corrections.json')
    signed = load(reviews/'independent-boundary-followup.json')
    report = load(reviews/'dec16-injection-review.json')
    meta = manifest['injectionCorrection']
    assert meta['auditor'] == 'GPT' and meta['fork'] == 'none' and meta['session'] == '/root/inj_scoped'
    assert meta['instance'] == report['auditor_instance'] and meta['instance']
    assert meta['session'] != manifest['editor'] and meta['reason'].strip()
    assert meta['instance'] not in (signed['auditor_instance'],prior['auditor_instance'])
    for other in [*manifest['reviews'].values(), *manifest['amendments'],
                  *manifest['evidenceChecks'].values(), manifest['managerCorrection'], manifest['chemicalCorrection']]:
        assert other['session'] != meta['session'] and other['instance'] != meta['instance']
    assert report['checked'] == '2026-12-16' and report['method'].strip()
    assert report['base'] == '1e9eef9245d05bdf1381c93cb39943e32e9d6b54'
    assert draft['baseHash'] == row['ruleHash'] and draft['originalHash'] == row['originalReviewHash']
    assert draft['previousReportHash'] == digest(item(prior)) and item(prior)['verdict'] == 'REVISE'
    assert draft['proposedText'] and draft['boundary'] and '700.004(B)(9)' in draft['boundary']
    assert proposal['examDate'] == row['examDate'] == 'HOLD'
    assert proposal['publication'] == proposal['scoring'] == proposal['mock'] == 'EXCLUDED'
    assert meta['proposalHash'] == digest(draft) and meta['sha256'] == digest(report)
    vote, = report['items']
    assert vote['id'] == key and vote['evidenceResolved'] is True
    assert meta['voteHash'] == digest(vote) and meta['priorVoteHash'] == digest(item(signed))
    for decision in (vote, item(signed)):
        assert decision['hash'] == digest(draft) and decision['verdict'] == meta['decision'] == 'KEEP'
        assert decision['citation'].strip() and decision['reason'].strip() and not decision['remaining'].strip()
        assert all(official(s) for s in decision['sources'])
        assert set(draft['sources'][:7]) <= set(decision['sources'])
    row.update(currentLegalStatus='INDEPENDENT_KEEP', nextStep='REVISED_TEXT_ONLY_EXAM_DATE_RECHECK',
               revisionFile='boundary-followup.json', revisionHash=vote['hash'],
               revisionVerdict=vote['verdict'], revisionReviewHash=digest(vote),
               revisionReviewer=meta['instance'], revisionEditor=meta['decision'])
    return vote


def legal_dispositions(root, load, rules, findings):
    reviews = root / 'reviews'
    manifest = load(reviews / 'hold-adjudication.json')
    packets = {name: load(reviews / name) for name in manifest['reviews']}
    results = adjudicate(rules, findings, manifest, packets)
    amendments = manifest.get('amendments', [])
    assert len({r['session'] for r in amendments}) == len({r['instance'] for r in amendments}) == len(amendments)
    votes = []
    for meta in amendments:
        packet = load(reviews / meta['review'])
        adjudicate_revisions(results, rules, manifest, meta, packet,
                             {name: load(reviews / name) for name in meta['inputs']})
        votes.extend(packet['items'])
    reports = {name: load(reviews / name) for name in manifest['evidenceChecks']}
    recheck_evidence(results, rules, findings, manifest, packets, reports)
    manager = manifest.get('managerCorrection')
    if manager:
        report = load(reviews/'independent-manager-correction.json')
        check_manager_correction(results, manifest, reports, load(reviews/'manager-correction.json'), report)
        votes.extend(report['items'])
    chemical = load(reviews/'dec16-chemical-review.json')
    check_chemical_correction(results, manifest, reports, load(reviews/'chemical-scope.json'), chemical)
    votes.extend(chemical['items'])
    votes.append(check_injection_correction(results, manifest, load, reviews))
    counts = Counter(row['currentLegalStatus'] for row in results.values())
    tracker = load(root / 'progress.json')
    progress = tracker['currentCounts']
    assert counts == tracker['legalReview']['currentRuleDecisions']
    assert Counter(row['reviewerVerdict'] for row in results.values()) == tracker['legalReview']['reviewerVotes']
    assert progress['v10LegalHolds'] == len(results)
    assert progress['legalHolds'] == counts['REVISE'] + counts['HOLD']
    assert progress['independentRuleKeeps'] == counts['INDEPENDENT_KEEP']
    assert progress['independentRulesReviewed'] == sum(bool(row['review']) for row in results.values())
    audit = tracker['legalReview']
    assert audit['evidenceChecks'] == dict(
        reports=len(reports), checked=sum(len(r['items']) for r in reports.values()),
        cleared=sum(r['evidenceEditor'] == 'KEEP' for r in results.values()))
    assert audit['openIncludingRevisions'] == progress['legalHolds']
    assert audit['examDate'] == 'HOLD' and audit['formalHoldsCleared'] == 0
    assert tracker['evidenceCounts']['remainingFormalHolds'] == len(results)
    assert audit['auditors'] == len(packets)
    revised = {vote['id'] for vote in votes}
    assert audit['proposedRevisions'] == len(revised)
    assert audit['heldRevisions'] == len(revised.intersection(results))
    assert audit['revisionReview'] == dict(
        reviews=len(votes), distinctPropositions=len(revised),
        independentInstances=len(amendments) + int(bool(manager)) + 2,
        votes=dict(Counter(v['verdict'] for v in votes)),
        heldRevisionsCleared=sum(r.get('revisionEditor') == 'KEEP' for r in results.values()),
        linkedOutsideDenominator=sum(v['id'] not in results for v in votes))
    print('Current rule decisions (no exam-date or release approval)', counts)
    return results
