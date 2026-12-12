#!/usr/bin/env python3
"""Exercise the Speed Run UI on an isolated HTTP server; never use real learner history."""
import functools
import http.server
import json
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SPEED = SITE / "retake" / "speed-run"
DATA = json.loads((SPEED / "catalog.json").read_text())
KEY = "oddments.mpje.speed-run.v1"

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def main():
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/retake/speed-run/"
    packet = next(s for s in DATA["sets"] if s["id"] == "ma247-9-09-10")
    by_stem = {q["stem"]: q for q in packet["questions"]}
    storage_key = packet["id"] + "@" + packet["revision"]
    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": 390, "height": 844})
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(url)
            expect(page.locator("#sets .sr-card")).to_have_count(len(DATA["sets"]))
            card = page.locator("#sets .sr-card").filter(has=page.get_by_role("heading", name=packet["title"], exact=True))
            expect(card).to_have_count(1)
            for width in (320, 390, 768):
                page.set_viewport_size({"width": width, "height": 844})
                overflow = page.evaluate("""() => ({actual: document.documentElement.scrollWidth, viewport: window.innerWidth, offenders: Array.from(document.querySelectorAll('main *')).filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.right > window.innerWidth + 1; }).slice(0, 12).map(el => ({tag:el.tagName, id:el.id, className:String(el.className), text:(el.textContent || '').slice(0,100)}))})""")
                assert overflow["actual"] <= overflow["viewport"] + 1, f"Catalog horizontal overflow: {overflow}"
            page.set_viewport_size({"width": 390, "height": 844})
            page.locator("#chapter-filter").select_option(packet["chapter"])
            expect(page.locator("#sets .sr-card")).to_have_count(sum(s["chapter"] == packet["chapter"] for s in DATA["sets"]))
            page.locator("#chapter-filter").select_option("")
            page.locator("#topic-search").fill("Emergency kits")
            expect(card).to_have_count(1)
            card.get_by_role("button", name="Study Notes", exact=True).click()
            expect(page.locator("#note")).to_be_visible()
            expect(page.locator("#note-title")).to_have_text(DATA["studyNotes"][packet["id"]]["title"])
            expect(page.locator("#note-content a").first).to_have_attribute("href", DATA["sources"][DATA["studyNotes"][packet["id"]]["rules"][0]["source"]]["url"])
            expect(page.get_by_role("link", name="Direct link to this note")).to_have_attribute("href", "?note=" + packet["id"])
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Study note mobile overflow"
            page.get_by_role("link", name="Direct link to this note").click()
            expect(page.locator("#note")).to_be_visible()
            expect(page.locator("#note-title")).to_have_text(DATA["studyNotes"][packet["id"]]["title"])
            page.locator("#note-back").click()
            expect(page.locator("#catalog")).to_be_visible()
            assert page.evaluate("!new URLSearchParams(location.search).has('note')"), "Returning to topics must clear the deep-note URL"
            page.locator("#topic-search").fill("")
            expect(page.locator("#sets .sr-card")).to_have_count(len(DATA["sets"]))
            revised = next(s for s in DATA["sets"] if s.get("previousRevisions"))
            old_key = revised["id"] + "@" + revised["previousRevisions"][0]
            legacy = {"schema":1,"sets":{old_key:{"firstFull":{"right":17}}},"exams":{}}
            page.evaluate("(value) => localStorage.setItem('oddments.mpje.speed-run.v1', JSON.stringify(value))", legacy)
            page.reload()
            expect(page.locator("#catalog")).to_be_visible()
            expect(page.locator("#sets .sr-card")).to_have_count(len(DATA["sets"]))
            assert page.evaluate("(key) => JSON.parse(localStorage.getItem('oddments.mpje.speed-run.v1')).sets[key].firstFull.right", old_key) == 17
            old_card = page.locator("#sets .sr-card").filter(has=page.get_by_role("heading", name=revised["title"], exact=True))
            expect(old_card).to_contain_text("Earlier revision retained")
            expect(old_card).to_contain_text("learning first 17/20")
            expect(old_card).to_contain_text("Learning not yet attempted")
            def select(question, choices):
                expect(page.locator("#stem")).to_have_text(question["stem"])
                for choice in choices:
                    page.locator(f'#options input[value="{choice}"]').check()
                page.locator('#confidence input[value="sure"]').check()
            def current():
                return by_stem[page.locator("#stem").inner_text()]
            def read_state():
                return json.loads(page.evaluate("(key) => localStorage.getItem(key)", KEY))
            card.get_by_role("button", name="Speed Run · 10 min target", exact=True).click()
            sata_error = None
            for _ in range(20):
                q = current()
                correct = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
                choices = correct
                if isinstance(q["answer"], list) and sata_error is None:
                    sata_error = q["id"]
                    choices = correct[:-1]
                select(q, choices)
                page.locator("#check").click()
                expect(page.locator("#feedback")).to_be_visible()
                expect(page.locator("#feedback strong").first).to_have_text("Incorrect" if q["id"] == sata_error else "Correct")
                source = DATA["sources"][q.get("source", packet["source"])]
                expect(page.locator("#feedback a")).to_have_attribute("href", source["url"])
                expect(page.locator("#feedback summary")).to_have_text("Why each option is right or wrong")
                page.locator("#next").click()
            expect(page.locator("#result")).to_be_visible()
            assert sata_error is not None
            prior = read_state()["sets"][storage_key]
            assert prior["firstFull"]["right"] == 19
            assert prior["weak"] == [sata_error]
            page.locator("#retry").click()
            q = current()
            assert q["id"] == sata_error
            select(q, q["answer"])
            page.locator("#check").click()
            page.locator("#next").click()
            assert read_state()["sets"][storage_key]["firstFull"]["right"] == 19
            assert read_state()["sets"][storage_key]["weak"] == []
            learning = read_state()["sets"][storage_key]
            page.locator("#back").click()
            page.clock.install()
            card.get_by_role("button", name="Exam Mode · 25 min", exact=True).click()
            q = current()
            select(q, q["answer"] if isinstance(q["answer"], list) else [q["answer"]])
            page.locator("#check").click()
            expect(page.locator("#feedback")).to_be_hidden()
            expect(page.locator("#position")).to_have_text("2 / 20")
            page.clock.fast_forward(25 * 60 * 1000 + 1000)
            expect(page.locator("#result")).to_be_visible()
            expect(page.locator("#result-body")).to_contain_text("1/20 correct · 19 unanswered · timeout")
            expect(page.locator("#result-body > details")).to_have_count(20)
            state = read_state()
            assert state["sets"][storage_key] == learning
            assert state["exams"][storage_key]["first"]["right"] == 1
            page.reload()
            expect(card).to_contain_text("Exam first: 1/20")
            assert not errors, errors
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print("Speed Run browser: mobile catalog, exact-match SATA, feedback/source links, weak retry, first history, hidden exam feedback, timeout and reload passed")

if __name__ == "__main__":
    main()
