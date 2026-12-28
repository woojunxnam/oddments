"""Smoke-test the public or locally served study hub without touching real study data."""
import argparse
from playwright.sync_api import sync_playwright, expect
import open_extras  # noqa: F401
from urllib.parse import urljoin, urlparse, parse_qs

def verify(base):
    base = base.rstrip("/") + "/"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 390, "height": 844})
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(base, wait_until="domcontentloaded")
        expect(page.locator("#home-heading")).to_be_visible()
        expect(page.locator("#learn-heading")).to_be_hidden()
        page.locator('[data-tab="learn"]').click()
        expect(page.locator("#topic-count")).to_have_text("33 topics")
        page.locator("#topic-search").fill("예방접종")
        expect(page.locator("#topic-count")).to_have_text("1 topic")
        expect(page.locator('[data-topic]:visible')).to_have_count(1)
        page.locator("#topic-search").fill("no-match-xyz")
        expect(page.locator("#no-topics")).to_be_visible()
        page.locator("#topic-search").fill("")
        expect(page.locator("#topic-count")).to_have_text("33 topics")
        for tab in ("learn", "practice", "review", "archive", "home"):
            page.locator('[data-tab="' + tab + '"]').click()
            expect(page.locator("#" + tab + "-heading")).to_be_visible()
            for width in (320, 390, 768, 1440):
                page.set_viewport_size({"width": width, "height": 900})
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (tab, width)
        page.locator('[data-tab="practice"]').click()
        expect(page.locator(".form-card")).to_have_count(8)
        hrefs = page.locator(".form-card").evaluate_all("(links) => links.map(a => a.getAttribute('href'))")
        assert {parse_qs(urlparse(h).query)["form"][0] for h in hrefs} == set("ABCDEFGH")
        for href in hrefs:
            assert context.request.get(urljoin(base, href)).ok, href
        page.goto(base + "?view=legacy&seed=hub-check", wait_until="commit")
        page.wait_for_url("**/legacy.html?seed=hub-check")
        expect(page.locator("#study-guide-button")).to_be_visible()
        page.goto(base + "notes/#return", wait_until="domcontentloaded")
        page.wait_for_url("**/notes/#refresh")
        expect(page.locator("#rf-shell")).to_be_visible()
        expect(page.locator('a[href="#return"]')).to_have_count(0)
        assert not errors, errors
        browser.close()
        print("PASS: responsive hub, topic search, all A–H links, legacy route, retired route")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    verify(parser.parse_args().base_url)
