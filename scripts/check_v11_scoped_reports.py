"""Verify supplemental legal reports without changing lesson or assessment eligibility."""
from collections import Counter
import csv
import json
from pathlib import Path
import re

from v11_adjudication import digest, official


ROOT = Path('docs/retake-v11')


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf8'))


def verify(meta, drafts, sessions, instances, public=None, lessons=None):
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
    by_id = {(d.get('requirementId') or d.get('id') or d['question']['id']): d
             for d in drafts}
    assert len(by_id) == len(drafts) == len(report['items'])
    for item in report['items']:
        key = item['id']
        draft = by_id.pop(key)
        assert digest(draft) == item['hash'], key
        assert item['verdict'] in {'KEEP', 'HOLD', 'REVISE'}
        assert item['reason'].strip() and item['citation'].strip()
        assert bool(item['remaining'].strip()) == (item['verdict'] != 'KEEP')
        assert item['sources'] and all(official(s) for s in item['sources'])
        if isinstance(draft.get('question'), dict):
            assert item['solvable'] == 'YES'
            assert sorted(item['choice']) == sorted(draft['question']['answer'])
        if public is not None:
            if lessons is None:
                assert item['choice'] in ('yes', 'no')
                if item['verdict'] == 'KEEP':
                    assert item['choice'] == 'yes', key
            else:
                lesson = lessons[draft['unit'], draft['anchor']]
                assert item['lessonHash'] == digest(lesson)
                assert int(key[-6:]) in lesson['refs']
                assert item['solvable'] == 'YES' and item['choice'] == draft['yes']
            live = public['V11-APPLY-' + key]
            assert all(live[k] == draft[k] for k in
                       ('q', 'yes', 'no', 'a', 'why', 'follow', 'answer', 'url')), key
    assert not by_id
    counts = Counter(i['verdict'] for i in report['items'])
    assert counts == meta['votes']
    print('PASS', meta['source'], dict(counts), 'no release credit')


def verify_rechecks(manifest, reports, sessions, instances):
    review = read('progress.json')['legalReview']
    batch = review['recheck95']
    with (ROOT/'legal-dispositions.csv').open(encoding='utf8') as stream:
        ledger = {r['requirementId']: r for r in csv.DictReader(stream)}
    originals = set()
    for name in batch['reports']:
        packet = read('reviews/' + name)
        assert digest(packet) == manifest['evidenceChecks'][name]['sha256']
        assert packet['base'] == batch['base']
        for vote in packet['items']:
            assert vote['id'] not in originals
            originals.add(vote['id'])
    assert len(originals) == 83
    meta = reports['remaining']
    drafts = []
    for vote in read(meta['source'])['items']:
        key = vote['id']
        name = 'administration-scope.json' if key == 'MA10-R-000643' else ledger[key]['revisionFile']
        proposal = read('reviews/' + name)
        assert proposal['examDate'] == 'HOLD' and proposal['publication'] == 'EXCLUDED'
        assert proposal['mock'] == proposal['scoring'] == 'EXCLUDED'
        draft, = [x for x in proposal['items'] if x['id'] == key]
        assert draft['baseHash'] == ledger[key]['ruleHash']
        drafts.append(draft)
    verify(meta, drafts, sessions, instances)
    rest = {d['id'] for d in drafts}
    assert len(rest) == 12 and not originals & rest
    # Exact ID set at 45c0d043, independent of today's dispositions.
    keys = originals | rest
    assert digest(sorted(keys)) == '3753373bf61241ac5547d43c31f9b10934fffd7fcf10d76ffc91bac110177f00'
    assert batch['checked'] == len(keys)
    assert (batch['originals'], batch['revisions']) == (len(originals), len(rest))
    assert batch['supplement'] == meta['source']
    assert batch['formalHoldsCleared'] == 0 and batch['examDate'] == 'HOLD'
    assert batch['open'] + len(batch['clearedOriginals']) + len(batch['clearedRevisions']) == len(keys)
    for field, column in [('clearedOriginals', 'evidenceEditor'), ('clearedRevisions', 'revisionEditor')]:
        assert len(set(batch[field])) == len(batch[field])
        assert set(batch[field]) <= keys
        for key in batch[field]:
            assert ledger[key][column] == 'KEEP' and ledger[key]['currentLegalStatus'] == 'INDEPENDENT_KEEP'
    assert not set(batch['clearedOriginals']) & set(batch['clearedRevisions'])
    for key in keys:
        row = ledger[key]
        assert row['sourceStatus'] == row['examDate'] == 'HOLD'
        assert row['scoring'] == row['mock'] == 'EXCLUDED'
    print('PASS 95 distinct cases, with proposal and release decisions kept separate.')


def main():
    manifest = read('reviews/hold-adjudication.json')
    primary = [*manifest['reviews'].values(), *manifest['amendments'],
               *manifest['evidenceChecks'].values()]
    if 'managerCorrection' in manifest:
        primary.append(manifest['managerCorrection'])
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
    focus = read('progress.json')['focusPractice']
    packet = read(focus['source'])
    assert digest(packet) == focus['digest']
    meta = focus['lawReview']
    report = read(meta['source'])
    assert report['base'] == meta['base'] and packet['checked'] <= report['checked']
    assert meta['votes'] == {'KEEP': meta['matchingChoices']} == {'KEEP': 27}
    lessons = {(r['unit'], r['anchor']): r for r in packet['lessons']}
    assert len(lessons) == len(packet['lessons']) == 12
    verify(meta, packet['items'], sessions, instances, decisions, lessons)
    partial = read('reviews/partial-r2.json')
    assert partial['status'] == 'LEGAL_HOLD' and partial['publication'] == 'EXCLUDED'
    assert reports['six']['votes'] == {'KEEP': 6}
    assert reports['six']['base'] == read(reports['six']['source'])['base']
    verify(reports['six'], partial['items'], sessions, instances)
    verify_rechecks(manifest, reports, sessions, instances)
    meta = read('progress.json')['legalReview']['boundaryCorrections']
    for source, checksum in [('source', 'proposalHash'), ('recheck', 'recheckHash')]:
        packet = read(meta[source])
        assert digest(packet) == meta[checksum]
        assert packet['status'] == 'LEGAL_HOLD' and packet['examDate'] == 'HOLD'
        assert packet['publication'] == packet['mock'] == packet['scoring'] == 'EXCLUDED'
        for draft in packet['items']:
            history = read('reviews/' + draft['previousReport'])
            review, = [i for i in history['items'] if i['id'] == draft['id']]
            assert digest(review) == draft['previousReportHash']
            if source == 'recheck':
                assert draft['previousHash'] == review['hash'] and review['verdict'] == 'REVISE'
        result = reports['boundary' if source == 'source' else 'followup']
        verify(result, packet['items'], sessions, instances)
        assert result['base'] == read(result['source'])['base']
        assert all(i['evidenceResolved'] is False and i['blocker'].strip()
                   for i in read(result['source'])['items'])
    previous = read(reports['boundary']['source'])['items']
    revised = {i['id'] for i in previous if i['verdict'] == 'REVISE'}
    assert {i['id'] for i in packet['items']} == revised
    assert reports['followup']['votes'] == {'KEEP': len(revised)}
    assert meta['open'] == meta['operativeHolds'] == len(previous)


if __name__ == '__main__':
    main()
