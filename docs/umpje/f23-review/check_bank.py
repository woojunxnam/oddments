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


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    review_drafts(parser.parse_args().write)
