"""Verify the two-pass practice guide with a fresh browser and the current rendered bank."""
import sys
from v11_pairs import pairs

from playwright.sync_api import expect, sync_playwright

from check_v11_submission import expected_rows
from verify_v11_rounds import site_url


def verify(base):
    bank = expected_rows()
    entries = [case for _, _, _, links, _ in pairs() for case in links]
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width':390, 'height':844})
        page.goto(base + '#practice')
        page.locator('#practice a[href="paired-practice.html"]').click()
        expect(page.locator('#pairs a')).to_have_count(40)
        expect(page.locator('#pairs details')).to_have_count(20)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert page.locator('#pairs a').evaluate_all('xs => xs.map(a => a.getAttribute("href"))') == [
            item[0] for item in entries]
        for path, uid, key, size, kind in entries:
            answer, lesson, _, _ = bank[uid][key]
            assert kind == ('SATA' if len(answer) > 1 else 'single')
            response = page.goto(base + path)
            assert response is None or response.ok, path
            card = page.locator('#' + key)
            expect(card).to_be_in_viewport()
            # Skip the return animation only after checking deep links at default motion.
            page.emulate_media(reduced_motion='reduce')
            expect(card.locator('fieldset input')).to_have_count(size)
            expect(card.locator('details')).to_be_hidden()
            for letter in answer:
                card.locator(f'input[value="{letter}"]').check()
            card.locator('.submit-answer').click()
            expect(card.locator('.selection-result')).to_have_attribute('data-match', 'true')
            card.locator('details a').first.click()
            expect(page.locator('section#' + lesson)).to_be_in_viewport()
            page.emulate_media(reduced_motion='no-preference')
        browser.close()
    print('PASS 40 unique direct links, option counts, submissions and lesson returns across 15 topics', base)


if __name__ == '__main__':
    with site_url('--public' in sys.argv) as url:
        verify(url)
