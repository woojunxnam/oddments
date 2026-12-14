# Codex execution handoff — MA MPJE V11

Owner request 2026-12-14: merge Retake into Main Learn as a genuinely integrated, improved course, not a collection of moved links. Save all planning and explanations in GitHub for Codex. Owner-facing status reports concise (what changed, evidence, blocker, next); internal plans/checklists detailed. This is documentation-only authorization in this commit; implementation begins when owner asks Codex to proceed.

## Start here (fresh Codex session)
1. Read [master plan](README.md), [crosswalk](ASSET_CROSSWALK.md), [asset-crosswalk.json](asset-crosswalk.json), [checkpoint](progress.json), [Practice expansion](PRACTICE_EXPANSION.md) and [Skill registry](SKILL_REGISTRY.md). Use relevant project-local MA skills in .agents/skills/ (read exact SKILL.md paths if not discovered). Do not install unreviewed external code.
2. Check clean working tree, current main/head and recent commits/workflows. Baseline before this doc commit f372da5c88d5e40a9712208b0e9e3042358e9be6; if advanced, reconcile rather than overwrite another agent's changes.
3. Read V10 curriculum.json, README.md, remaining-work-packages.json, progress.json including latest history, REQUIREMENT_LEDGER.md, SKILL_ADAPTATION.md, MA governance docs linked in master plan and applicable repo instructions. Preserve existing canonical IDs and release gates. Root AGENTS.md scope is UMPJE only.
4. Inspect site/index.html, assets/study-hub.js/css, old topic routes, source note/data generation ownership, site/retake/study-data.json, speed-run catalog, all engines and storage contracts. Existing builders scripts/build_retake.py, build_retake_v10_preview.mjs, build_retake_v10_c02_c03.mjs, checks scripts/check_study_hub.py, verify_study_hub_browser.py, verify_retake.py, verify_guided_retake.py, test_retake*.mjs, and workflows .github/workflows/retake-study-qa.yml, retake-speed-run-qa.yml and pages.yml. Inspect real current paths, do not assume names imply coverage.
5. V11-01: turn seed topic map into full asset/section/rule/question/card crosswalk and gap list; inventory actual storage/backup schema; reconcile progress counts. Do not mark 01 complete based on this seed. Plan canonical content storage and compatible routing after inspecting builds. Then V11-02 pilot C04.04, not broad relocation.
6. Use targeted branches/PR or permitted scoped commits; preserve original sources/IDs/history, inspect diff and meaningful tests. Verify workflow and actual Pages payload before saying published. For legal material check official current primary texts and applicable January exam date; retain unresolvable HOLD. Use independent review per repo governance. No commercial recalled questions or unauthorized USP copying.
7. After each batch append dated checkpoint (baseline SHA, new SHA, completed scope, counts, PASS/FAIL/HOLD/NOT_TESTED, source evidence, changed paths, remaining blockers, next). Preserve historical V10 work. Do not falsely mark other macro packages complete.

## Pasteable first Codex instruction
```text
Work on woojunxnam/oddments (repository URL https://github.com/woojunxnam/oddments).
Read docs/retake-v11/CODEX_HANDOFF.md, README.md, ASSET_CROSSWALK.md, asset-crosswalk.json, progress.json, PRACTICE_EXPANSION.md and SKILL_REGISTRY.md first.
Use relevant MA skills in .agents/skills/ for curriculum audit, legal verification, note fusion, assessment design, retrieval and QA.
Expand Main Practice with unit/chapter/mixed practice and original missing-decision questions; preserve old forms/history. Fresh holdout only when sufficient distinct independently accepted items exist.
The goal is one coherent Main Learn MA MPJE textbook with 9 chapters / 60 units,
not moving existing pages into a new directory. Keep all old URLs, IDs, revisions,
practice/mock histories and UMPJE intact. Follow the V10 legal/source and existing
release gates. Execute V11-01 using the live tree, inventory and reconcile at section,
rule, question and recall-card level, identify content gaps and collisions, then
build and verify one actual C04.04 end-to-end integrated unit in V11-02 only after
the inventory/compatibility gate. Read, memorize, recall, quiz, error-to-exact-note
and retry must work as a connected flow. Do not treat legal source-check ratio as
textbook completion. Record evidence and blockers, update durable checkpoint.
Do not overwrite protected content or claim deployment/independent review without
actual evidence. Give concise Korean owner report; preserve detailed repo logs.
```

## Completion protocol
For each step verify current head, inspect dependencies, keep scoped diff, run tests, inspect results, commit/PR if authorized, update checkpoint and README links, and verify public page only after deployment when applicable. Avoid broad repeated source inventory for its own sake. A source-equivalent book is the goal, not yet established. No private user data in public files.
