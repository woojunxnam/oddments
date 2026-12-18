"""Exercise canonical Mixed 120 with synthetic attempts only."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from verify_v11_rounds import site_url


def read(path):
    return json.loads((Path('site') / path).read_text(encoding='utf8'))


def verify(public):
    bank = {q['question_id']: q for q in read('generated/questions.json')['questions']}
    manifest = read('mixed-120.json')
    held = {h['question_id'] for h in read('verified-law/delivery-holds.json')['holds']}
    assert len(manifest) == len({bank[q]['family_id'] for q, _, _ in manifest}) == 120
    for q, digest, target in manifest:
        assert q not in held and digest == bank[q]['question_content_hash']
        page, anchor = target.split('#')
        assert f'id="{anchor}"' in (Path('site') / page).read_text(encoding='utf8')
    with site_url(public) as base, sync_playwright() as pw:
        browser = pw.chromium.launch()
        p = browser.new_page(viewport={'width':390, 'height':840}, reduced_motion='reduce')
        p.on('pageerror', lambda error: print('Browser error', error))
        if public:
            for path in ('mixed-120.json', 'mixed-120.html', 'assets/mixed-120.mjs', 'assets/mixed-recall.mjs'):
                res = p.request.get(base + path)
                assert res.ok and res.body().decode().replace('\r\n','\n') == (Path('site') / path).read_text(encoding='utf8'), path
        p.goto(base + '#practice')
        p.locator('a[href="mixed-120.html"]').click()
        expect(p).to_have_url(base + 'mixed-120.html', timeout=30000)
        expect(p.locator('#start')).to_be_visible(timeout=30000)
        p.wait_for_function("!document.querySelector('#start').disabled || document.querySelector('#notice').textContent")
        assert not p.locator('#notice').inner_text(), p.locator('#notice').inner_text()
        p.evaluate("localStorage.setItem('oddments.mpje.retake.mock-a.v1','unchanged')")
        p.click('#start')
        for n, (qid, _, target) in enumerate(manifest):
            if n % 30 == 0:
                print('Checking item', n + 1, flush=True)
            q = bank[qid]
            if n == 1:
                url = p.url
                expect(p.locator('#oddments-tools')).to_have_count(1)
                p.locator('#om-tools-toggle').press('Enter')
                expect(p.locator('#om-study')).to_have_attribute('href', base + '#learn')
                p.locator('#om-tools-toggle').press('Escape')
                expect(p.locator('#om-study')).to_be_hidden()
                assert p.url == url
            if n == 4:
                p.reload()
            expect(p.locator('#position')).to_have_text(f'Question {n+1} of 120')
            assert p.locator('#stem').text_content() == q['stem']
            assert not p.locator('#review details').count()
            if n % 10 == 0:
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            selected = q['correct_choice_ids'] if n else [next(o['id'] for o in q['choices'] if o['id'] not in q['correct_choice_ids'])]
            for choice in selected:
                p.check(f'#choices input[value="{choice}"]')
            p.check('[value="unsure"]' if n == 1 else '[value="sure"]')
            p.click('#submit')
        expect(p.locator('#score')).to_have_text('119 / 120 correct')
        p.reload()
        expect(p.locator('#score')).to_have_text('119 / 120 correct')
        assert p.evaluate("localStorage.getItem('oddments.mpje.retake.mock-a.v1')") == 'unchanged'
        assert p.locator('#review details a:first-of-type').evaluate_all('(a)=>a.map(x=>x.getAttribute("href"))') == [x[2] for x in manifest]
        # Review-only study paths must not alter the primary manifest or scoring.
        extra = p.locator('#review details').evaluate_all("""rows => rows.map(row =>
            [...row.querySelectorAll('a[href^="learn/"]')].slice(1).map(a=>a.getAttribute('href')))""")
        links = {q: urls for (q, _, _), urls in zip(manifest, extra) if urls}
        assert len(links) == 11 and sum(map(len, links.values())) == 13
        assert links['MA-Q-0024'] == ['learn/C03.02.html#supply']
        assert links['MA-Q-0120'] == ['learn/C04.03.html#six', 'learn/C04.03.html#certified']
        for urls in links.values():
            for url in urls:
                page, anchor = url.split('#')
                assert f'id="{anchor}"' in (Path('site') / page).read_text(encoding='utf8'), url
        print('PASS 13 extra review links for 11 cases')
        expect(p.locator('#review button[aria-expanded=false]')).to_have_count(33)
        trial = p.locator('#review details:has(#feedback-MA-Q-0061)')
        trial.locator('summary').click()
        expect(trial.locator('div')).to_be_hidden()
        trial.locator('button').press('Enter')
        expect(trial.locator('div')).to_contain_text('Correct')
        trial.locator('button').click()
        expect(trial.locator('div')).to_be_hidden()
        trial.locator('summary').click()
        p.check('#priority')
        expect(p.locator('#review details:visible')).to_have_count(2)
        p.locator('#review summary').first.click()
        p.locator('#review a').first.click()
        expect(p).to_have_url(base + manifest[0][2])
        print('PASS', base, '120 answers, exact scoring, resume, review, existing storage, lesson links')
        t = browser.new_page()
        t.clock.install()
        t.goto(base + 'mixed-120.html')
        t.click('#start')
        t.clock.fast_forward(9001000)
        expect(t.locator('#score')).to_have_text('0 / 120 correct')
        expect(t.locator('#summary')).to_contain_text('timeout')
        bad = browser.new_page()
        broken = read('verified-law/delivery-holds.json')
        broken['holds'][0]['question_id'] = manifest[0][0]
        broken['holds'][0]['question_content_hash'] = manifest[0][1]
        bad.route('**/delivery-holds.json', lambda route: route.fulfill(json=broken))
        bad.goto(base + 'mixed-120.html')
        expect(bad.locator('#notice')).not_to_be_empty(timeout=20000)
        expect(bad.locator('#start')).to_be_disabled()
        denied = browser.new_page()
        denied.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
        denied.goto(base + 'mixed-120.html')
        denied.click('#start')
        expect(denied.locator('#notice')).to_contain_text('Storage unavailable')
        denied.on('dialog', lambda dialog: dialog.accept())
        denied.click('#end')
        expect(denied.locator('#summary')).to_contain_text('early')
        print('PASS timeout, hold rejection, storage denied, early finish')
        browser.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--public', action='store_true')
    verify(parser.parse_args().public)
