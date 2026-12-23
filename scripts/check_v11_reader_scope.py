"""Recheck reviewer evidence and visible scope warnings for the two edited previews."""
import csv
import hashlib
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup

from v11_adjudication import digest, official


root = Path('docs/retake-v11')
progress = json.loads((root/'progress.json').read_text(encoding='utf8'))
proof = progress['readerCorrections']
update = progress['submissionReview']['readerEvidence']
fresh = json.loads((root/update['source']).read_text(encoding='utf8'))
assert digest(fresh) == update['sha256'] and fresh['auditor_instance']
reading = json.loads((root/'reviews/reading-manifest.json').read_text(encoding='utf8'))
assert reading['status'] == 'STUDY_PREVIEW' and reading['examDate'] == 'HOLD'
assert reading['scoring'] == reading['mock'] == 'EXCLUDED'
reviewers = set()
cases = {}
for source in ('blind-scope-current.csv', 'original-current-scope.csv'):
    with (root/'reviews'/source).open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            assert row['questionId'] not in cases
            cases[row['questionId']] = row
assert len(cases) == 45
for uid, terms in {
    'C05.03': {'supervision': ['8.04(4)(e)', '700.004(B)(6)', 'unresolved conflict'],
               'family': ['under 18', 'only influenza', 'COVID-19']},
    'C06.03': {'sites': ['without additional Board licensure', 'December 1', 'not been reconciled'],
               'wh-apply': ['Do not transfer these intervals to a DCP application']},
}.items():
    entry = proof['units'][uid]
    packet = json.loads((root/entry['source']).read_text(encoding='utf8'))
    assert digest(packet) == entry['reportHash'] and packet['auditor_instance']
    report = packet['units'][uid]
    assert report['legal'] and report['legal'] != 'PENDING'
    assert report['sources'] and all(official(s['official_url'] if isinstance(s, dict) else s)
                                     for s in report['sources'])
    page = Path(f'site/learn/{uid}.html').read_text(encoding='utf8')
    # Keep the Dec 15 packet frozen. Require a complete new blind pass for changed pages.
    assert report['siteSha256'] == entry['siteSha256']
    earlier = fresh['units'][uid]
    assert earlier['siteSha256'] == update['pages'][uid]
    current = earlier
    if uid == 'C05.03':
        record = progress['submissionReview']['vaccineEvidence']
        assert record['source'] == 'reviews/applied-reader-vaccine.json'
        reader = json.loads((root/record['source']).read_text(encoding='utf8'))
        evidence = progress['appliedReview']['reports']['applied-reader-vaccine.json']
        assert digest(reader) == record['sha256'] == evidence['sha256']
        assert len({packet['auditor_instance'], fresh['auditor_instance'],
                    reader['auditor_instance']}) == 3
        current = reader['units'][uid]
        assert current['siteSha256'] == record['siteSha256']
        assert len(current['items']) == 14 and entry['matches'] == 9
        expected = {q['id'] for q in json.loads((root/'reviews/applied-care.json').read_text(
            encoding='utf8'))['items'] if q['unit'] == uid}
        assert len(expected) == 5
        assert {q['id'] for q in current['items']} == expected | {q['id'] for q in earlier['items']}
    if uid == 'C06.03':
        record = progress['submissionReview']['wholesaleEvidence']
        revised = json.loads((root/record['source']).read_text(encoding='utf8'))
        assert digest(revised) == record['sha256']
        assert revised['auditor_instance'] and revised['auditor_instance'] != fresh['auditor_instance']
        current = revised['units'][uid]
        assert current['siteSha256'] == record['siteSha256']
        # Retain the earlier blind pass. Only unpublished candidates can receive scope corrections.
        evidence = progress['appliedReview']['reports']
        def verified(name):
            data = json.loads((root/'reviews'/name).read_text(encoding='utf8'))
            assert digest(data) == evidence[name]['sha256']
            return data
        initial = verified('applied-reader-wholesale.json')
        final = verified('applied-reader-wholesale-final.json')
        assert len({x['auditor_instance'] for x in (initial,final,revised,fresh)}) == 4
        scope = json.loads((root/'reviews/wholesale-candidate-scope.json').read_text(encoding='utf8'))
        assert scope['status'] == 'LEGAL_HOLD' and scope['examDate'] == 'HOLD'
        assert scope['publication'] == scope['scoring'] == scope['mock'] == 'EXCLUDED'
        assert final['scopeHash'] == digest(scope)
        bank = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
        catalog = {q['id']:q for group in bank['sets'] for q in group['questions']}
        blind = initial['units'][uid]
        assert blind['siteSha256'] == final['units'][uid]['siteSha256']
        second = {x['id']:x for x in final['units'][uid]['items']}
        assert len(second) == len(blind['items']) == 50
        changed = {x['id']:x for x in scope['items']}
        assert len(changed) == len(scope['items']) == 5
        for prior_vote in current['items']:
            assert prior_vote['choice'] == second[prior_vote['id']]['choice']
            assert prior_vote['verdict'] == 'KEEP' and prior_vote['solvable'] == 'YES'
        assert {x['id'] for x in blind['items']} == set(second)
        for vote in blind['items']:
            k = vote['id']
            assert vote['choice'] == second[k]['choice'] and vote['reason']
            if k in changed:
                change = changed.pop(k)
                assert vote['verdict'] == 'REVISE' and vote['solvable'] == 'NO'
                assert change['previousHash'] == digest(catalog[k]) and change['priorReviewHash'] == digest(vote)
                assert change['context'] and change['stem'] == change['context']+' '+catalog[k]['stem']
                assert k not in page and change['stem'] not in page
            else:
                assert vote['verdict'] == 'KEEP' and vote['solvable'] == 'YES'
        assert not changed
        current = final['units'][uid]
    # The old blind votes remain frozen. Require a complete second pass tied to
    # the exact rewritten page, including the unpublished comparison cases.
    link = reading['units'][uid]
    assert link['previousSiteSha256'] == current['siteSha256']
    reread = json.loads((root/f'reviews/reading-blind-{uid}.json').read_text(encoding='utf8'))
    assert digest(reread) == link['sha256'] and reread['unit'] == uid
    assert reread['auditor_instance'] and reread['auditor_instance'] not in reviewers
    assert reread['auditor_instance'] not in (packet['auditor_instance'], fresh['auditor_instance'],
                                               reader['auditor_instance'] if uid == 'C05.03' else final['auditor_instance'])
    reviewers.add(reread['auditor_instance'])
    assert reread['legal'] and reread['sources'] and all(official(s) for s in reread['sources'])
    assert hashlib.sha256(page.encode()).hexdigest() == reread['siteSha256'] == link['siteSha256']
    reread_votes = {v['id']: v for v in reread['items']}
    assert len(reread_votes) == len(reread['items']) == len(current['items'])
    for old in current['items']:
        new = reread_votes[old['id']]
        assert new['choice'] == old['choice'] and new['reason'], new['id']
        assert new['verdict'] == 'KEEP' and new['solvable'] == 'YES', new['id']
    assert current['legal'] and current['legal'] != 'PENDING'
    assert current['sources'] and all(official(url) for url in current['sources'])
    votes = {x['id']:x for x in current['items']}
    old_votes = {x['id']:x for x in earlier['items']}
    assert len(old_votes) == len(earlier['items']) == entry['matches']
    assert len(votes) == len(current['items'])
    if '--public' in sys.argv:
        url = f'https://woojunxnam.github.io/oddments/learn/{uid}.html?v=' + reread['siteSha256']
        with urlopen(Request(url, headers={'Cache-Control':'no-cache'}), timeout=30) as response:
            assert response.status == 200 and response.read().decode().replace('\r\n', '\n') == page
    soup = BeautifulSoup(page, 'html.parser')
    for card in soup.select('article[data-answer]'):
        assert reread_votes[card['id']]['choice'] == card['data-answer']
    for card in soup.select('#sata article, #five article'):
        vote = votes.pop(card['id'])
        assert vote['choice'] == card['data-answer'] and vote['reason']
        assert vote['verdict'] == 'KEEP' and vote['solvable'] == 'YES'
    assert len(votes) == entry['matches']
    for anchor, words in terms.items():
        section = soup.select_one('section#' + anchor)
        assert section and not section.has_attr('hidden')
        assert all(word in section.get_text() for word in words)
    assert len(report['items']) == entry['matches']
    for vote in report['items']:
        prior = old_votes.pop(vote['id'])
        assert prior['choice'] == vote['choice'] and prior['reason']
        assert prior['verdict'] == 'KEEP' and prior['solvable'] == 'YES'
        latest = votes.pop(vote['id'])
        assert latest['choice'] == vote['choice'] and latest['reason']
        assert latest['verdict'] == 'KEEP' and latest['solvable'] == 'YES', latest
        row = cases.pop(vote['id'])
        assert row['unit'] == uid and row['siteSha256'] == report['siteSha256']
        assert row['choice'].replace('|', '') == vote['choice']
        assert row['reason'] == vote['reason'] and row['verdict'] == vote['verdict']
    print('PASS', uid, 'scope, page and blind evidence', len(current['items']))
assert not cases
