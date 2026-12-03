# Phase 2C public verification

Verified December 3, 2026.

**The UMPJE update is deployed and available for study.** The complete site's workflow is not green: a separate, pre-existing Massachusetts Drug Memorization Lab overflow check still fails at a 320-pixel viewport.

## Published version

- Site commit: [`8aa8d7f1d3c505f6eeb3f076f51d33495ad08663`](https://github.com/woojunxnam/oddments/commit/8aa8d7f1d3c505f6eeb3f076f51d33495ad08663).
- [Pages run 47149970926](https://github.com/woojunxnam/oddments/actions/runs/47149970926): deployment succeeded; the subsequent UMPJE comparison confirmed **16 public assets matched the deployed build byte for byte**.
- [Chapter 14 patient-information lesson](https://woojunxnam.github.io/oddments/umpje/chapter-14.html#patient-information).
- [Chapter 19 recall rewrite](https://woojunxnam.github.io/oddments/umpje/chapter-19.html).
- [Chapter index](https://woojunxnam.github.io/oddments/umpje/index.html).

## Actual public browser observations

An existing browser initially retained the previous unversioned stylesheet. The new highlight button changed state, but the old CSS did not implement the off style. Content-derived asset versions corrected this observed issue. A subsequent public reload loaded `preview.css?v=2540a49f74e0`.

The browser check confirmed:

- The core highlight was blue, became transparent when disabled, and returned when enabled.
- Recall answers were initially closed and revealed the expected explanation on request.
- Source details exposed the expected official links.
- MA0025 opened as a clearly separate Massachusetts comparison.
- The chapter index displayed 12 chapters, 128 preview rules, 97/300 partial learning units and 25 MA comparisons.
- Chapters 14 and 19 rendered at a 1363-pixel viewport with a 1348-pixel document width, without horizontal page overflow. Screenshots were visually inspected.

The UMPJE 320/390-pixel layouts received a static CSS/HTML review only. Tables are confined to labeled, keyboard-focusable horizontal-scroll regions; controls and navigation wrap. Actual narrow-viewport font metrics and print behavior were not verified in this browser environment.

## Remaining whole-site check

The workflow's `Verify unified blue design tokens and responsive study surfaces` step fails at `capture("drug-lab")`, width 320, in `scripts/verify_study_theme_browser.py`. This failure existed before the Phase 2C changes and recurred after the targeted toolbar minimum-width correction. That correction did not resolve the complete page overflow. Further changes need a measured overflowing element; no clipping workaround or weakened assertion was added.

Deployment, UMPJE asset comparison, public practice payload checks, refresh assets, draft33 browser checks and the study-hub route check succeeded before this failure. Later unrelated exam-browser checks were skipped by the workflow. Do not report the entire workflow as passing or describe all site surfaces as mobile-verified.

No formal UMPJE question release was performed. The six new questions remain source-checked drafts, and all canonical release flags remain false.
