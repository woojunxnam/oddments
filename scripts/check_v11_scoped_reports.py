"""Verify supplemental legal reports without changing lesson or assessment eligibility."""
from collections import Counter
import json
from pathlib import Path
import re

from v11_adjudication import digest, official


ROOT = Path('docs/retake-v11')


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf8'))


def verify(meta, drafts, sessions, instances, public=None):
    report = read(meta['source'])
    assert digest(report) == meta['reportHash'] and report['method'].strip()
    assert re.fullmatch('[a-f0-9]{40}', report['base'])
    assert meta['fork'] == 'none' and meta['auditor'] == 'GPT'
    assert re.fullmatch('/root/[a-z0-9_]+', meta['session'])
    assert meta['session'] not in sessions
    assert meta['instance'] == report['auditor_instance'] and meta['instance'] not in instances
    sessions.add(meta['session'])
    instances.add(meta['instance'])
    assert meta['scoring'] == meta['mock'] == 'EXCLUDED' and meta['examDate'] == 'HOLD'
    by_id = {d.get('requirementId', d.get('id')): d for d in drafts}
    assert len(by_id) == len(drafts) == len(report['items'])
    for item in report['items']:
        key = item['id']
        draft = by_id.pop(key)
        assert digest(draft) == item['hash'], key
        assert item['verdict'] in {'KEEP', 'HOLD', 'REVISE'}
        assert item['reason'].strip() and item['citation'].strip()
        assert bool(item['remaining'].strip()) == (item['verdict'] != 'KEEP')
        assert item['sources'] and all(official(s) for s in item['sources'])
        if public is not None:
            assert item['choice'] in ('yes', 'no')
            if item['verdict'] == 'KEEP':
                assert item['choice'] == 'yes', key
            live = public['V11-APPLY-' + key]
            assert all(live[k] == draft[k] for k in
                       ('q', 'yes', 'no', 'a', 'why', 'follow', 'answer', 'url')), key
    assert not by_id
    counts = Counter(i['verdict'] for i in report['items'])
    assert counts == meta['votes']
    print('PASS', meta['source'], dict(counts), 'no release credit')


def main():
    manifest = read('reviews/hold-adjudication.json')
    primary = [*manifest['reviews'].values(), *manifest['amendments']]
    sessions = {m['session'] for m in primary}
    instances = {m['instance'] for m in primary}
    reports = read('progress.json')['legalReview']['supplementalReports']
    evidence = []
    for name in ['administration-scope.json', 'exceptions-evidence.json']:
        packet = read('reviews/' + name)
        assert packet['examDate'] == 'HOLD'
        assert packet['scoring'] == packet['publication'] == packet['mock'] == 'EXCLUDED'
        evidence.extend(packet['items'])
    assert len(evidence) == 8
    verify(reports['blocked'], evidence, sessions, instances)
    public = json.loads(Path('site/assets/decision-drills.json').read_text(encoding='utf8'))
    decisions = {i['id']: i for unit in public.values() for section in unit.values()
                 for i in section['items'] if i['kind'] == 'Practice decisions'}
    cases = read('reviews/decision-applications.json')
    assert cases['scoring'] == cases['mock'] == 'EXCLUDED'
    assert len(cases['items']) == 24 and len(decisions) == 51
    verify(reports['practice'], cases['items'][8:], sessions, instances, decisions)


if __name__ == '__main__':
    main()
