"""Read-only visual regression smoke checks for the deployed blue study theme."""
import argparse
import json
import re
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def rgb(value):
    parts = [float(x) for x in re.findall(r"[0-9.]+", value)]
    if len(parts) < 3:
        raise AssertionError(f"Unsupported color: {value}")
    return parts[:3]

def luminance(value):
    x = [p / 255 for p in value]
    x = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in x]
    return sum(p * w for p, w in zip(x, (0.2126, 0.7152, 0.0722)))

def contrast(a, b):
    high, low = sorted((luminance(rgb(a)), luminance(rgb(b))), reverse=True)
    return (high + .05) / (low + .05)

def style(page, selector, prop):
    return page.locator(selector).first.evaluate("(e, p) => getComputedStyle(e)[p]", prop)

def blue(value):
    r, g, b = rgb(value)
    assert b > g > r, f"Expected a blue theme, observed {value}"

def verify(base, output):
    base = base.rstrip("/") + "/"
    output.mkdir(parents=True, exist_ok=True)
    reports, errors = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, color_scheme="light")
        page = ctx.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        def visit(path, ready):
            page.goto(base + path, wait_until="domcontentloaded")
            expect(page.locator(ready).first).to_be_visible(timeout=20000)
            expect(page.locator("#oddments-tools")).to_be_attached()
        def capture(label, widths=(320, 390, 768, 1440)):
            for w in widths:
                page.set_viewport_size({"width": w, "height": 900})
                page.evaluate("document.fonts.ready")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (label, w)
                if w in (390, 1440):
                    page.screenshot(path=str(output / f"{label}-{w}.png"))
                reports.append({"surface": label, "width": w, "overflow": False})
        visit("", "#home-heading")
        assert "gradient" in style(page, ".hero", "backgroundImage")
        # The hero uses a gradient, so verify the named base token separately.
        palette = page.locator("html").evaluate("""e => {
          const s=getComputedStyle(e); return Object.fromEntries(
          ['--om-primary','--om-navy','--om-ink','--om-surface','--om-canvas','--om-muted','--om-soft'].map(k=>[k,s.getPropertyValue(k).trim()]));
        }""")
        assert palette["--om-primary"].lower() == "#1759aa", palette
        capture("hub-home")
        page.locator('[data-tab="learn"]').click()
        expect(page.locator("#learn-heading")).to_be_visible()
        page.locator("#topic-search").fill("예방접종")
        expect(page.locator("#topic-count")).to_have_text("1 topic")
        page.locator("#topic-search").fill("")
        capture("hub-learn")
        page.locator('[data-tab="practice"]').click()
        expect(page.locator(".form-card")).to_have_count(8)
        capture("hub-practice")
        visit("notes/", ".hero")
        blue(style(page, ".brand-mark", "backgroundColor"))
        capture("notes-home")
        visit("notes/#refresh", "#rf-shell")
        capture("flashcards")
        visit("mpje-side-notes/cii-core/", "main h1")
        blue(style(page, "header", "backgroundColor"))
        capture("english-guide")
        visit("mpje-side-notes/drug-memorization/", "main h1")
        blue(style(page, "header", "backgroundColor"))
        capture("drug-lab")
        visit("mpje-side-notes/exam-simulation-30/mock-120-h.html?form=H", "main h1")
        blue(style(page, "header", "backgroundColor"))
        capture("mock-form-h")
        visit("legacy.html", "#study-guide-button")
        # Legacy scoring and question identifiers remain covered by existing suites.
        capture("legacy")
        visit("draft-practice/", "main")
        capture("draft")
        visit("practice-expansion/", "#reader")
        blue(style(page, ".top", "backgroundColor"))
        capture("practice-archive")
        # Explicit keyboard focus and existing dark-theme reader.
        visit("", "#home-heading")
        page.keyboard.press("Tab")
        page.locator('[data-tab="learn"]').focus()
        assert style(page, '[data-tab="learn"]', "outlineStyle") != "none"
        visit("notes/", ".hero")
        page.locator("#theme-button").click()
        if page.locator("html").get_attribute("data-theme") != "dark":
            page.locator("#theme-button").click()
        expect(page.locator("html")).to_have_attribute("data-theme", "dark")
        blue(style(page, ".brand-mark", "backgroundColor"))
        capture("notes-dark")
        # Check the actual computed link and text contrast in supported dark mode.
        ratio = contrast(style(page, "body", "color"), style(page, "body", "backgroundColor"))
        assert ratio >= 4.5, ratio
        reports.append({"surface":"notes-dark", "body_text_contrast":round(ratio,2)})
        assert not errors, errors
        browser.close()
    (output / "results.json").write_text(json.dumps({"checks":reports,"page_errors":errors},indent=2)+"\n")
    print(f"PASS: {len(reports)} blue-theme visual checks; no unexpected page errors")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    verify(args.base_url, args.output)
