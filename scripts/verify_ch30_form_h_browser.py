#!/usr/bin/env python3
"""Regression test for isolated Form H (A–G and mixed histories remain untouched)."""
from __future__ import annotations

import argparse
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright


def verify(base_url: str) -> None:
    target = urljoin(base_url.rstrip("/") + "/", "mpje-side-notes/exam-simulation-30/")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        for width in (390, 1280):
            context = browser.new_context(viewport={"width": width, "height": 850})
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("dialog", lambda dialog: dialog.accept())
            page.goto(target + "mock-120-h.html", wait_until="domcontentloaded", timeout=60000)
            page.locator("#mock-open-h").wait_for(timeout=30000)
            assert page.locator("#mock-error").is_hidden(), page.locator("#mock-error").inner_text()
            assert page.locator("#mock-open-h").is_enabled()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            source = page.evaluate("""() => {
                const q=window.MPJE_CH30_FORM_H_QUESTIONS, f=window.MPJE_CH30_FORM_H_MOCK;
                return {all:q,ordered:f.forms.H,signature:f.bankSignature,minutes:f.minutes};
            }""")
            questions = {q["id"]: q for q in source["all"]}
            assert len(questions) == len(source["ordered"]) == 120
            assert len(set(source["ordered"])) == 120
            assert source["minutes"] == 150
            assert source["signature"] == "ab0f4256"
            assert {q["kind"] for q in questions.values()} == {"single", "multi"}
            assert sum(q["kind"] == "single" for q in questions.values()) == 72
            assert sum(q["kind"] == "multi" for q in questions.values()) == 48
            assert set(source["ordered"]) == set(questions)
            assert all(q["id"].startswith("H") and len(q["choices"]) == 5 for q in questions.values())
            assert page.locator('script[src="questions.js"]').count() == 0
            assert page.locator('script[src="progress.js"]').count() == 0

            other_keys = ["mpje-side-notes-ch30-form-" + x + "-mock120-v1" for x in "cdefg"] + ["mpje-side-notes-ch30-mixed-mock120-v1", "mpje-side-notes-ch30-form-g-review-markers-v1", "mpje-side-notes-ch30-form-f-review-markers-v1"]
            page.evaluate("(keys)=>keys.forEach(k=>localStorage.setItem(k,\"PRESERVE\"))", other_keys)
            old_key = "mpje-side-notes-ch30-mock120-v1"
            old_progress = "mpje-side-notes-ch30-question-progress-v1"
            c_key = "mpje-side-notes-ch30-form-h-mock120-v1"
            page.evaluate("""([a,b]) => {
                localStorage.setItem(a,'AB-DO-NOT-CHANGE');
                localStorage.setItem(b,'PROGRESS-DO-NOT-CHANGE');
            }""", [old_key, old_progress])
            page.locator("#mock-open-h").click()
            assert page.locator("#mock-running").is_visible()
            assert page.locator("#mock-completed").is_hidden()
            assert page.locator("#mock-review").is_hidden()
            assert page.locator("#mock-position").inner_text() == "Question 1 of 120"
            page.locator("#mock-next").click()
            assert "does not allow skipping" in page.locator("#mock-running-note").inner_text()

            first = questions[source["ordered"][0]]
            for choice in first["correct"]:
                page.locator('#mock-question input[value="' + choice + '"]').check()
            page.locator("#mock-confidence").select_option("unsure")
            before = page.evaluate("(key)=>JSON.parse(localStorage.getItem(key)).current.H", c_key)
            assert before["index"] == 0
            assert before["confidence"][first["id"]] == "unsure"
            assert sorted(before["draft"][first["id"]]) == sorted(first["correct"])
            page.reload(wait_until="domcontentloaded")
            assert page.locator("#mock-running").is_visible()
            assert page.locator("#mock-confidence").input_value() == "unsure"
            assert sorted(page.locator("#mock-question input:checked").evaluate_all("(xs)=>xs.map(x=>x.value)")) == sorted(first["correct"])
            page.locator("#mock-next").click()
            assert page.locator("#mock-position").inner_text() == "Question 2 of 120"

            for qid in source["ordered"][1:]:
                for answer in questions[qid]["correct"]:
                    page.locator('#mock-question input[value="' + answer + '"]').check()
                page.locator("#mock-next").click()
            assert page.locator("#mock-completed").is_visible()
            assert "120/120" in page.locator("#mock-score").inner_text()
            assert page.locator("#mock-competency-results progress").count() == 22
            assert "All provisional study targets met" in page.locator("#mock-readiness").inner_text()
            assert "1 marked; 1 correct" in page.locator("#mock-critical-results").inner_text()
            assert page.locator("#mock-review-picker option").count() == 120
            assert page.locator("#mock-review .mock-explanations p").count() >= 4
            assert page.locator("#mock-review .exam-reference a").first.get_attribute("href") == first["url"]
            assert page.evaluate("(key)=>JSON.parse(localStorage.getItem(key)).current.H.status", c_key) == "completed"
            assert page.evaluate("(key)=>localStorage.getItem(key)", old_key) == "AB-DO-NOT-CHANGE"
            assert page.evaluate("(key)=>localStorage.getItem(key)", old_progress) == "PROGRESS-DO-NOT-CHANGE"

            page.locator("#mock-retake").click()
            state = page.evaluate("(key)=>JSON.parse(localStorage.getItem(key))", c_key)
            assert state["current"]["H"]["status"] == "active"
            assert len(state["history"]) == 1
            assert all(state["current"]["H"]["exposureAtStart"].values())
            # Deliberately wrong SBA and incomplete SATA; verify no partial credit.
            wrong_types = set()
            correct_count = 0
            submitted_count = 0
            for qid in source["ordered"]:
                q = questions[qid]
                if q["kind"] not in wrong_types:
                    chosen = [next(c for c in "ABCDE" if c not in q["correct"])] if q["kind"] == "single" else q["correct"][:1]
                    wrong_types.add(q["kind"])
                else:
                    chosen = q["correct"]
                    correct_count += 1
                for answer in chosen:
                    page.locator('#mock-question input[value="' + answer + '"]').check()
                page.locator("#mock-next").click()
                submitted_count += 1
                if wrong_types == {"single", "multi"}:
                    break
            assert wrong_types == {"single", "multi"}
            page.evaluate("""(key) => {
                const state=JSON.parse(localStorage.getItem(key));
                state.current.H.deadlineAt=Date.now()-1000;
                localStorage.setItem(key,JSON.stringify(state));
            }""", c_key)
            page.reload(wait_until="domcontentloaded")
            assert page.locator("#mock-completed").is_visible()
            after = page.evaluate("(key)=>JSON.parse(localStorage.getItem(key)).current.H", c_key)
            assert after["finishReason"] == "time-expired"
            assert len(after["submitted"]) == submitted_count
            assert str(correct_count) + "/120" in page.locator("#mock-score").inner_text()
            page.locator("#review-hub-filter").select_option("incorrect")
            assert page.locator("#review-hub-list button").count() == 2
            page.locator("#review-hub-filter").select_option("unanswered")
            assert page.locator("#review-hub-list button").count() == 120 - submitted_count
            page.locator("#review-hub-filter").select_option("incorrect")
            page.locator("#review-hub-list button").first.click()
            page.locator("#review-hub-mark").click()
            assert page.evaluate("(key)=>localStorage.getItem(key) !== null", "mpje-side-notes-ch30-form-h-review-markers-v1")
            assert page.evaluate("(keys)=>keys.every(k=>localStorage.getItem(k)==='PRESERVE')", other_keys)
            assert "not independent readiness evidence" in page.locator("#mock-readiness").inner_text()
            assert page.locator('script[src="mock-review-tools-h.js"]').count() == 1
            assert not errors, f"Browser exceptions ({width}px): {errors}"
            context.close()
        browser.close()
        print("PASS: Form H 120 unique IDs, 72 SBA/48 SATA, stable manifest")
        print("PASS: 150-minute timer, no skipping/backtracking, draft reload, exact scoring")
        print("PASS: A–G and mixed state isolation, after-exam source/choice review, retake/expiry")
        print("PASS: mobile 390px and desktop 1280px, no uncaught browser exceptions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
    verify(args.base_url)
