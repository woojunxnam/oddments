"""Exercise the new unscored cases in context and confirm shared retry history."""
import hashlib
import json
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright
import open_extras  # noqa: F401

from verify_v11_rounds import site_url
from v11_adjudication import digest


def verify(base):
    root = Path('docs/retake-v11')
    meta = json.loads((root/'progress.json').read_text(encoding='utf8'))['focusPractice']
    packet = json.loads((root/meta['source']).read_text(encoding='utf8'))
    assert digest(packet) == meta['digest']
    assert packet['examDate'] == 'HOLD' and packet['mock'] == packet['scoring'] == 'EXCLUDED'
    data = json.loads(Path('site/assets/decision-drills.json').read_text(encoding='utf8'))
    target = {item['q']:item for item in packet['items']}
    assert len(target) == meta['items'] == 27 and len(packet['lessons']) == meta['lessons'] == 12
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        context = browser.new_context(viewport={'width':360, 'height':780}, reduced_motion='reduce')
        page = context.new_page()
        static = browser.new_page(java_script_enabled=False, viewport={'width':320, 'height':720})
        errors = []
        page.on('pageerror', lambda e: errors.append(e))
        previous = ''
        for row in packet['lessons']:
            uid, anchor = row['unit'], row['anchor']
            if uid != previous:
                for tab in (page, static):
                    response = tab.goto(base+'learn/'+uid+'.html')
                    assert response.ok
                previous = uid
            selector = '#' + anchor + ' .worked-decision'
            for tab in (page, static):
                block = tab.locator(selector)
                # Worked examples now sit under the full rule.
                tab.locator('#' + anchor + ' > .rule-text > summary').press('Enter')
                expect(block.locator('h3')).to_have_text(row['heading'])
                expect(block.locator('tr')).to_have_count(len(row['rows']))
                assert block.get_attribute('data-example') == hashlib.sha256(
                    json.dumps(row, sort_keys=True).encode()).hexdigest()[:16]
                expect(block.locator('details p')).to_be_hidden()
                block.locator('summary').press('Enter')
                expect(block.locator('details p')).to_have_text(row['response'])
                assert tab.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (uid, anchor)
            inline = page.locator(selector+' [data-section-practice]')
            group = [i for i in data[uid][anchor]['items'] if i['kind'] == 'Practice decisions']
            assert len(group) == len(row['refs'])
            inline.get_by_text(f'Practice this rule ({len(group)})', exact=True).press('Enter')
            for idx in range(len(group)):
                item = target.pop(inline.locator('.drill-question').inner_text())
                assert (uid,anchor) == (item['unit'],item['anchor'])
                expect(inline.locator('.trap-feedback')).to_have_count(0)
                inline.get_by_text(item['no'],exact=True).press('Enter')
                expect(inline.locator('.trap-feedback')).to_contain_text(item['why'])
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
                inline.get_by_text('Missed',exact=True).click()
            count = len(group)
            unit = page.locator('#decision-practice')
            unit.get_by_text(f'Missed or unsure ({count})',exact=True).click()
            for idx in range(count):
                q = unit.locator('.drill-question').inner_text()
                item = next(i for i in group if i['q']==q)
                unit.get_by_text(item['yes'],exact=True).click()
                unit.get_by_text('Got it',exact=True).click()
            expect(inline.get_by_text('Missed or unsure (0)')).to_be_disabled()
        assert not target and not errors, (target, errors)
        print('PASS 12 worked examples, no-script and mobile, 27 inline attempts and unit retries')
        browser.close()


if __name__ == '__main__':
    with site_url('--public' in sys.argv) as url:
        verify(url)
