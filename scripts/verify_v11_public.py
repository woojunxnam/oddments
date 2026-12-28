"""Compare deployed study pages against the checked-out commit, then navigate in a fresh browser."""
import hashlib
import os
import sys
import subprocess
import time
from pathlib import Path
from urllib.request import Request, urlopen

from playwright.sync_api import sync_playwright, expect
import open_extras  # noqa: F401

base = os.environ.get('PAGE_URL', 'https://woojunxnam.github.io/oddments/').rstrip('/') + '/'
site = Path('site')
commit = subprocess.check_output(['git', 'rev-parse', '--verify', sys.argv[1] if len(sys.argv) > 1 else 'HEAD'], text=True).strip()
paths = ['index.html', 'assets/course.css', 'assets/course.js', 'assets/unit.mjs', 'retake/app.js']
if subprocess.check_output(['git', 'ls-tree', '--name-only', commit, 'site/paired-practice.html']):
    paths.append('paired-practice.html')
workshop = subprocess.check_output(['git', 'ls-tree', '--name-only', commit, 'site/assets/workshop.mjs'])
if workshop:
    paths.append('assets/workshop.mjs')
for path in ('assets/decision-drills.json', 'assets/decision-drills.mjs', 'study-boundaries.html', 'assets/study.css',
             'assets/study.mjs', 'assets/study-core.mjs', 'assets/study-deck.json', 'assets/study-index.json'):
    if subprocess.check_output(['git', 'ls-tree', '--name-only', commit, 'site/'+path]):
        paths.append(path)
readers = [p.removeprefix('site/') for p in subprocess.check_output(
    ['git', 'ls-tree', '-r', '--name-only', commit, 'site/learn'], text=True).splitlines() if p.endswith('.html')]
assert readers
for path in paths + readers:
    expected = subprocess.check_output(['git', 'show', f'{commit}:site/{path}'])
    req = Request(base + path + '?v=' + commit, headers={'Cache-Control': 'no-cache'})
    with urlopen(req, timeout=30) as response:
        body = response.read()
        assert response.status == 200 and body == expected, (path, response.status, 'payload mismatch')
    print(path, hashlib.sha256(body).hexdigest())

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    page.goto(base + '#learn')
    expect(page.locator('[data-unit]')).to_have_count(60)
    for path in readers:
        uid = Path(path).stem
        page.fill('#unit-search', uid)
        print('Opening', uid, flush=True)
        with page.expect_response(lambda r: r.request.is_navigation_request() and r.url == base + path) as nav:
            page.locator(f'[data-unit="{uid}"] a[href="{path}"]').click()
        response = nav.value
        for delay in (3, 10):
            if response.status not in (429, 500, 502, 503, 504):
                break
            print('Transient reader response', response.status, response.url, flush=True)
            time.sleep(delay)
            response = page.reload()
        assert response.status == 200 and page.url == base + path, (uid, response.status, page.url)
        notice = page.locator('.notice', has_text='Study Preview').first
        expect(notice).to_be_visible(timeout=20000)
        expect(page.locator('#card')).not_to_be_empty(timeout=20000)
        page.click('#reveal')
        expect(page.locator('#answer p')).not_to_be_empty()
        page.locator('nav a[href="../#learn"]').first.click()
        expect(page.locator('#resume')).to_contain_text(uid)
    if workshop:
        page.goto(base + '#practice')
        page.select_option('#round-filter', 'new')
        page.click('#round-start')
        expect(page.locator('#round-status')).to_contain_text('1 of 5', timeout=30000)
        page.locator('#round-item input').first.check()
        page.locator('#round-item .submit-answer').click()
        page.locator('#round-item summary').last.click()
        expect(page.locator('#round-item details details p').first).to_be_visible()
    page.goto(base + 'learn/C04.04.html?scope=mixed#quiz')
    expect(page.locator('#question-title')).not_to_be_empty()
    browser.close()
print('PASS public payload, navigation, recall and quiz', commit, len(readers))
