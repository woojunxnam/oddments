"""Verify study-only cases and navigation using fresh synthetic browser profiles."""
import csv
import sys
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, expect
import open_extras  # noqa: F401
from ma_readers import read, orders, reviewed_book
from v12_core import render
from verify_v11_rounds import site_url


def check(base, public):
    pages = {'ma-orders.html':orders(), **{f'ma-{code}.html':render(code) for code in ('105','247')}}
    held = {r['requirementId']:r['ruleHash'] for r in csv.DictReader(
        Path('docs/retake-v11/legal-dispositions.csv').read_text(encoding='utf-8-sig').splitlines())
        if r['currentLegalStatus']=='HOLD'}
    for report in ('v13-hold-review','v13-03-holds','v13-04-holds'):
        for item in read(report)['items']:
            assert held[item['id']] == item['ruleHash'] and item['verdict']=='HOLD'
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        p = browser.new_page(reduced_motion='reduce')
        errors = []
        p.on('pageerror',lambda err: errors.append(str(err)))
        p.set_default_timeout(10000)
        if public:
            for asset in [*pages, 'assets/ma-reader.mjs','assets/ma-reader.css']:
                response = p.request.get(base+asset)
                assert response.ok and response.body().decode().replace('\r\n','\n') == Path('site',asset).read_text(encoding='utf8'),asset
        p.goto(base+'#practice')
        p.evaluate("localStorage.setItem('oddments.mpje.mixed120.20261215.v1','unchanged')")
        for path,html in pages.items():
            assert Path('site',path).read_text(encoding='utf8') == html
            doc = BeautifulSoup(html,'html.parser')
            identifiers = [el['id'] for el in doc.select('[id]')]
            assert len(identifiers) == len(set(identifiers)), path
            if path != 'ma-orders.html':
                counts = (233,28,4) if path == 'ma-247.html' else (73,13,1)
                for css,n in zip(('.inline-lesson','.inline-core','.pending-source'),counts):
                    assert len(doc.select(css)) == n
                    for note in doc.select(css):
                        assert note.summary and note.find_next_sibling('a') and not note.has_attr('open')
                        assert note.p and note.p.get_text(strip=True)
                        if css == '.pending-source':
                            assert 'Source review pending' in note.summary.text and not note.select('mark,form')
            for a in doc.select('a[href]'):
                target,sep,anchor = a['href'].partition('#')
                if sep and not target.startswith(('https:', './')):
                    payload = Path('site',target).read_text(encoding='utf8') if target else html
                    assert f'id="{anchor}"' in payload, a
            p.goto(base+'#practice')
            p.locator(f'a[href="{path}"]:visible,a[href="{path}#challenge"]:visible').first.click()
            p.wait_for_url(base+path+'*')
            if path != 'ma-orders.html':
                p.locator('a[href="#compare"]').first.click()
                expect(p.locator('#compare tbody tr')).to_have_count(6)
                for row in read('comparison'):
                    expect(p.locator('#compare')).to_contain_text(row['decision'])
                p.locator('#contents a[href$="#usp"]').click()
                p.wait_for_url(base+'ma-247.html#usp')
                expect(p.locator('#usp tbody tr')).to_have_count(5)
                for row in read('sterile-practice')['rows']:
                    expect(p.locator('#usp')).to_contain_text(row['ask'])
                p.locator('#usp a[href="#sata-30"]').click()
                expect(p.locator('form:target')).to_have_id('sata-30')
                p.goto(base+path)
            cards = p.locator('form.drill')
            expected = read('replacement-candidates')['items'] if path=='ma-orders.html' else reviewed_book(path[3:6])['cases']
            expect(cards).to_have_count(len(expected))
            for width in (390,768,1440):
                p.set_viewport_size(dict(width=width,height=840))
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            p.set_viewport_size(dict(width=390,height=844))
            for i,q in enumerate(expected):
                card = cards.nth(i)
                key = q.get('key') or ''.join(q['correct_choice_ids'])
                btn = card.locator('[type=submit]')
                expect(btn).to_be_disabled()
                expect(card.locator('details')).to_be_hidden()
                card.locator('input').first.check()
                btn.click()
                expect(card.locator('mark').first).to_be_visible()
                expect(p.locator('.missed a')).to_have_count(1)
                if i == 0:
                    p.reload()
                    expect(p.locator('.missed a')).to_have_count(1)
                    p.locator('.missed a').click()
                else:
                    card.locator('[type=reset]').click()
                for label in key:
                    card.locator(f'input[value="{label}"]').check()
                btn.press('Enter')
                expect(card.locator('[role=status]')).to_have_text('Exact match')
                expect(card.locator('details li')).to_have_count(8 if len(key)>1 else 5)
                expect(p.locator('.missed a')).to_have_count(0)
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert p.evaluate("localStorage.getItem('oddments.mpje.mixed120.20261215.v1')") == 'unchanged'
            plain = browser.new_page(java_script_enabled=False)
            plain.set_viewport_size(dict(width=390,height=844))
            plain.goto(base+path)
            if path != 'ma-orders.html':
                before = plain.url
                plain.locator('details:has(> ul .inline-lesson) > summary').first.click()
                for selector in ('.inline-lesson','.inline-core'):
                    note = plain.locator(selector).first
                    toggle = note.locator(':scope > summary')
                    toggle.press('Enter')
                    expect(note.locator('p').first).to_be_visible()
                    assert plain.url == before
                    toggle.press('Space')
                    expect(note.locator('p').first).to_be_hidden()
            plain.locator('.drill summary').first.click()
            expect(plain.locator('.drill li').first).to_be_visible()
            plain.close()
            print('PASS',path,len(expected),'keys, missed, reload, retry, note links, responsive width, no JS',flush=True)
        assert not errors,errors
        browser.close()


if __name__ == '__main__':
    public = '--public' in sys.argv
    with site_url(public) as base:
        check(base,public)
