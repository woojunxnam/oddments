#!/usr/bin/env python3
"""Browser QA for EFGH mixed retention exams, without writing any source history."""
from __future__ import annotations
import argparse
import json
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright, expect

KEY = "mpje-side-notes-ch30-efgh-mix-mock120-v1"
MARKER = "mpje-side-notes-ch30-efgh-mix-review-markers-v1"
SOURCES = ["mpje-side-notes-ch30-form-" + f.lower() + "-mock120-v1" for f in "EFGH"]
OTHER = ["mpje-side-notes-ch30-mock120-v1", "mpje-side-notes-ch30-question-progress-v1", "mpje-side-notes-ch30-mixed-mock120-v1", "mpje-side-notes-ch30-form-g-review-markers-v1", "mpje-side-notes-ch30-form-h-review-markers-v1"]

def verify(base_url: str) -> None:
    root = urljoin(base_url.rstrip("/") + "/", "mpje-side-notes/exam-simulation-30/")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        for width in (390, 1280):
            context = browser.new_context(viewport={"width": width, "height": 850}, accept_downloads=True)
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("dialog", lambda d: d.accept())
            page.goto(root + "index.html", wait_until="domcontentloaded")
            for n in range(1, 5):
                expect(page.locator(f'a[href="mock-120-efgh.html?form=EFGH{n}"]')).to_have_count(1)
            page.goto(root + "mock-120-efgh.html?form=EFGH1", wait_until="domcontentloaded")
            expect(page.locator("#mock-error")).to_be_hidden()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            data = page.evaluate("""() => ({
              bank:['E','F','G','H'].flatMap(f=>window['MPJE_CH30_FORM_'+f+'_QUESTIONS']),
              manifest:window.MPJE_CH30_EFGH_MIX_MOCK})""")
            m = data["manifest"]
            q = {item["id"]: item for item in data["bank"]}
            assert len(q) == 480
            assert m["bankSignature"] == "eb00f246" and m["orderSignature"] == "22ccd5cd" and m["minutes"] == 150
            orders = m["forms"]
            assert len({qid for ids in orders.values() for qid in ids}) == 480
            for n in range(1, 5):
                expect(page.locator(f"#mock-open-efgh{n}")).to_be_enabled()
            # Synthetic source history: submitted current (even active) and prior
            # attempt, plus an unsubmitted draft that must not count as exposure.
            recorded = set()
            drafts = set()
            fixtures = {}
            for f, key in zip("EFGH", SOURCES):
                ids = [qid for qid in orders["EFGH1"] if qid.startswith(f)]
                recorded.update(ids[:2])
                drafts.add(ids[2])
                fixtures[key] = json.dumps({"version": 1, "current": {f: {
                    "form": f, "status": "active", "submitted": {ids[0]: q[ids[0]]["correct"]},
                    "draft": {ids[2]: q[ids[2]]["correct"]}}},
                    "history": [{"form": f, "status": "completed", "submitted": {ids[1]: q[ids[1]]["correct"]}}]})
            fixtures.update({key: "PRESERVE" for key in OTHER})
            page.evaluate("(data)=>Object.entries(data).forEach(([k,v])=>localStorage.setItem(k,v))", fixtures)
            def saved():
                return page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))", KEY)
            def start(n):
                page.locator(f"#mock-open-efgh{n}").click()
                expect(page.locator("#mock-running")).to_be_visible()
                expect(page.locator("#mock-completed")).to_be_hidden()
                expect(page.locator("#mock-running-name")).to_contain_text(f"EFGH Mix #{n}")
                expect(page.locator("#mock-position")).to_have_text("Question 1 of 120")
                for other in range(1, 5):
                    if other != n:
                        expect(page.locator(f"#mock-open-efgh{other}")).to_be_disabled()
            def submit(answers):
                for answer in answers:
                    page.locator('#mock-question input[value="' + answer + '"]').check()
                page.locator("#mock-next").click()
            def expire(n):
                page.evaluate("""([key,form])=>{
                    const x=JSON.parse(localStorage.getItem(key));
                    x.current[form].deadlineAt=Date.now()-1000;
                    localStorage.setItem(key,JSON.stringify(x));
                }""", [KEY, f"EFGH{n}"])
                page.reload(wait_until="domcontentloaded")
                expect(page.locator("#mock-completed")).to_be_visible()
                assert saved()["current"][f"EFGH{n}"]["finishReason"] == "time-expired"
            start(1)
            s = saved()["current"]["EFGH1"]
            assert {qid for qid, seen in s["exposureAtStart"].items() if seen} == recorded
            assert all(not s["exposureAtStart"][qid] for qid in drafts)
            assert s["orderSignature"] == m["orderSignature"]
            deadline = s["deadlineAt"]
            page.locator("#mock-next").click()
            expect(page.locator("#mock-running-note")).to_contain_text("does not allow skipping")
            first = q[orders["EFGH1"][0]]
            for a in first["correct"]:
                page.locator('#mock-question input[value="' + a + '"]').check()
            page.locator("#mock-confidence").select_option("unsure")
            page.reload(wait_until="domcontentloaded")
            expect(page.locator("#mock-confidence")).to_have_value("unsure")
            assert saved()["current"]["EFGH1"]["deadlineAt"] == deadline
            assert sorted(page.locator("#mock-question input:checked").evaluate_all("els=>els.map(e=>e.value)")) == sorted(first["correct"])
            page.locator("#mock-next").click()
            for qid in orders["EFGH1"][1:]:
                submit(q[qid]["correct"])
            expect(page.locator("#mock-completed")).to_be_visible()
            expect(page.locator("#mock-score")).to_contain_text("120/120")
            expect(page.locator("#mock-competency-results progress")).to_have_count(22)
            expect(page.locator("#mock-source-results progress")).to_have_count(4)
            expect(page.locator("#mock-readiness")).to_contain_text("not independent readiness evidence")
            expect(page.locator("#mock-review-picker option")).to_have_count(120)
            expect(page.locator("#mock-review .exam-reference a").first).to_have_attribute("href", first["url"])
            with page.expect_download() as dl:
                page.locator("#mock-download").click()
            exported = json.loads(dl.value.path().read_text())
            assert exported["stats"]["correct"] == 120
            assert exported["stats"]["seen"]["total"] == 8
            assert exported["stats"]["unseen"]["total"] == 112
            assert exported["stats"]["independentReadinessEvidence"] is False
            assert all(v["correct"] == 30 for v in exported["stats"]["sourceResults"].values())
            assert exported["sourceSignatures"] == m["sourceSignatures"]
            # Wrong SBA + incomplete SATA, expiry, missed review and markers.
            start(2)
            assert not any(saved()["current"]["EFGH2"]["exposureAtStart"].values())
            bad = set()
            correct = 0
            submitted = 0
            for qid in orders["EFGH2"]:
                item = q[qid]
                kind = item["kind"]
                if kind == "single" and kind not in bad:
                    chosen = [next(a for a in "ABCDE" if a not in item["correct"])]
                    bad.add(kind)
                elif kind == "multi" and kind not in bad and len(item["correct"]) > 1:
                    chosen = item["correct"][:1]
                    bad.add(kind)
                else:
                    chosen = item["correct"]
                    correct += 1
                submit(chosen)
                submitted += 1
                if bad == {"single", "multi"}:
                    break
            assert bad == {"single", "multi"}
            expire(2)
            expect(page.locator("#mock-score")).to_contain_text(f"{correct}/120")
            page.locator("#review-hub-filter").select_option("incorrect")
            expect(page.locator("#review-hub-list button")).to_have_count(2)
            page.locator("#review-hub-list button").first.click()
            page.locator("#review-hub-mark").click()
            assert page.evaluate("(key)=>localStorage.getItem(key)!==null", MARKER)
            page.locator("#review-hub-filter").select_option("unanswered")
            expect(page.locator("#review-hub-list button")).to_have_count(120 - submitted)
            # Exercise both remaining mixes and confirm each manifest order is used.
            for n in (3, 4):
                start(n)
                form = f"EFGH{n}"
                assert not any(saved()["current"][form]["exposureAtStart"].values())
                first = q[orders[form][0]]
                expect(page.locator("#mock-question .exam-stem")).to_have_text(first["stem"].replace("**", ""))
                submit(first["correct"])
                page.locator("#mock-finish-early").click()
                expect(page.locator("#mock-score")).to_contain_text("1/120")
                assert saved()["current"][form]["finishReason"] == "early"
            page.locator("#mock-open-efgh1").click()
            page.locator("#mock-retake").click()
            assert all(saved()["current"]["EFGH1"]["exposureAtStart"].values())
            assert len(saved()["history"]) == 1
            expire(1)
            expect(page.locator("#mock-score")).to_contain_text("0/120")
            page.locator("#mock-history button").click()
            expect(page.locator("#mock-score")).to_contain_text("120/120")
            page.locator("#mock-latest-attempt").click()
            expect(page.locator("#mock-score")).to_contain_text("0/120")
            assert page.evaluate("(data)=>Object.entries(data).every(([k,v])=>localStorage.getItem(k)===v)", fixtures)
            # A changed question order or source bank cannot regrade saved answers.
            snapshot = page.evaluate("(k)=>localStorage.getItem(k)", KEY)
            def change_order(route):
                response = route.fetch()
                route.fulfill(response=response, body=response.text()+"\nwindow.MPJE_CH30_EFGH_MIX_MOCK.forms.EFGH1.reverse();")
            page.route("**/efgh-mix-manifest.js", change_order)
            page.reload(wait_until="domcontentloaded")
            expect(page.locator("#mock-error")).to_contain_text("order differs")
            expect(page.locator("#mock-open-efgh1")).to_be_disabled()
            assert page.evaluate("(k)=>localStorage.getItem(k)", KEY) == snapshot
            page.unroute("**/efgh-mix-manifest.js")
            def change_source(route):
                response=route.fetch()
                route.fulfill(response=response, body=response.text()+"\nwindow.MPJE_CH30_FORM_H_QUESTIONS[0].stem += ' CHANGED';")
            page.route("**/form-h-questions.js", change_source)
            page.reload(wait_until="domcontentloaded")
            expect(page.locator("#mock-error")).to_contain_text("Source H changed")
            assert page.evaluate("(k)=>localStorage.getItem(k)", KEY) == snapshot
            assert not errors, f"{width}px: {errors}"
            context.close()
        browser.close()
    print("PASS: four EFGH mixes, mobile/desktop, scoring, history, source exposure, expiry, focused review, storage isolation, and revision blocking.")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base-url",required=True)
    verify(p.parse_args().base_url)
