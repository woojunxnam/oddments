"""Run from repository root with Python, Beautiful Soup and Playwright Chromium."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from subprocess import check_output
from threading import Thread
from time import sleep
from urllib.request import urlopen

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

SETS = {"09": (22, 9), "11": (12, 2), "12": (19, 3), "14": (12, 3), "16": (15, 5), "17": (15, 5)}
SETS.update({"03": (2, 1), "10": (7, 2), "13": (10, 3), "19": (15, 7),
             "21": (5, 1), "22": (9, 3), "23": (4, 1), "24": (8, 2)})
SETS.update({"04": (8, 3), "05": (11, 10), "06": (12, 9), "28": (20, 8)})
SETS.update({"02": (8, 2), "07": (13, 10), "14": (14, 4), "24": (11, 3),
             "08": (4, 2), "15": (8, 4), "29": (17, 7)})
SETS.update({"01": (14, 7), "26": (13, 6), "20": (9, 4), "25": (18, 8)})
SETS.update({"02": (12, 3), "18": (10, 3), "21": (9, 2), "27": (12, 3),
             "28": (28, 10), "29": (28, 10)})
SETS.update({"08": (10, 4), "09": (31, 12)})
ROOT = Path(__file__).resolve().parents[3]
SITE = ROOT / "site"
PUBLIC = "https://woojunxnam.github.io/oddments/umpje/"


def git(*args):
    return check_output(["git", *args], cwd=ROOT)


def verify_public(sha):
    assert git("rev-parse", sha).decode().strip() == sha
    names = git("ls-tree", "-r", "--name-only", sha, "site/umpje").decode().splitlines()

    def compare(name):
        expected = git("show", sha + ":" + name)
        path = name.removeprefix("site/umpje/")
        for attempt in range(4):
            try:
                with urlopen(PUBLIC + path + "?rev=" + sha, timeout=30) as response:
                    actual = response.read()
                assert actual == expected, path
                return path, sha256(actual).hexdigest()
            except Exception:
                if attempt == 3:
                    raise
                sleep(5)

    with ThreadPoolExecutor(5) as pool:
        return dict(pool.map(compare, names))


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check(browser, base, chapter, size, count):
    url = base + f"chapter-{chapter}.html"
    page = browser.new_page(viewport={"width": size, "height": 840})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url + "#practice-set")
    page.set_default_timeout(5000)
    page.evaluate("""() => {
        localStorage.setItem("oddments.ma.test", "preserve");
        localStorage.setItem("oddments.umpje.review.UMPJE-RECALL-" +
          location.pathname.slice(-7, -5) + "-01@0", '{"Missed":true}');
    }""")
    page.reload()
    cards = page.locator(".case-ready")
    assert cards.count() == count
    assert page.locator(".decision-lesson").count() == SETS[chapter][1]
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert page.locator(".case-submit:disabled").count() == count
    assert page.locator(".case-ready details:last-of-type:visible").count() == 0
    assert page.locator(".case-ready fieldset").count() == count
    assert page.locator(".case-ready .case-result[role=status]").count() == count
    assert page.locator("#practice-set button").all_text_contents() == [
        f"All ({count})", "Missed (0)", "Unsure (0)"]
    for idx, card in enumerate(cards.all()):
        radios = card.get_by_role("radio")
        submit = card.locator(".case-submit")
        answer = card.locator("details:last-of-type")
        key = answer.locator("strong").first.text_content().split()[1][0]
        right = "ABC".index(key)
        wrong = (right + 1) % 3
        assert radios.count() == 3 and not answer.is_visible()
        if idx == 0:
            radios.nth(wrong).focus()
            page.keyboard.press("Space")
            submit.press("Enter")
        else:
            radios.nth(wrong).check()
            submit.click()
        assert answer.is_visible() and radios.first.is_disabled()
        assert "Review needed" in card.locator(".case-result").inner_text()
        assert page.locator(".case-ready details:last-of-type:visible").count() == idx + 1
        link = answer.locator('a[href^="#"]').first
        target = link.get_attribute("href")
        link.click()
        assert page.url.endswith(target) and page.locator(target).is_visible()
        page.locator(target + " .case-return").click()
        assert page.url.endswith("#" + card.get_attribute("id"))
        if idx == 0:
            continue  # Persist one miss through refresh.
        submit.click()
        assert not answer.is_visible() and submit.is_disabled()
        radios.nth(right).check()
        submit.click()
        assert "Matches" in card.locator(".case-result").inner_text()
    cards.last.locator(".case-unsure").click()
    page.reload()
    page.get_by_role("button", name="Unsure (1)", exact=True).click()
    assert page.locator(".case-ready:visible").count() == 1 and cards.last.is_visible()
    cards.last.locator(".case-unsure").click()
    page.get_by_role("button", name="Missed (1)", exact=True).click()
    assert page.locator(".case-ready:visible").count() == 1 and cards.first.is_visible()
    a = cards.first
    k = a.locator("details:last-of-type strong").first.text_content().split()[1][0]
    a.locator('input[value="' + k + '"]').check()
    a.locator(".case-submit").click()
    assert a.locator("details:last-of-type").is_visible()
    page.get_by_role("button", name="Missed (0)", exact=True).click()
    assert page.locator(".case-empty").is_visible()
    assert page.evaluate("""localStorage.getItem('oddments.ma.test') === 'preserve'
        && Object.keys(localStorage).some(k => k.endsWith('@0') &&
        JSON.parse(localStorage[k]).Missed)""")
    assert not errors, errors
    page.close()
    print(f"CH{chapter} {size}px {count} cases submitted, reviewed, retried, filtered")


def fallback(browser, base, chapter, count):
    url = base + f"chapter-{chapter}.html"
    page = browser.new_page(java_script_enabled=False)
    page.goto(url)
    answers = page.locator('#practice-set ~ section.recall:has(> ol) > details:last-of-type')
    assert answers.count() == count
    for detail in answers.all():
        detail.locator("summary").click()
        assert detail.locator("ol").is_visible()
    page.close()
    page = browser.new_page()
    page.add_init_script("""Object.defineProperty(window, 'localStorage',
      {get(){ throw new Error("storage denied"); }});""")
    page.goto(url + "#practice-set")
    assert "Storage unavailable" in page.locator("#practice-set").inner_text()
    page.locator(".case-unsure").first.click()
    page.get_by_role("button", name="Unsure (1)", exact=True).click()
    assert page.locator(".case-ready:visible").count() == 1
    page.locator(".case-ready:visible input").first.check()
    page.locator(".case-ready:visible .case-submit").click()
    assert page.locator(".case-ready:visible details:last-of-type").is_visible()
    page.close()


def appendix_check(browser, base):
    for size in (390, 1280):
        page = browser.new_page(java_script_enabled=False, viewport={"width": size, "height": 840})
        url = base + "appendix-a06.html#decision-index"
        page.goto(url)
        assert page.locator("#decision-index table").is_visible()
        assert page.locator("#usp-technical-research-hold[open]").count() == 0
        assert not page.locator("#sterile-bud").is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        links = page.locator('#decision-index a[href^="chapter-"]')
        assert links.count() >= 3
        for i in range(links.count()):
            href = links.nth(i).get_attribute("href")
            links.nth(i).click()
            page.wait_for_url(base + href)
            assert page.locator("#" + href.split("#")[1]).is_visible()
            page.goto(url)
        page.close()
        print(f"A06 {size}px source comparison links and technical disclosure checked")


def run(base):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        appendix_check(browser, base)
        for chapter in SETS:
            page = browser.new_page(viewport={"width": 390, "height": 840})
            page.set_default_timeout(8000)
            page.goto(base)
            link = page.locator(f'a.chapter-row[href="chapter-{chapter}.html"]')
            if not link.is_visible():
                link.locator("xpath=ancestor::details[1]/summary").click()
            link.click()
            page.locator('nav.study-route a[href="#practice-set"]').first.click()
            assert page.url.endswith(f"chapter-{chapter}.html#practice-set")
            assert page.locator(".case-submit").first.is_visible()
            nxt = "appendix-a01.html" if chapter=="29" else f"chapter-{int(chapter)+1:02}.html"
            page.locator(f'a[href="{nxt}"]').last.click()
            page.wait_for_url(base + nxt, wait_until="domcontentloaded")
            page.locator("h1").wait_for(state="visible")
            assert page.url == base + nxt and page.locator("h1").inner_text().strip()
            print(f"CH{chapter} next page loaded: {page.url}")
            page.close()
        for chapter in SETS:
            page = browser.new_page()
            page.goto(base + f"chapter-{chapter}.html")
            doc = BeautifulSoup(page.content(), "html.parser")
            ids = [t["id"] for t in doc.select("[id]")]
            assert len(set(ids)) == len(ids), chapter
            missing = [a["href"] for a in doc.select('a[href^="#"]') if a["href"][1:] not in ids]
            assert not missing, (chapter, missing)
            assert page.locator("mark.key").count() > 0
            button = page.locator("#highlight-toggle")
            button.click()
            assert page.locator("body.no-highlights").count() == 1
            button.click()
            assert button.get_attribute("aria-pressed") == "true"
            page.close()
        for chapter, (count, _) in SETS.items():
            fallback(browser, base, chapter, count)
            for size in (390, 1280):
                check(browser, base, chapter, size, count)
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--public", metavar="COMMIT_SHA")
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    if args.public:
        hashes = verify_public(args.public)
        run(PUBLIC)
        if args.manifest:
            args.manifest.write_text(json.dumps(
                {"sha": args.public, "base": PUBLIC, "sha256": hashes}, indent=2) + "\n",
                encoding="utf8")
        print("Public bytes verified", len(hashes), args.public)
    else:
        with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=SITE)) as server:
            Thread(target=server.serve_forever, daemon=True).start()
            try:
                run(f"http://127.0.0.1:{server.server_port}/umpje/")
            finally:
                server.shutdown()
    print("PASS. Unscored preview behavior only.")
