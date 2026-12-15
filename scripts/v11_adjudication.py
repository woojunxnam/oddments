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
            parsed.hostname.endswith(('.gov', '.usp.org')))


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
                           editorDecision=editor.get(key, {}).get('decision', ''),
                           currentLegalStatus=status, nextStep=work, examDate='HOLD',
                           scoring='EXCLUDED', mock='EXCLUDED')
    return output


def legal_dispositions(root, load, rules, findings):
    reviews = root / 'reviews'
    manifest = load(reviews / 'hold-adjudication.json')
    packets = {name: load(reviews / name) for name in manifest['reviews']}
    results = adjudicate(rules, findings, manifest, packets)
    counts = Counter(row['currentLegalStatus'] for row in results.values())
    progress = load(root / 'progress.json')['currentCounts']
    assert progress['v10LegalHolds'] == len(results)
    assert progress['legalHolds'] == counts['REVISE'] + counts['HOLD']
    assert progress['independentRuleKeeps'] == counts['INDEPENDENT_KEEP']
    assert progress['independentRulesReviewed'] == sum(bool(row['review']) for row in results.values())
    print('Current rule decisions (no exam-date or release approval)', counts)
    return results
