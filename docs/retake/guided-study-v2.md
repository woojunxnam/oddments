# Guided Study V2 — initial implementation

Date: 2026-12-11. Parent cc88d6a95136cb0f7a29b0a228b78e0daebc73e9. Retake only; English learner content and Korean reports. No private performance results published.

## Design sources actually consulted

- [IES/WWC practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1): spacing, retrieval and identifying gaps; applied via delayed recall and a reveal-before-rating routine. Intervals 0/1/2/7 days are pragmatic choices, not evidence of an optimal schedule.
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/): clear next action, visible status, skip/undo, simple labels and backup feedback.
- [WCAG 2.2](https://www.w3.org/TR/wcag/): semantic native controls, focus, reflow and touch-target goals. No accessibility certification.
- [Anthropic frontend-design skill](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md): content-first hierarchy and intentional layout, adapted to existing clinical blue style.
- [Vercel web interface guidelines](https://github.com/vercel-labs/web-interface-guidelines/): input labels, responsive layout, focus states and restrained UI.
- [Microsoft browser UAT analyst skill](https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/): evidence-driven test design, distinguish observed results from expected behavior.
- [NABP competency statements](https://nabp.pharmacy/programs/examinations/mpje/competency-statements/): January 2027 blueprint mapping. No remote skill installation, third-party code or external tracking.

## Implementation

Seven available study sessions, clear objectives and time ranges, return to next unreviewed session, independently visible due count, explicit planned modules. No automatically completed study. Review mark is reversible. Recall queue contains 79 eligible self-rated prompts and excludes 3 reference-only prompts. See packaging-recall-evidence.md for legal source limits. Existing 10 scored items retain original question IDs and revisions; new data are not a diagnostic or full rule ledger. A complete 60-item diagnostic and fresh holdout exam remain planned. Coverage page uses all 22 codes with partial/reference-only status.

State key oddments.mpje.retake.study.v1 is isolated. Session and recall records restore by latest timestamp; old revision fingerprints are retained but not counted for current prompts. Export the existing quiz backup separately. New UI navigation is only within retake; generated home/lesson/practice and builder updated together. Reading path remains available without JS.

## Verification at commit

19 pure-function assertions executed in memory: dates including year rollover and Eastern time boundary, queue filtering and exclusion, first and repeated good rating, early and due review, hard rating, session resume, undo merge and malformed backup. Structural path and anchor checks executed before commit. Browser/device, actual public Pages, complete build and formal legal/accessibility audits are separate; do not claim them until observed.

## Next execution

1. Run isolated browser tests: study next/undo, recall reveal/rating/skip, persistence and backup restore, blocked storage, no-JS path, tablet and phone reflow. Verify actual deployment and fix concrete failures.
2. Complete 60-item diagnostic and canonical legal decision ledger, alongside remaining PPPA thresholds, Medication Guides/REMS, product selection, inspection and reporting requirements. Use source-checked materials and reserve unseen assessments.
3. Build self-contained remaining sessions for all 22 competencies; continue current legal verification, special settings, personnel and practice, before final exam. Keep individual scores private and separate learning from assessment.

## Follow-up QA hardening

Recall and study pages now both expose a backup export/restore, including blocked-storage in-memory visits. Saving merges latest records already in the study namespace to avoid overwriting unrelated progress from another tab. A dedicated focused workflow, engine tests and disposable browser checks were added. The tests cover actual interactions, state isolation, backup, bad import, denied storage, no-JS path and three viewport widths. Workflow results must be inspected before claiming a pass. No learner data is used.

## Observed focused QA results (2026-12-11)

Tested commit 51d673f0d706662d551528e2e58b17393bff1a34. GitHub Actions run https://github.com/woojunxnam/oddments/actions/runs/48817816021 completed successfully. Job 150098181258 logs were inspected: generated-file freshness PASS (4 files, 10 original checks), static verification PASS, five Node engine tests passed with zero failures, Chromium browser report PASS. Browser observations: start/manual completion/resume/undo; reveal, focus, again and skip; quiz-state isolation; due review and completed round; backup export/restore and malformed import rejection; denied-storage in-memory export; no-JS reading; 390/768/1440px reflow and screenshots; no page errors on the primary flow. Evidence artifact retake-guided-study-evidence, ID 16539581811, existed at verification. 79 rated-eligible prompts and 3 reference-only confirmed. Public Pages and physical Safari devices not verified. No independent legal or formal accessibility certification.
