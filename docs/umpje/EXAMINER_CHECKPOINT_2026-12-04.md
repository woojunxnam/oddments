# Examiner checkpoint — December 4, 2026

**Audited source:** `ff78bec3de4979f75028f94d0bdddf53010bfec6` (Phase 4B plus Chapter 21 retrofit). Status: GO for bounded development; NOT READY for final textbook or scored-bank release. This is an examiner-oriented author review, not independent legal or psychometric approval.

## Evidence and method

Reopened the [NABP UMPJE outline](https://nabp.pharmacy/wp-content/uploads/Uniform-MPJE-Content-Outline.pdf) and [sample format](https://nabp.pharmacy/wp-content/uploads/2026/04/UMPJE-Sample-Questions.pdf), including images of the detailed outline/weights and sample page, on December 4. NABP's [uniform-law explanation](https://nabp.pharmacy/help/how-is-the-uniform-mpje-different-from-the-state-specific-version/) confirms common state-law concepts are central, not a federal-only examination. Official sample items illustrate format; no items were copied or reconstructed. Domain weights 30/30/20/20 are official; individual topic priorities and our 100 diagnostic targets are editorial.

Fetched all fifteen canonical rule/question packets at the audited commit (Phase 1A, 1B batches 1–2, 2A–E, 3A–E, 4A–B), the frozen coverage matrix and assessment map. Counted unique unit IDs referenced by rule records and by question->rule->unit links, including draft/held records. Inspected the actual 16 newest draft stems, choices and explanations (Q-0131–0146), plus selected older items, hold records and prior audit ledger. Reviewed current GitHub Actions step results and failure logs. No claim that all 146 items or every legal proposition underwent a fresh legal audit. The linked counts are deliberately upper bounds on instructional/assessment coverage, not verified mastery. Existing exercise/essentials status derives from the maintained chapter-review ledger; not a fresh all-page browser review.

## Actual corpus counts

| Domain | Official scored weight | Planned objectives | Rule-linked | Formal draft-question-linked | Draft items |
|---|---:|---:|---:|---:|---:|
| I | 30% | 89 | 35 | 27 | 32 |
| II | 30% | 110 | 88 | 65 | 71 |
| III | 20% | 60 | 34 | 21 | 27 |
| IV | 20% | 41 | 20 | 19 | 16 |
| Total | 100% | 300 | 177 | 132 | 146 |

- 23/29 numbered chapters have preview source; missing 01, 02, 20, 25, 28, 29. Orientation and all eight appendices still planned.
- 247 rule drafts; 240 visible anchors; 61 MA comparisons; 11/23 chapters have consolidated exam essentials. Zero fully verified units and zero formal released questions. 123 objectives have no rule-draft link; 45 touched objectives have no formal draft-question link; 96 rules have no direct formal-question reference. Some objectives/rules may have unscored exercises, which these counts exclude.
- Of 100 editorial diagnostic target slots, 67 have at least one rule linked to the target unit, 60 have at least one formal question linked indirectly through that unit; 33 lack a rule link and seven have only the rule link. These are mapping proxies, not direct evidence that the particular target decision is taught or assessed.
- 31 terminal official outline mappings: nine have zero rule-draft unit connections (1.A, 1.B, 2.A.2, 2.B.7, 3.A.1, 3.A.2, 3.C, 4.B, 4.C). 3.B.2 has five of six objectives linked to rules but zero formal draft-question-linked units. Unscored Chapter 22 recall material exists, so this is a formal-bank gap, not an absence of all teaching.
- Rule categories: 203 FEDERAL, 19 AGENCY_GUIDANCE, 3 PROFESSIONAL_STANDARD, 22 STATE_VARIABLE, zero COMMON_STATE_PRINCIPLE.
- Question scopes: 121 FEDERAL_ONLY, 10 AGENCY_GUIDANCE_ONLY, 3 PROFESSIONAL_STANDARD_ONLY, 12 STATE_VARIABLE. Most recent state-based drafts are calibration examples and must not become nationwide numeric keys.
- Automated author screening: no duplicate rule IDs, question IDs or exact normalized stems, no missing rule links, no malformed A/B/C keys or non-three-option/rationale counts. A=51, B=51, C=44. Mean stem length 19.7 whitespace-separated words. In 61/146 (41.8%) the correct option is uniquely longest; screen for answer-length clues, not proof of a psychometric defect. Exact-text duplication checks do not rule out semantic redundancy.

## Examiner findings and disposition

1. **Coverage is the limiting factor.** Domain I remains the weakest. USP area 1.E has only 3/32 linked objectives (Ch05 and 06 each only 1 touched unit; Ch07 also has federal workplace coverage outside USP). The chapter names overstate how many decisions are actually taught. Exact BUD, category, competency, environmental testing and hazardous handling must be supported by current authorized USP access. Continue supported portions, never infer missing numbers.
2. **State portability is insufficient.** Zero evidence-promoted common-state records. MA/FL/AZ named examples explain differences but do not establish a common law. Build a representative cross-jurisdiction ledger under the existing acceptance standard. Preserve optional MA notes and named-state calibration; prioritize common legal decisions over one-state exam trivia. Do not infer majority from a model act or two-state sample.
3. **Question distribution is currently skewed.** Domain II 71/146 (48.6%) versus official 30%; I 32 (21.9%), III 27 (18.5%), IV 16 (11.0%). These are production-phase counts, not a defect in a nonexistent final form. Fill missing decisions first; balance future actual scored-form assembly. Do not pad thin chapters with multiple nearly identical recall questions.
4. **Actual item examples:** Q-0136 correctly tests the FL delinquent-to-null lifecycle against [§456.036(5)–(6)](https://www.flsenate.gov/Laws/Statutes/2026/456.036); keep as a named-state example, with a later separate active-status application. Q-0140 targets the ordinary FL hospital discharge bridge; [§465.019(4)](https://www.flsenate.gov/Laws/Statutes/2026/465.019) supports the greater-of interval, but make noncontrolled drug and all material exception assumptions explicit before release. Q-0146 tests an important custody-versus-historical-accuracy distinction; revise the weak DEA-as-record-owner distractor into a plausible wrong allocation of registrant responsibilities. Q-0117 already specifies same ingredient/heading and strength after the prior independent correction, an example of improved prerequisite teaching. Q-0133's employer distractor and Q-0142's renewal-only distractor are too easily eliminated without knowing the governing law. These are targeted item-writing findings, not independently certified keys. No protected exam item used.
5. **Held dependencies:** At least five current formal drafts directly reference seven older withheld preview records: Q-0021 -> R-0040; Q-0024 -> R-0045; Q-0027 -> R-0049; Q-0029 -> R-0052; Q-0036 -> R-0063. Keep release gates closed. A rule in a packet or a related visible replacement is not proof that a particular question's source record is eligible. Reconcile the exact held dependencies, don't silently substitute a new rule ID. All counted question-linked units may include such draft links. Prior independent audit findings/revised-text rechecks remain open.
6. **Actual question construction test:** A writer must specify actor, setting, product, triggering event, decisive condition, action, exception and controlling rule. First design a novel legal decision; then check the lesson contains the whole rule needed to solve it. If note-only answerability fails, repair notes before adding further questions. No invented mastery score, live exam frequency or guarantee.

## Delivery blockers (actual workflow results)

At the audited commit, [Pages run 47201060938](https://github.com/woojunxnam/oddments/actions/runs/47201060938) failed overall, but its Deploy to GitHub Pages and Verify published UMPJE Study Preview pages steps both succeeded. The later responsive verification failed on the existing legacy MA surface at width 768 (document 932 px). Sample UMPJE reading checks for Ch04, 14, 19 at 320/390 passed before failure. Later tests were skipped; full live-site QA is not passed. Direct public-page retrieval in this session was inaccessible. Do not infer failed publication merely from the overall workflow conclusion.
- [QA 47201060994](https://github.com/woojunxnam/oddments/actions/runs/47201060994): 1 failed, 1,826 passed; tests/test_refresh.py::test_all_static_html_pages_load_global_dock_once identifies UMPJE chapter-13.html.
- [Refresh QA 47201060871](https://github.com/woojunxnam/oddments/actions/runs/47201060871): same global-dock test fails on chapter-23.html; 85 pass.
- [Online practice QA 47201060838](https://github.com/woojunxnam/oddments/actions/runs/47201060838): succeeded.
Inspect actual shared-nav generator/test contract and affected source pages; repair without disabling tests or altering learner law/banks. Investigate legacy layout separately, preserve approved UI, and verify exact published assets and responsive behavior. No fix performed in this review.

## Recommended next production decisions

P0: correct delivery blockers and verify the resulting published site; do not let content progress hide CI failures. Preserve old MA content and all release gates.
P1: continue the already selected Chapter 28 (EPCS, records, shared services, automation and access), then 29 and the unstarted Chapter 01/02 practice/personnel foundations early. In parallel obtain authorized current USP text for Ch05–07. Prioritize 1.E, 1.A/B and 4.B/C because they have explicit blueprint objectives and weak/no coverage, not because of an invented live-item frequency.
P2: complete Ch20/25 and missing 2.A.2 prescription correction and 2.B.7 PDMP decisions. Include the 3.B.2 recordkeeping gap and remaining earlier chapter retrofits (09–11, 23, 03–08, 15, 19; explicit variant for 16). Do not mark an objective complete solely from a rule reference.
P3: use a substantive decision-family completeness ledger across all 300 objectives, resolve scope/hold/duplicate dependencies, and build the eight memorization appendices only from verified teaching. Later independent legal/item reviews and distinct mock forms are required. Assess actual students or blinded note-only solving when feasible; author reasoning alone is not performance evidence.

Continue new chapters and targeted retrofits rather than another general methods rewrite. This checkpoint adds no rules, practice questions or release flags. The official blueprint belongs to NABP; the textbook is an independent developing study resource.
