"""Verify unscored Practice through the actual UI with a clean browser context."""
import argparse
import csv
import functools
import http.server
import io
import subprocess
import threading
from collections import defaultdict
from contextlib import contextmanager
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
import open_extras  # noqa: F401


@contextmanager
def site_url(public):
    if public:
        yield 'https://woojunxnam.github.io/oddments/'
        return

    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(Handler, directory='site')
    with http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f'http://127.0.0.1:{server.server_port}/'
        finally:
            server.shutdown()
            thread.join()


def verify(base, commit=None):
    cases = defaultdict(dict)
    manifest = Path('docs/retake-v11/original-cases.csv')
    if commit:
        sha = subprocess.check_output(['git', 'rev-parse', '--verify', '--end-of-options', commit + '^{commit}'],
                                      text=True).strip()
        stream = io.StringIO(subprocess.check_output(
            ['git', 'show', f'{sha}:{manifest.as_posix()}'], encoding='utf8'))
        print('Testing deployed case manifest', sha, flush=True)
    else:
        stream = manifest.open(encoding='utf8')
    with stream:
        for row in csv.DictReader(stream):
            assert row['scoring'] == row['mock'] == 'EXCLUDED'
            cases[row['unit']][row['questionId']] = row['target']
    chapters = sorted({uid[:3] for uid in cases})
    assert len(chapters) == 9 and len(cases) == 60
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(reduced_motion='reduce')
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(base + '#practice')
        page.select_option('#round-size', '40')
        page.select_option('#round-filter', 'new')
        article = page.locator('#round-item article')
        status = page.locator('#round-status')
        start = page.locator('#round-start')
        next_button = page.locator('#round-next')

        def start_round(scope):
            page.select_option('#round-scope', scope)
            start.click()
            expect(start).to_be_enabled(timeout=30000)
            expect(article).to_have_count(1)

        visited = set()
        for uid, expected in cases.items():
            start_round(uid)
            for number in range(1, len(expected) + 1):
                expect(status).to_contain_text(f'{uid} · {number} of {len(expected)} ·')
                key = article.get_attribute('id')
                assert key not in visited and key in expected, (uid, key)
                visited.add(key)
                expect(article.locator('input')).to_have_count(4)
                expect(article.locator('details a')).to_have_attribute('href', expected[key])
                expect(article.locator('details details p').first).not_to_be_empty()
                next_button.click()
            expect(status).to_contain_text('Round complete')
        print('PASS unique draft IDs and lesson targets', len(visited), flush=True)
        for chapter in chapters + ['']:
            start_round(chapter)
            count = min(40, sum(len(items) for uid, items in cases.items() if uid.startswith(chapter)))
            seen = set()
            for number in range(1, count + 1):
                key = article.get_attribute('id')
                uid = status.inner_text()[:6]
                assert uid.startswith(chapter) and key in cases[uid] and key not in seen
                seen.add(key)
                if not chapter and number == count:
                    break
                next_button.click()
        print('PASS chapters and mixed rounds', base, flush=True)
        article.locator('input').first.check()
        article.locator('.submit-answer').click()
        article.get_by_text('Uncertain', exact=True).click()
        page.reload()
        page.goto(base + '#review')
        page.click('[data-review=unsure]')
        expect(article).to_have_id(key, timeout=30000)
        article.locator('input').first.check()
        article.locator('.submit-answer').click()
        article.get_by_text('Clear flag').click()
        start.click()
        expect(status).to_contain_text('No matching cases')
        uid = 'C02.01'
        prior = next(k for k, target in cases[uid].items() if target.endswith('#framework'))
        storage_key = 'oddments.mpje.learn.flag.' + prior + '@older'
        page.evaluate("k => localStorage.setItem(k, 'missed')", storage_key)
        page.select_option('#round-filter', 'earlier')
        start_round(uid)
        expect(article).to_have_id(prior)
        expect(status).to_contain_text('Earlier flags: missed')
        article.locator('input').first.check()
        article.locator('.submit-answer').click()
        article.get_by_text('Uncertain', exact=True).click()
        page.select_option('#round-filter', 'flagged')
        start_round(uid)
        expect(article).to_have_id(prior)
        expect(status).not_to_contain_text('Earlier flags')
        article.locator('input').first.check()
        article.locator('.submit-answer').click()
        article.get_by_text('Clear flag').click()
        article.locator('summary').last.click()
        article.get_by_role('button', name='Practice this decision', exact=False).click()
        expect(article).not_to_have_id(prior)
        expect(article.locator('details a')).to_have_attribute('href', cases[uid][prior])
        assert page.evaluate('k => localStorage.getItem(k)', storage_key) == 'missed'
        start.click()
        expect(status).to_contain_text('No matching cases')
        print('PASS prior revision isolation, combined flags and lesson-specific practice')
        assert not errors, errors
        browser.close()
        print('PASS uncertainty, reload, review and removal')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--public', action='store_true')
    parser.add_argument('--commit', help='Use the deployed revision of the case manifest')
    args = parser.parse_args()
    if args.commit and not args.public:
        parser.error('--commit requires --public')
    with site_url(args.public) as url:
        verify(url, args.commit)
