# Massachusetts MPJE — January 2027 retake

Created: December 11, 2026. Public route: https://woojunxnam.github.io/oddments/retake/

## Owner direction and teaching design

The owner requested a dedicated `retake` page, with no new link from the main homepage. The January 2027 exam target uses the pre-March-2027 MPJE blueprint. Keep UMPJE separate and resumable from its existing checkpoint.

The owner’s general post-exam style feedback was that questions felt direct, especially required information and additions on prescription labels. Prior feedback also emphasized prescription-order elements, roles/qualifications, training, renewal and certificates; Form H felt relatively similar. These are personal impressions, not a measured exam-topic distribution. No actual examination wording or reconstructed items are stored or used.

Follow the existing `docs/STUDY_EDITORIAL_GUIDE.md`: approximately 70% direct knowledge, 25% short application and 5% integrated application across personal practice. This does not override the fixed specifications of prior forms. English lessons/questions; Korean explanation can be supplied in conversation or linked original notes.

## Initial labeling foundation (historical)

- Standalone responsive blue study hub, four-week plan and status of planned modules.
- Labeling lesson: statutory baseline, broader Board checklist, document distinctions, selected required additions, precise exceptions, citations and official source dates.
- Ten original labeling checks, IDs `MA-RETAKE-LABEL-001` through `010`, with complete option rationales.
- SBA and exact-match SATA practice grading; required confidence selection.
- Immutable first-attempt history within each question revision; separate latest-attempt review list.
- Incorrect and uncertain-correct review; personal reason/takeaway.
- Local progress, JSON backup/restore and CSV export. New namespace: `oddments.mpje.retake.v1`.

At the initial labeling release, the 60-question diagnostic and full-length assessments were still planned. The later R1 and R7 sections below record the implemented baseline and Mock A. The first labeling set remains focused educational practice and does not replace those broader assessments. For current acceptance limits, see [FINAL_AUDIT.md](FINAL_AUDIT.md).

## Source and publication boundary

Publication is explicitly authorized by the owner’s request to create and use this GitHub page. New retake material is source-checked educational practice with a bounded AI cross-check; it is not admitted to the canonical `RELEASED` corpus and does not change existing independent-review or release requirements. Existing IDs, audit histories, homepage, original notes, questions and browser namespaces remain unchanged.

Read `labeling-evidence.md` for exact legal source scope and source conflicts. Current complete USP text was not independently inspected. The Board’s March 2026 published checklist is identified as Board guidance, and the statutory baseline is not presented as the only applicable labeling requirement. No pass probability or psychometric calibration is claimed.

Personal scores from prior exams are not published. The browser starts empty, and answers/notes are stored locally. No analytics, backend, remote score collection or device synchronization was added. The standalone route is public; absence of a homepage link is not access control.

## Maintaining the page

`site/retake/content.json` is the labeling packet. `scripts/build_retake.py` computes question revision hashes and builds the three static pages. Do not hand-edit the generated page text. A substantive question change creates a new revision; historical attempts stay in backups but do not count toward the revised question’s current score.

```bash
python scripts/build_retake.py
python scripts/build_retake.py --check
python scripts/verify_retake.py
python scripts/publish_practice.py --output /tmp/mpje-retake-public-site
python scripts/check_study_hub.py --site /tmp/mpje-retake-public-site
```

The existing publisher copies `site/retake/` without a builder or navigation change. The existing Pages workflow triggers on `site/**`. Meaningful checks cover keys/rationales, static links and anchors, unchanged homepage, scoring, confidence, reload, backup, blocked storage, no-JavaScript reading and mobile overflow. See `verification.md` for observations, not assumed outcomes.

## Focused expansion — December 11, 2026

Four new English reading guides and a competency map: `prescription.html`, `packaging.html`, `dispensing.html`, `operations.html`, `focus.html`. All 15 Area 3/4 codes have a reading route with explicit coverage limitations; this is not full verified coverage. Added 56 original unscored answer-reveal prompts, separate from the existing ten interactive questions. These five added pages are authored static source files, not generated outputs of build_retake.py. The generated homepage links were updated in the builder and rendered HTML together. No changes to the quiz code, existing content.json, answer keys, browser storage, root homepage or UMPJE.

Study emphasis is 35% dispensing, 35% operations, 20% pharmacist practice and 10% personnel/licensure. Do not publish the learner's actual performance report or numeric competency levels. Source review and learner mastery remain separate. See `focus-expansion-evidence.md` for review scope and pending items.

## Retake V2 mastery plan

[MASTER_PLAN.md](MASTER_PLAN.md) records the comprehensive January 2027 coverage, source-family checklist, rule-level learning standard, priorities, readiness criteria and batch sequence. It supersedes the earlier proposed execution ordering where different; the implemented-content and verification records above remain historical facts. The plan is not a completed site upgrade.

## Guided study V2 — first implementation (2026-12-11)

- [Study path](../../site/retake/study.html): seven available sessions, next unreviewed session, learning goals, daily routine, weekly plan and local review marks.
- [Recall lab](../../site/retake/recall.html): 82 prompts (79 eligible self-ratings; 3 reference-only). Due/new/all filters, reveal, Again/Hard/Good, skip, separate local backup and revision-aware progress. Not scored diagnostic items.
- [Packaging safety](../../site/retake/packaging-safety.html): selected PPPA, OTC labeling, tamper evidence and Massachusetts planner policy. See [source evidence](packaging-recall-evidence.md).
- [Coverage map](../../site/retake/coverage.html): all 22 competency destinations with partial/reference-only states, not a complete audit.
- See [guided-study implementation](guided-study-v2.md) for references, verification and next work. Existing ten-question labeling quiz and learner namespace unchanged. No root homepage link.

## R1 — initial required-information ledger and baseline (2026-12-11)

- [Master requirement tables](../../site/retake/master-tables.html): 60 stable rule IDs, source/subsection, actor, scope, legal distinction and document comparison. Samples all 22 competencies; not a complete legal inventory.
- [Baseline diagnostic](../../site/retake/diagnostic.html): 60 original questions (10/10/20/20; 52 SBA and 8 SATA), confidence required, no answers until all 60 submitted, three 20-item blocks, area and rule-level review. Author-checked preview, not independently approved. Local version-specific first attempt and backup isolated from older history.
- Study path includes baseline step 0 and master tables. Prior 10 scored labeling items and 82 recall prompts remain intact.
- [R1 evidence](r1-baseline-evidence.md): legal source and assessment limitations. Full curriculum, independently reviewed bank and unseen final assessments remain pending.

## Next execution

1. Use the first labeling set to collect actual errors/uncertainty; a read checkbox is not mastery.
2. The first packaging and removable-cell extension is now available. Complete PPPA, OTC/manufacturer labels, patient information, product-selection specifics, facility lifecycle clocks and current USP-specific BUD boundaries. Resolve policy/regulation issues before scoring them.
3. Use the initial 60-item baseline; independently review legal interpretations and distractors before treating the bank as final. Extend the rule ledger and reserve genuinely unseen cases for final assessments.
4. Improve only the relevant existing MA guide when a gap or error is demonstrated; retain source history and Korean original links.
5. Group subsequent work into dispensing, operations, compounding, and personnel/practice maintenance. Check January effective-date changes before the exam.

Progress must distinguish drafted/published/source-checked material from the learner’s demonstrated recall. Do not make UMPJE HOLD closure or a full audit of every archived MA item a prerequisite for the next focused lesson.

## R2 — dispensing requirements expansion (2026-12-11)

- Four focused English guides: [prescription changes](../../site/retake/prescription-changes.html), [controlled pathways](../../site/retake/controlled-pathways.html), [patient information and selection](../../site/retake/patient-information.html), [restricted sales](../../site/retake/restricted-sales.html).
- 55 additional scoped rule cards, including 54 study and one unresolved source-comparison card. Eleven guided sessions; 137 recall prompts (133 eligible, four reference-only). Stable original session and recall IDs/revisions retained. Baseline remains 60 items and ten scored labeling items remain unchanged.
- [R2 evidence and open questions](r2-dispensing-evidence.md). Author source-checked preview only; not independently audited and not a complete dispensing-law inventory. Remaining dispensing gaps carry forward alongside R3–R8.

## R3/R4 — grouped expansion (2026-12-11)

- Six English guides and 90 scoped cards: [facility lifecycle](../../site/retake/facility-lifecycle.html), [inspection and quality](../../site/retake/inspection-quality.html), [stock and disposal](../../site/retake/stock-and-disposal.html), [shared/institutional](../../site/retake/shared-and-institutional.html), [compounding legal requirements](../../site/retake/compounding-law.html), [FDA/DSCSA/REMS](../../site/retake/fda-supply-safety.html).
- Study Path: 17 sessions; Recall Lab: 227 prompts (222 eligible, 5 source-comparison only). Existing 137 cards retained exactly; 60-item diagnostic and ten labeling questions unchanged. See [evidence and limitations](r3-r4-evidence.md).
- R3 and R4 initial expansions implemented, with remaining legal/USP specifics explicitly deferred; independent review and effective-date check still pending. Next major stages R5–R8. Do not interpret a stage count as law coverage or readiness. QA and public deployment require observed results.

## R5 personnel/practice expansion (2026-12-11)

Four additional English guides and 63 scoped cards: [personal licensure](../../site/retake/personal-licensure.html), [personnel authority](../../site/retake/personnel-authority.html), [immunization and prescribing](../../site/retake/immunization-prescribing.html), [CDTM, counseling and privacy](../../site/retake/collaboration-counseling-privacy.html). 21 guided sessions, 290 total recall prompts (283 eligible, 7 reference-only). All 22 competency routes now point to dedicated Retake content, with partial—not exhaustive—coverage. Original 227 recall objects and scored packets preserved. See [R5 evidence](r5-personnel-evidence.md).

## R6 weakness and learning evidence (2026-12-11)

[Weakness & mastery tracker](../../site/retake/mastery.html) reads the existing local study and diagnostic namespaces without changing records. Session and prompt progress are revision-aware. Scores remain hidden until all 60 diagnostic questions are submitted. Confident wrong, other wrong and uncertain correct rules link to exact study rows, with 42 curated rule-to-related-recall associations. These associations are not scored-item equivalence. A focused recall URL opens only the selected eligible prompt. Reference-only legal comparisons cannot be rated. Newly recorded scheduled delayed Good ratings are preserved as optional self-report evidence; prior backups remain compatible, and old evidence is not retroactively inferred. Independent legal review, full USP technical verification and unseen assessment evidence remain pending. R7 and R8 remain the next major phases.

R5/R6 QA additions: verify guide/card/source linkage, legacy rating compatibility, delayed self-rating evidence, baseline visibility gates, 42 related recall links, revision-aware progress, single-card review, and held-source exclusion. Dedicated workflow results are recorded only after they complete.

## R7 and R8 initial implementation (2026-12-11)

[Mock A](../../site/retake/mock.html): 120 new authored questions with rationales and 116 linked rule records. Area count 26/40/29/25; 109 SBA, 11 SATA. 150-minute wall-clock timer, immutable first-attempt submission, local version-aware backup, separate area results and source-linked feedback. Author-checked preview; not independent legal approval.

[Additional required information](../../site/retake/final-gap-review.html): 14 source-checked gap rules. Study path now 22 sessions and 304 total recall prompts (297 rated-eligible, 7 reference-only). The original 290 card objects are unchanged. [Legal review](../../site/retake/legal-audit.html), [FINAL_AUDIT.md](FINAL_AUDIT.md) and [release-audit.json](release-audit.json) record selected source rechecks, 10 source families and 11 open release gates. Final acceptance HOLD. Remaining: second genuinely fresh form, independent legal/item review, complete USP and residual source coverage, effective-date and public deployment verification. No readiness or guarantee claim.

## V3 focused expansion (2026-12-11)

Five new English guides and 48 scoped requirements, each with a scored learning question (34 SBA / 14 SATA). [Advanced distinctions](../../site/retake/advanced-practice.html) adds session selection, exact-match SATA, confidence, missing/extra option feedback, individual rationales, source and recall links, immutable first attempts, latest attempt review, and JSON export under separate local storage. These are learning checks, not Mock B. 27 guided sessions, 352 recall prompts (345 eligible and 7 reference-only). All earlier card objects and scored packets preserved. [Source gap ledger](../../site/retake/source-coverage.html), [evidence](V3-EVIDENCE.md). Do not treat new material as independently approved or full coverage. Final legal acceptance remains HOLD.
