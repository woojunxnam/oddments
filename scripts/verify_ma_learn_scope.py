"""Check the actual MA Learn controls, including narrow screens and keyboard use."""
from playwright.sync_api import sync_playwright
import open_extras  # noqa: F401
from verify_v11_rounds import site_url
import argparse


def verify(public):
    with site_url(public) as base, sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width in (375, 1280):
            page = browser.new_page(viewport={'width': width, 'height': 800}, reduced_motion='reduce')
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.goto(base+'#learn', wait_until='domcontentloaded')
            root = page.locator('.scope-review')
            root.wait_for(state='visible',timeout=12000)
            assert root.locator('.scope-decision').count() == 68
            assert root.locator('[id^="case-"]').count() == 15
            controls = root.locator(':scope > details > summary')
            assert controls.count() == 3
            for i in range(3):
                summary = controls.nth(i)
                summary.focus()
                summary.press('Enter')
                inner = root.locator(':scope > details').nth(i).locator(':scope > details > summary').first
                inner.wait_for(state='visible')
                inner.click()
                if i != 1:
                    sub = root.locator(':scope > details').nth(i).locator('details[open] details > summary').first
                    sub.click()
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), width
                summary.press('Space')
                assert not inner.is_visible()
            controls.last.click()
            root.locator('summary').filter(has_text='Patient care (').first.click()
            item = root.locator('.scope-decision').filter(has_text='Who must be present for a vaccine?')
            item.locator('summary').click()
            item.locator('a[href$="#supervision"]').click()
            page.wait_for_url('**/learn/C05.03.html#supervision')
            assert 'HOLD' in page.locator('#supervision').inner_text()
            assert not errors, errors
            print('PASS', base, width, 'disclosures, limits and lesson navigation')
            page.close()
        browser.close()


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--public', action='store_true')
    verify(cli.parse_args().public)
