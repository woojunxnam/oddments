# Retake implementation verification

Date: December 11, 2026 (America/New_York).

## Source and legal review

- Ten original labeling items have unique IDs, revision hashes, valid keys, complete option explanations and official source references.
- All ten initial keys agreed with the separately locked AI blind review. Six subsequently edited items and two added lesson sections passed a bounded nonblind follow-up. See the two review JSON files and `labeling-evidence.md`.
- This is educational source checking, not a formal expert certification, complete USP inspection or canonical question-bank release.

## Local checks completed

- `python scripts/build_retake.py --check`: PASS; generated pages and content match their inputs.
- `python scripts/verify_retake.py`: PASS; question structure, keys, references, local links, IDs, anchors and isolated storage namespace.
- JavaScript syntax check: PASS.
- Existing `publish_practice.py` build: PASS; 2,349 practice questions preserved by the existing publisher.
- Existing study-hub checker: PASS; 132 hub link references, 33 topics and A–H routes; 40 UMPJE HTML pages with 1,699 internal references.
- All six retake assets match the copied publication output.
- `site/index.html` is unchanged. No existing notes, questions, progress namespaces or global styles were edited.
- Focused source review led to keyboard focus on graded feedback, a keyboard-accessible Restore backup button, and correct active navigation for review mode.

## Browser checks and deployment

The full local Playwright suite is present in `scripts/verify_retake.py`, but did not run because this execution environment has no usable Chromium binary. A browser download was unavailable. Do not interpret the static PASS above as an interaction-test result.

## Observed public deployment and interaction checks

This record covers the original labeling foundation at commit [3fb5848785ea664aca317559f36e98ae0eb0defd](https://github.com/woojunxnam/oddments/commit/3fb5848785ea664aca317559f36e98ae0eb0defd). Later R1–R8 expansions have their own evidence and acceptance boundaries.

- [Pages workflow 48805722753](https://github.com/woojunxnam/oddments/actions/runs/48805722753): completed successfully, including deployment and all existing post-deployment checks.
- Public hub and practice page opened successfully in the cloud browser. The desktop hub layout was visually inspected.
- The initial local learning state was empty. Synthetic test attempts in that browser were not the learner's results.
- An incomplete SATA selection A/C/D for item 001 was rejected; the complete A/C/D/E set was accepted.
- Incorrect SBA choice A for item 002 was rejected; correct choice B was accepted.
- Check answer remained disabled before confidence was selected.
- Correct-but-uncertain answers remained in Review; a later confident correct answer removed the item from Review.
- First-attempt results remained 0/1 and then 0/2 despite successful retries.
- A personal takeaway and previous answer survived a page reload.
- The graded feedback heading received keyboard focus. Review navigation displayed the correct active state.
- Per-option explanations and official source links appeared after grading.
- Export progress produced a completed JSON download.
- The root homepage retains blob 9db0cbcb7020e8ff3a9305e7f434e396a4088c28, with no retake link, as reconfirmed against current main after the interruption.

## Incomplete checks and small follow-up

The browser connection was interrupted during the backup-restore/CSV/invalid-file sequence. No completion result was received, so these checks are **unverified**, not passed. The previously launched HTTP byte-comparison process also lost its accessible result; no claim of all live asset hashes matching is made here.

The full local Playwright suite, 390px/768px viewport runs, blocked-storage simulation and stale-revision import tests were not completed. Source checks and responsive CSS are not substitutes for those observations.

A minor navigation issue was observed: opening a numbered question from Review changes the visible filter to All but can leave mode=review in the URL. Reloading can therefore reopen Review. Synchronize mode and question URL parameters in a focused follow-up; preserve existing attempts and later study modules.

Status: **original foundation deployed; the bounded live checks above passed; remaining interaction checks recorded explicitly**. This does not change the final legal acceptance HOLD for the expanded retake curriculum.
