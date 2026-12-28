"""Run with Python UTF-8 mode and Playwright Chromium. Synthetic data only."""
import csv
import functools
import http.server
import threading
import json
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, expect
import open_extras  # noqa: F401
from verify_study_hub_browser import verify


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


paired = [f'C{chapter:02}.{unit:02}' for chapter, count in [(1, 7), (2, 4), (3, 5)]
          for unit in range(1, count + 1)] + ['C05.03','C05.04','C05.06','C09.01','C09.02','C09.03','C09.04'] + ['C07.06','C08.01','C08.02','C08.03','C08.04','C08.06'] + ['C06.02','C06.04','C06.05','C06.06','C06.07','C06.08']


def static_checks():
    site = Path('site')
    hub = BeautifulSoup((site / 'index.html').read_text(encoding='utf8'), 'html.parser')
    assert len(hub.select('[data-unit]')) == 60
    assert all(u.select_one('a') for u in hub.select('[data-unit]'))
    for link in hub.select('[data-unit] a'):
        url = urlsplit(link['href'])
        path = site / url.path
        if path.is_dir():
            path /= 'index.html'
        assert path.exists(), path
        if url.fragment:
            assert f'id="{url.fragment}"' in path.read_text(encoding='utf8'), url
    requirements = {r['requirementId']: r for p in Path('docs/retake-v10/census').glob('*.json')
                    for r in json.loads(p.read_text(encoding='utf-8-sig')).get('requirements', [])}
    findings = json.loads(Path('docs/retake-v11/hold-review.json').read_text(encoding='utf8'))
    grouped = json.loads(Path('docs/retake-v11/units/C07.json').read_text(encoding='utf8'))
    for uid in tuple(grouped) + tuple(paired) + ('C04.01', 'C04.02', 'C04.03', 'C04.04', 'C04.05', 'C04.06', 'C04.07', 'C04.08', 'C07.05', 'C07.01', 'C07.09', 'C08.07', 'C08.08', 'C08.05', 'C05.01', 'C05.02', 'C06.03', 'C09.05', 'C06.01'):
        unit = grouped.get(uid) or json.loads(Path(f'docs/retake-v11/units/{uid}.json').read_text(encoding='utf8'))
        for section in unit['sections']:
            ids = [r if isinstance(r, str) else f'MA10-R-{r:06d}' for r in section['refs']]
            assert all(r in requirements for r in ids)
            if section.get('recall') or section.get('question') or section.get('items') or any(c['anchor'] == section['anchor'] for c in unit.get('cases', [])):
                assert ids and all(requirements[r]['legalStatus'] == 'SOURCE_CHECKED' or (
                    r in {'C05.03': ('MA10-R-001445', 'MA10-R-001446', 'MA10-R-001458', 'MA10-R-001460', 'MA10-R-001463', 'MA10-R-001466'),
                          'C09.03': ('MA10-R-001464',), 'C04.02': ('MA10-R-001297', 'MA10-R-001530'), 'C04.03': ('MA10-R-000970', 'MA10-R-001041'), 'C04.08': ('MA10-R-000961',), 'C07.05': ('MA10-R-000964',),
                    'C07.01': ('MA10-R-000823', 'MA10-R-000926'), 'C07.07': ('MA10-R-001021',), 'C07.09': ('MA10-R-001021',),
                    'C06.02': ('MA10-R-001257',), 'C06.03': ('MA10-R-000646', 'MA10-R-000650'), 'C06.01': ('MA10-R-000696',), 'C08.07': ('MA10-R-000929', 'MA10-R-001062', 'MA10-R-001336', 'MA10-R-001069')}.get(uid, ())
                    and findings[r]['author'] == 'SOURCE_CHECKED') for r in ids)
    root = Path('docs/retake-v11')
    with (root / 'delivery.csv').open(encoding='utf-8-sig') as f:
        targets = {r['recordId']: r['noteTarget'] for r in csv.DictReader(f)
                   if r['kind'] == 'speed' and r['mode'] == 'UNSCORED'}
    with (root / 'original-cases.csv').open(encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            assert r['questionId'] not in targets
            targets[r['questionId']] = r['target']
    checked = set()
    for path in (site / 'learn').glob('*.html'):
        soup = BeautifulSoup(path.read_text(encoding='utf8'), 'html.parser')
        ids = [x['id'] for x in soup.select('[id]')]
        assert len(ids) == len(set(ids))
        for case in soup.select('#quiz article, #cases article'):
            key = case['id']
            assert key not in checked, key
            link = case.select_one('a[href^="#"]')['href']
            assert link.startswith('#') and link[1:] in ids, (key, link)
            assert path.relative_to(site).as_posix() + link == targets[key], key
            checked.add(key)
        for a in soup.select('a[href]'):
            url = urlsplit(a['href'])
            if url.scheme or url.netloc:
                continue
            if url.path:
                assert (path.parent / url.path).exists(), url
            elif url.fragment:
                assert url.fragment in ids, url
    assert checked == targets.keys(), targets.keys() - checked
    print('PASS all 60 unit references and local reader anchors,', len(checked), 'exact quiz returns')


def test(base):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(reduced_motion='reduce')
        p = ctx.new_page()
        p.set_default_timeout(4500)
        errors = []
        p.on('pageerror', lambda exc: errors.append(str(exc)))
        p.goto(base)
        status = p.locator('a[href="practice-expansion/"]')
        expect(status).to_have_count(1)
        p.locator('[data-tab="archive"]').click()
        status.first.click()
        expect(p.locator('#draft-title')).to_contain_text('DRAFT')
        expect(p.locator('script')).to_have_count(1)
        expect(p.locator('script[src="../assets/learning-tools.js"][data-oddments-tools][defer]')).to_have_count(1)
        for width in (320, 390, 768, 1440):
            p.set_viewport_size({'width': width, 'height': 900})
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
        p.locator('header a').first.click()
        expect(p.locator('a[href="notes/"]').first).to_be_attached()
        p.goto(base + '#learn')
        expect(p.locator('[data-unit]')).to_have_count(60)
        p.goto(base + '#practice')
        p.select_option('#round-scope', 'C08.05')
        p.select_option('#round-filter', 'new')
        p.click('#round-start')
        expect(p.locator('#round-status')).to_contain_text('C08.05 \u00b7 1 of 4')
        case = p.locator('#round-item article')
        qid = case.get_attribute('id')
        case.locator('input').first.check()
        case.locator('.submit-answer').click()
        case.get_by_text('I missed this').click()
        case.locator('summary').last.click()
        expect(case.locator('details details p').first).to_be_visible()
        case.get_by_text('Retry', exact=True).click()
        expect(case.locator('input').first).not_to_be_checked()
        p.goto(base + 'learn/C08.05.html#' + qid)
        p.locator('#' + qid + ' input').first.check()
        p.locator('#' + qid + ' .submit-answer').click()
        expect(p.locator('#' + qid + ' [role=status]')).to_contain_text('missed')
        p.goto(base + 'learn/C02.04.html#recall')
        p.click('#reveal')
        p.click('[data-rating=again]')
        p.reload()
        p.click('#due')
        expect(p.locator('#card')).to_contain_text('package size')
        p.goto(base + '#review')
        p.click('[data-review=missed]')
        expect(p.locator('#round-item article')).to_have_id(qid)
        p.select_option('#round-filter', '')
        p.select_option('#round-scope', 'C04')
        p.click('#round-start')
        expect(p.locator('#round-status')).to_contain_text('C04.')
        p.select_option('#round-scope', '')
        p.click('#round-start')
        expect(p.locator('#round-status')).to_contain_text('1 of 5')
        seen = set()
        for i in range(5):
            seen.add(p.locator('#round-status').inner_text()[:6])
            p.click('#round-next')
        assert len(seen) == 5
        p.goto(base + '#learn')
        expect(p.locator('[data-chapter]')).to_have_count(9)
        p.fill('#unit-search', 'C04.04')
        expect(p.locator('#unit-count')).to_have_text('1 unit')
        p.focus('[data-unit="C04.04"] a')
        p.keyboard.press('Enter')
        p.wait_for_selector('#question-title')
        for width in (390, 768, 1440):
            p.set_viewport_size({'width': width, 'height': 900})
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
        p.check('#read-unit')
        p.click('a[href="#memorize"]')
        expect(p.locator('#memorize tbody tr')).to_have_count(27)
        expect(p.locator('#central-fill .worked-decision tbody tr')).to_have_count(3)
        targets = p.locator('tbody th a').evaluate_all('(links) => links.map(a => a.hash)')
        assert len(set(targets)) == 27
        for target in targets:
            expect(p.locator(target + ' h2')).to_have_count(1)
        expect(p.locator('#cases article')).to_have_count(7)
        p.click('a[href="#recall"]')
        p.click('#reveal')
        p.click('[data-rating="again"]')
        p.click('#due')
        expect(p.locator('#card')).not_to_contain_text('End of this selection')
        expect(p.locator('#card')).not_to_be_empty()
        p.click('#more-tools nav a[href="#quiz"]')
        p.check('[name=answer][value=A]')
        p.check('[name=confidence][value=sure]')
        p.click('#check-answer')
        expect(p.locator('#feedback-heading')).to_have_text('Review this rule')
        p.click('#feedback .back')
        assert p.url.endswith('#order')
        p.go_back()
        p.go_forward()
        p.reload()
        expect(p.locator('#read-unit')).to_be_checked()
        p.click('#order .back')
        p.click('#retry-question')
        p.check('[name=answer][value=B]')
        p.check('[name=confidence][value=unsure]')
        p.click('#check-answer')
        expect(p.locator('#feedback-heading')).to_have_text('Correct')
        expect(p.locator('#feedback')).to_contain_text('Repeats: 1')
        p.goto(base + '#review')
        p.click('#review .course a:first-of-type')
        expect(p.locator('#feedback')).to_contain_text('First attempt: incorrect')
        p.goto(base + '#practice')
        p.locator('#practice .course summary').filter(has_text='C04').click()
        p.click('a[href*="scope=C04.04"]')
        expect(p.locator('#question-dots button')).to_have_count(6)
        for value in 'ACDE':
            p.check('[name=answer][value=' + value + ']')
        p.check('[name=confidence][value=sure]')
        p.click('#check-answer')
        expect(p.locator('#feedback-heading')).to_have_text('Correct')
        p.goto(base + 'retake/practice.html?q=MA-RETAKE-LABEL-001')
        expect(p.locator('#feedback-heading')).to_have_text('Correct')
        p.goto(base + 'learn/C04.04.html?scope=C04#quiz')
        expect(p.locator('#question-dots button')).to_have_count(7)
        p.goto(base + '#learn')
        expect(p.locator('#resume')).to_contain_text('Continue')
        p.click('#resume')
        expect(p.locator('#question-dots button')).to_have_count(8)
        other = ctx.new_page()
        other.goto(base + 'learn/C04.04.html?scope=C04.01#quiz')
        other.check('[name=answer][value=C]')
        other.check('[name=confidence][value=sure]')
        other.click('#check-answer')
        expect(p.locator('#practice-first')).to_contain_text('2/3 correct')
        other.fill('#personal-note', 'synthetic')
        other.reload()
        expect(other.locator('#personal-note')).to_have_value('synthetic')
        for case in p.locator('#cases article').all():
            case.locator('input').first.check()
            case.locator('.submit-answer').click()
            expect(case.locator('details li')).to_have_count(4)
        for href in p.locator('a[href^="#"]').evaluate_all('(els) => els.map(a=>a.hash)'):
            expect(p.locator(href)).to_have_count(1)
        for uid, size in [ (u, {'C01.04': 18, 'C08.06': 21, 'C08.01': 4, 'C07.06': 18, 'C06.04': 23, 'C06.08': 11, 'C06.07': 6, 'C06.02': 11, 'C06.06': 15, 'C06.05': 13, 'C02.03': 4, 'C02.01': 5, 'C02.02': 4, 'C02.04': 5, 'C01.07': 36, 'C01.03': 44, 'C01.02': 23, 'C01.01': 4, 'C01.06': 48, 'C01.05': 16, 'C03.01': 5, 'C03.02': 7, 'C03.03': 7, 'C03.04': 5, 'C03.05': 5, 'C05.03': 9, 'C05.04': 7, 'C05.06': 11, 'C09.02': 6, 'C09.04': 7, 'C09.01': 4, 'C09.03': 7}.get(u, 2)) for u in paired] + [('C04.01', 19), ('C04.02', 7), ('C04.03', 34), ('C04.05', 34), ('C04.06', 22), ('C04.07', 13), ('C04.08', 22), ('C05.01', 27), ('C05.02', 27), ('C05.05', 51), ('C08.08', 36), ('C08.05', 33), ('C06.03', 9), ('C09.05', 3), ('C06.01', 37), ('C07.02', 33), ('C07.03', 21), ('C07.04', 31), ('C07.05', 15), ('C07.01', 27), ('C07.09', 19), ('C08.07', 12), ('C07.07', 28), ('C07.08', 22)]:
            p.goto(base + 'learn/' + uid + '.html')
            for width in (390, 768, 1440):
                p.set_viewport_size({'width': width, 'height': 900})
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'), (uid, width)
            expect(p.locator('#quiz article')).to_have_count(size)
            if uid == 'C05.05':
                original = p.locator('article[id^="V11-CDTM-"]')
                expect(original).to_have_count(3)
                for case in original.all():
                    case.locator('input').first.check()
                    case.locator('.submit-answer').click()
                    expect(case.locator('details li')).to_have_count(4)
                    case.locator('details a').first.click()
                    p.click('#return-case')
                    expect(case.locator('details[open]')).to_have_count(0)
            p.click('#reveal')
            expect(p.locator('#answer p')).not_to_be_empty()
            p.click('[data-rating="hard"]')
            p.locator('#quiz article input').first.check()
            p.locator('#quiz .submit-answer').first.click()
            p.locator('#quiz details a').first.click()
            p.click('#return-case')
            expect(p.locator('#quiz details[open]')).to_have_count(0)
            p.goto(base + '#learn')
            expect(p.locator('#resume')).to_contain_text(uid)
        print('PASS returns, CDTM and C07 partial readers, recall, retry and resume')
        assert not errors, errors
        print('PASS hub, read, recall, due, SBA, SATA, review, retry, history, reload, widths')
        slow = browser.new_page()
        stalled = []
        slow.route('**/retake/study-data.json', lambda route: stalled.append(route))
        slow.goto(base + 'learn/C04.03.html', wait_until='domcontentloaded')
        expect(slow.locator('#card')).to_have_text('Loading recall…')
        for selector in ('#all', '#due', '#reveal'):
            expect(slow.locator(selector)).to_be_disabled()
        slow.wait_for_load_state('load')
        assert len(stalled) == 1
        stalled[0].continue_()
        expect(slow.locator('#reveal')).to_be_enabled()
        slow.click('#reveal')
        expect(slow.locator('#answer p')).not_to_be_empty()
        print('PASS delayed recall response')
        offline = browser.new_page(java_script_enabled=False)
        offline.goto(base + 'learn/C04.04.html')
        expect(offline.locator('#container')).to_be_visible()
        expect(offline.locator('#memorize tbody tr')).to_have_count(27)
        expect(offline.locator('#central-fill .worked-decision tbody tr')).to_have_count(3)
        expect(offline.locator('#insert-clock')).to_be_visible()
        blocked = browser.new_page()
        blocked.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
        blocked.goto(base + 'learn/C04.04.html')
        expect(blocked.locator('#storage-warning')).to_be_visible()
        expect(blocked.locator('#question-title')).to_be_visible()
        print('PASS no-JS reading and denied storage')
        browser.close()


if __name__ == '__main__':
    static_checks()
    with http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory='site')) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f'http://127.0.0.1:{server.server_port}/'
        try:
            test(base)
            verify(base)
        finally:
            server.shutdown()
