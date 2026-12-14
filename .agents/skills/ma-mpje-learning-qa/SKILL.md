---
name: ma-mpje-learning-qa
description: Verify MA MPJE integrated Learn and Practice navigation, generated content, quiz behavior, mobile accessibility, learner-storage compatibility and actual GitHub Pages deployment.
---

# Evidence-based QA
Read V11 plan/progress, existing scripts/builders/workflows. Use approved repo tools; no external installers, permission escalation or sandbox disabling.
1. Inventory every user-visible promise -> test. Validate unit IDs/anchors, links, generated freshness, preserved original paths/bank IDs and unchanged UMPJE.
2. Run targeted existing tests and focused regressions. Record observed commands/results/revision; no fabricated test execution.
3. Browser synthetic flow: Learn -> unit -> memorize/recall -> wrong/uncertain quiz -> exact note -> retry; Practice same item/history. Test actual controls, hidden timed feedback, stable option IDs under shuffle, scoring, old links, hash/query redirects, reload/back/forward, resume/backup, denied storage/multi-tab where applicable. Include off-happy path.
4. Separate visual and functional checks; inspect initial and dense expanded states at 390/768/1440 widths, keyboard/focus, semantics, overflow/tables and no-JS reading. No formal accessibility or Safari certification unless evidence.
5. Inspect relevant workflow results and actual live Pages payload/revision, not just CI/commit. Record PASS/FAIL/HOLD/NOT_TESTED and fix regressions; independent legal release separate. Keep user data private, update durable checkpoint and blockers.
Output: test matrix, actual evidence, limits, publication state.
