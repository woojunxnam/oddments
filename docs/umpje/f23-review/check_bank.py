"""Check the independent first read against frozen UMPJE drafts and chapter anchors."""
import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
DOC = HERE.parent
ROOT = DOC.parents[1]
AUDITS = DOC / 'audits/2026-12-09-final'
MAIN = 'bfefe5aaa673e3588ecdadb9b49fb8d79b394611'
RESEARCH = '6e67489b2ac7d7c324a13ebcc8dfb6e87ef35680'


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def fingerprint(q):
    raw = json.dumps(q, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(raw.encode()).hexdigest()


def review_drafts(write):
    packets = read(AUDITS / 'f16/question-preservation-baseline.json')['packets']
    originals = {}
    for packet in packets:
        path = ROOT / packet['path']
        raw = path.read_text(encoding='utf8').encode()
        assert hashlib.sha256(raw).hexdigest() == packet['sha256'], path
        for q in json.loads(raw)['questions']:
            assert q['id'] not in originals
            assert q['status'] == 'AUDIT_PENDING' and q['release_eligible'] is False
            originals[q['id']] = q
    assert len(originals) == 272 and len(packets) == 26
    pages = {}
    rows = []
    source_ids = {}
    with (DOC/'f18-review/draft-screen.csv').open(encoding='utf8') as source:
        paths = {r['id']: r for r in csv.DictReader(source)}
    for label, start, end in [('early', 1, 90), ('middle', 91, 180), ('late', 181, 272)]:
        report = read(HERE / (label+'.json'))
        assert report['baseline']['main'] == MAIN and report['baseline']['research'] == RESEARCH
        assert report['method'] and report['reviewer'] and report['formal_release_approval'] is False
        sources = {s['id'] for s in report['sources'] if s['url'].startswith('https://') and s['pinpoint'] and s['version']}
        assert len(sources) == len(report['sources'])
        assert sorted(x['id'] for x in report['items']) == [f'UMPJE-Q-{n:04}' for n in range(start, end+1)]
        for result in report['items']:
            uid = result['id']
            q = originals[uid]
            source_ids[uid] = result['source_ids']
            assert result['sha256'] == fingerprint(q), uid
            assert result['decision'] in ('KEEP', 'REVISE', 'HOLD') and result['reason'].strip()
            assert result['answer'] in ('A','B','C','?')
            assert result['source_ids'] and set(result['source_ids']) <= sources, uid
            chapter = f"chapter-{q['chapter']:02}.html"
            if chapter not in pages:
                pages[chapter] = BeautifulSoup((ROOT/'site/umpje'/chapter).read_bytes(), 'html.parser')
            assert result['anchor'] and len(pages[chapter].find_all(id=result['anchor'])) == 1, uid
            rows.append(dict(id=uid, chapter=q['chapter'], review=label+'.json',
                             disposition=result['decision'], initial_match=int(q['correct']==result['answer']),
                             note=chapter+'#'+result['anchor'], linked_hold=paths[uid]['hold_path'],
                             item_sha256=result['sha256'], release_eligible='false'))
    assert len(rows)==272 and len(pages)==29
    assert len({r['id'] for r in rows}) == len(rows)
    assert Counter(r['disposition'] for r in rows)=={'KEEP':180, 'REVISE':86, 'HOLD':6}
    assert {int(r['id'][-4:]) for r in rows if not r['initial_match']} == {47,48,57,100,103,220}
    out = io.StringIO()
    csvout = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
    csvout.writeheader()
    csvout.writerows(sorted(rows, key=lambda x:x['id']))
    path = HERE/'question-review.csv'
    if write:
        path.write_bytes(out.getvalue().encode())
    assert path.read_text(encoding='utf8') == out.getvalue()
    print('Independent draft dispositions',Counter((r['disposition'],bool(r['linked_hold'])) for r in rows))
    review_candidates(rows, originals, source_ids, write)


def review_candidates(rows, originals, source_ids, write):
    earlier = {q['id']: q for q in read(HERE/'superseded.json')['items']}
    assert len(earlier) == 7
    pending = {r['id']: r for r in rows if r['disposition'] == 'REVISE'}
    output = []
    seen = set()
    stems = set()
    for label, count in [('revision', 20), ('federal', 19), ('practice', 23), ('operations', 24)]:
        draft = read(HERE / (label + '-candidates.json'))
        verdict = read(HERE / (label + '-review.json'))
        assert draft['formal_release_approval'] is False and draft['status'] == 'DRAFT_ONLY'
        assert verdict['formal_release_approval'] is False and verdict['reviewer'] and verdict['method']
        checked = {item['id']: item for item in verdict['items']}
        assert len(draft['items']) == len(checked) == len(verdict['items']) == count
        for item in draft['items']:
            uid = item['id']
            assert uid not in seen and uid in pending, uid
            seen.add(uid)
            source = pending[uid]
            report = checked[uid]
            digest = item.pop('sha256')
            assert fingerprint(item) == digest == report['sha256'], uid
            assert digest != source['item_sha256'] == item['base_sha256'], uid
            assert item['chapter'] == originals[uid]['chapter'] and item['release_eligible'] is False
            assert item['review_packet'] == source['review']
            assert item['anchor'] == source['note'].split('#')[1]
            if uid == 'UMPJE-Q-0075':
                assert item['scope'] == 'AGENCY_GUIDANCE_ONLY'
            else:
                assert item.get('scope', originals[uid]['scope']) == originals[uid]['scope']
            assert item['revision'] in ('f23-r1', 'f23-r2')
            if item['revision'] == 'f23-r2':
                prior = earlier.pop(uid)
                assert item['prior_candidate_sha256'] == prior.pop('sha256') == fingerprint(prior) != digest
                assert prior['release_eligible'] is False and prior['base_sha256'] == item['base_sha256']
            assert item['stem'].strip() and item['stem'] not in stems
            stems.add(item['stem'])
            assert len(item['options']) == len(set(item['options'])) == len(item['rationales']) == 3
            assert all(x.strip() for x in item['options'] + item['rationales'])
            assert item['correct'] == report['answer'] == originals[uid]['correct']
            assert report['reason'] and report['decision'] == 'KEEP' and report['note_sufficient'] is True
            assert set(item['source_ids']) == set(report['source_ids']) == set(source_ids[uid])
            output.append(dict(id=uid, candidate=label+'-candidates.json', revision=item['revision'],
                               item_sha256=digest, review=label+'-review.json', decision=report['decision'],
                               note=source['note'], linked_hold=source['linked_hold'],
                               note_sufficient=True, release_eligible=False))
    assert not earlier and seen == set(pending) and len(output) == 86
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(output[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(sorted(output, key=lambda r:r['id']))
    path = HERE/'candidate-review.csv'
    if write:
        path.write_bytes(out.getvalue().encode())
    assert path.read_text(encoding='utf8') == out.getvalue()
    print('Reviewed candidate versions', Counter(r['revision'] for r in output), 'released 0')



def check_state_evidence():
    source = HERE / 'state-followup.json'
    audit = read(HERE / 'state-check.json')
    assert audit['source_sha256_lf'] == hashlib.sha256(source.read_text(encoding='utf8').encode()).hexdigest()
    for record in (audit, read(source)):
        assert record['formal_release_approval'] is False and record['state_cells_changed'] == 0
        assert record['objective_id'] == 'UMPJE-CH09-U09' and record['cell'] == 'CS-RX-ADAPT-003'
        assert len(record['rows']) == 11
        assert {item['state'] for item in record['rows']} == set('AZ CO FL IA KS MD MT NC RI VA WA'.split())
    for row in audit['rows']:
        assert row['verdict'] == 'HOLD' and row['limited_evidence'] == 'KEEP'
        assert row['confirmed'] and row['limits']


if __name__ == '__main__':
    check_state_evidence()
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    review_drafts(parser.parse_args().write)
