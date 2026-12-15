# MA MPJE V11 — Integrated Learn master plan

## 2026-12-15 독립 법률 검토와 공개본

[현행 검토 대장](legal-dispositions.csv)에서 `currentLegalStatus`를 확인한다. [진행 기록](progress.json)의 `currentCounts.legalHolds`에는 `HOLD`와 `REVISE`가 모두 들어간다. V10에서 가져온 363건의 원본 상태와 시험일 확인 전 정식 보류 수는 그대로 유지한다. 독립 검토자는 작성 대화를 상속하지 않은 GPT 세션이다. 별도 전문가 감수와 전체 단원 승인 여부는 이 수치로 판단할 수 없다.

- `INDEPENDENT_KEEP`는 인용한 근거와 적용 범위에 한정한다. `revisionEditor`가 `KEEP`인 경우 [수정 자료](reviews/)에서 `revisionFile`의 같은 ID를 찾아 `proposedText`와 `boundary`를 함께 읽는다. 원문이 승인된 것으로 해석하지 않는다.
- 미해결 항목의 다음 근거는 `nextStep`에 적었다. [재검토 기록](reviews/hold-adjudication.json)의 해시를 보존하고, 기존 결정을 바꾸려면 수정한 자료로 새 독립 검토를 받는다. [재현 방법](CODEX_HANDOFF.md)을 따른다.
- [Practice](https://woojunxnam.github.io/oddments/#practice)의 비채점 판단 연습은 24개에서 51개로 늘었다. 새 27문항은 [조제](https://woojunxnam.github.io/oddments/learn/C04.02.html#document)와 [운영](https://woojunxnam.github.io/oddments/learn/C07.05.html#fill-trail) 등 7개 단원의 예시 아래에서 풀고 단원별 오답 목록에서 다시 풀 수 있다. [별도 검토 기록](reviews/independent-focus-law.json)에 문항과 연결 예시별 검토 결과를 남겼다. [C05.03](https://woojunxnam.github.io/oddments/learn/C05.03.html#supervision)과 [C06.03](https://woojunxnam.github.io/oddments/learn/C06.03.html#sites)은 해석이 갈리는 범위를 명시한다. 새 연습과 교재는 Study Preview로만 제공한다.

### 45c0d043 기준 미해결 95건의 재검토

원문 83건과 [기존 수정안 12건](reviews/independent-remaining-law.json)을 별도 세션에서 검토했다. `scripts/check_v11_scoped_reports.py`가 최초 95개 ID의 해시와 대조한다. 같은 항목을 두 번 검토해도 수는 한 번만 센다. 원문 1303·1306·1487·1540과 [수정안 1014](reviews/manager-correction.json)가 현행 근거 범위에서 확인됐다. 이 시점의 미해결 항목은 90건이다.

- [USP 재검토 24건](reviews/independent-compendium-evidence.json)은 구독이 필요한 현행 전문 및 예외 대조가 남았다. [접종 및 시행일 관련 6건](reviews/independent-inject-evidence.json)은 규정 간 충돌과 실제 시행 시점을 추적한다.
- [사례 4개](reviews/boundary-corrections.json) 중 643과 2050은 [재수정본](reviews/boundary-followup.json)을 사용한다. [첫 검토](reviews/independent-boundary-corrections.json)와 [재검토](reviews/independent-boundary-followup.json)의 `blocker`에 실무 적용의 한계가 있다. 네 건 모두 계속 보류한다.
- [여섯 후보 문항](reviews/partial-r2.json)은 [별도 검토](reviews/independent-six-law.json)에서 연결된 노트로 모두 풀렸으나 기존 6문항의 PARTIAL 판정과 원래 이력은 유지한다. 이 후보들은 채점과 공개에서 제외한다.

## 2026-12-15 교재 및 검토 자료

[추가 학습 사례](../../site/study-boundaries.html)는 14개 단원의 19개 절과 연결된다. [23건의 원문 대조와 HOLD 10건](reviews/teaching-evidence.json)은 기존 21개 비교 항목과 2개 부분 설명의 판정을 유지한다. [새 연습 8개](reviews/decision-applications.json)는 Speed Run 및 기존 V11 자체 문항 연결이 없고 두 선별 검토 목록에 없는 판단을 연습한다. 전체 문제은행에서 유사 사례가 없다는 판정은 보류한다.

독립 검토용으로 `py -X utf8 scripts/check_v11_boundaries.py --worksheet`를 실행하면 원래 6개 부분 문항의 수정 지문, 선택지와 연결된 읽기 자료만 출력된다. 검토자가 먼저 선택과 이유를 고정한다. 법률 검토와 문항 현실성 검토는 각각 기존 기준을 적용한다. 공개판에 수정본을 배포하거나 원래 정답 이력을 바꾸지 않는다. 편집자는 `py -X utf8 scripts/check_v11_boundaries.py`로 판본, 문항 격리와 연결을 검사하고 `py -X utf8 scripts/verify_decision_drills.py --public`으로 공개판을 확인한다.

**Status: IMPLEMENTATION IN PROGRESS. [Inventory](INVENTORY.md) · [Unit gaps](gaps.csv) · [Rule matrix](rule-matrix.csv) · [Section map](lesson-map.csv) · [Draft questions](original-cases.csv) · [Checkpoint](progress.json).**
Baseline: [f372da5](https://github.com/woojunxnam/oddments/commit/f372da5c88d5e40a9712208b0e9e3042358e9be6), 2026-12-14. Target: [Main Learn](https://woojunxnam.github.io/oddments/#learn), Massachusetts MPJE retake in January 2027 (actual exam date and operative law must be checked). This repository plan incorporates and expands the prior local MA_MPJE_V11_Learn_Integration_Plan.md. It is the durable Codex handoff, not a claim that the legal textbook or site is complete.

## Owner intent / non-negotiable outcome

Do not relocate or stack old pages under new headings and call that integration. The owner wants one coherent English course replacing the competing learner-facing indexes, suitable for a beginner to learn, understand, memorize, answer questions, and review without guessing which resource to open. Preserve the original Korean notes, English guides, banks, IDs, revisions, exam histories, source and audit evidence, and existing links. Reconcile and improve material at the rule and question level. Keep all functions accessible through Learn, including comprehensive assessment, drug/numbers reference, and review; existing Home/Practice/Review/Archive tabs remain compatible shortcuts, not rival curricula. Do not create another stand-alone V11 site. Keep UMPJE separate. Learner-facing content is English; link Korean originals; user-facing progress reports in concise Korean when appropriate. No private learner scores in public GitHub.

## 1. What the assets actually do

| Asset | Current role | Integration value / limitation |
|---|---|---|
| Main Learn: 6 topic groups / 33 topics / 27 English links | Broad topic directory, English/Korean explanation and practice in legacy guides | Strong explanatory material; six Korean-only topics; compound topics cross several V10 units; not a legal completeness census |
| Main Practice: Forms A–H, 120 each; mixed mocks, Random 10, earlier five-question sets | Broad timed exam simulation and supplementary practice | Preserve assessments and history; mixed exams reuse earlier items, not unseen holdout by default; exact release/preview status retained |
| Retake V1–V9: 41 guided sessions, 600 recall records (593 study-rated + 7 reference-only), master tables, targeted pages | Direct recall and required fields, qualifications, numbers, conditions, exceptions; focused January retake | More detailed rule discrimination and weaker areas; overlap with earlier guides; existing author previews not independent legal approval |
| Retake baseline 60, labeling 10, advanced 290, mock A–C 120 each | Diagnostic, direct practice, more timed assessments | Keep distinct IDs and purposes; question equivalence/overlap and current legal applicability require checking |
| Retake Speed Run 54 sets / 1,080 items plus 54 focused notes | Short regulation-oriented sets, immediate learning feedback or timed mode | Valuable topic drills but distribution is uneven; question ownership currently set-level, not exhaustive coverage; author trace 500/1,080 |
| Retake V10 9 chapters / 60 units | Canonical planned scope, official source-family census, atomic legal requirement ledger, incomplete readers | More rigorous coverage design, not a complete book; C01 web draft and C02/C03 partial drafts only; zero independently approved units |

The above are asset counts, not summed unique legal facts/questions. Do not assume every Retake note is more accurate than an older one. Existing main English guides and Korean notes may contain explanations absent from V10. Use the best source-verified explanations from both, not a blanket Retake-over-main precedence rule.

## 2. One curriculum, many-to-many mapping

Use [V10 curriculum.json](../retake-v10/curriculum.json) as the stable 9-chapter/60-unit authority. It already assigns all 41 sessions and 54 sets one primary owner plus related units. The current Learn six groups are a legacy presentation structure, not a competing canonical curriculum. [asset-crosswalk.json](asset-crosswalk.json) and [ASSET_CROSSWALK.md](ASSET_CROSSWALK.md) provide an explicit proposed mapping for every one of the 33 actual legacy topics; split old pages by section and rule, not by URL. A whole-topic map is a starting index only, not a completed content audit. A single old topic may feed several units; several old guides may feed one unit. Assign each distinct rule one canonical owner and exact anchor, with links in related units. Preserve rule IDs/aliases and citations. Cross-cutting numbers, drug directory, open conflicts become generated references linked from relevant units; not extra chapters.

Canonical numbered TOC:
- C01 — Licensure, Personnel & Regulatory Authority (7 units)
- C02 — Drug Classification & Restricted Products (4 units)
- C03 — Prescribers & Prescription Requirements (5 units)
- C04 — Dispensing, Labels & Patient-Facing Distribution (8 units)
- C05 — Patient Care & Pharmacist Services (6 units)
- C06 — Controlled Registration, Supply, Inventory & Reporting (8 units)
- C07 — Pharmacy Facilities & Operations (9 units)
- C08 — Compounding & Specialty Pharmacy (8 units)
- C09 — Product Safety, FDA & Patient Privacy (5 units)

Development priority (not a renumbering or a second TOC): C04, C03, C01, C05 first (26 units); C02, C06, C07 next (21); C08, C09 last (13). All 60 units must stay visible with honest availability. C04.04 labeling is the vertical-slice pilot; C04.05 and C04.06 boundary links must be included.

## 3. Learner information architecture

Main Learn is the single course entry. Top: Continue studying, optional priority route referencing the same unit IDs, one searchable and collapsible C01–C09 TOC with 60 units (planned, partial, source-checked preview, independently accepted and actual publication status kept distinct). Each unit has:
1. Learn: clear English explanation of prerequisites, actors, settings, legal conditions, mandatory actions, exceptions, exact MA/federal distinctions, examples and exam traps. Essential exceptions stay in the main explanation, not an external raw statute.
2. Memorize: required fields, deadlines and their triggers/units, forms, quantities, role/authority and exceptions as structured checklists and comparisons derived from canonical rule content.
3. Recall: filtered existing reviewed cards, new cards only for gaps, reveal then confidence, due review.
4. Quiz: unit-relevant direct questions, Speed Run sets or mapped subsets; feedback and explanations of every option, exact rule anchors, stable IDs; separate learning and exam modes.
5. Review: incorrect and uncertain answers -> specific explanatory anchor -> retry/relearn. First and repeat results remain separate. Show local progress with manual reading completion reversible.
6. Sources: official citation, version, effective date, scope, status and material unresolved details.

Below TOC: Comprehensive Assessment (baseline, all main and retake forms; timed results kept separate), Review & Memorization (due cards, errors, tables and drug lab), collapsible Reference & Original Notes. Practice/Review tabs point to the same unit-linked engines and whole-course tools. Existing Retake/Side Notes/notes URLs continue working and point back to the canonical course. Archive keeps original views, prior banks, audit and development logs. Home can link to Learn resume. Do not expose engineering package IDs or raw legal ledger as learner navigation.

Prefer static readable unit pages or a tested compatible nested Learn router. Existing hub JS treats the hash as a top-level page ID; do not assume #learn/C04/C04.04 already works. Select routing after testing old #home/#learn/#practice/#review/#archive, old root query redirects, back/forward, reload and direct entry. Consistent design, mobile and keyboard accessibility, clear previous/next and back to chapter. Preserve no-JS reading where feasible. Load per-unit data lazily rather than loading the entire Speed Run catalog or all research ledgers on every visit.

## 4. Real editorial fusion, not URL migration

For each unit create an inventory of all actual source paragraphs, old English/Korean guide sections, retake sessions, Speed Run study notes, master table rows, V10 requirement candidates and official authority. Record asset ID/path/anchor/revision, owner, related units, legal status, and disposition: mapped, duplicate-alias, cross-reference, revise, hold, reference-only, excluded-with-reason. Use exact versioned official source, controlling jurisdiction, actor, setting, schedule/formulation, trigger, action, prerequisite, exceptions, dates and numerical units to decide whether two propositions are genuinely identical. Do not merge near-identical rules with different scopes. When conflicting, inspect applicable statute/regulation/policy/standard, amendments, applicability and counterevidence; never prefer merely the newest note. If material law is unresolved, mark HOLD and block definitive teaching/scoring until resolved. Avoid bulk copying statutes or licensed USP material; use original accurate explanatory prose.

Example C04.04: split the existing label-interchange guide into container-label and interchange sections (C04.04 and C04.06). Reconcile Korean chapter, existing English prose, retake labeling.html, required-documents-master, master tables, Speed Run and V10 ledger. Produce one complete container-label explanation and checklists with each field/actor/condition/exception, link order vs record vs container boundaries to C03.02 and C07.09, packaging to C04.05, and substitution to C04.06. Combine useful explanatory examples with direct recall, appropriate existing questions and exact feedback anchors. Add original new questions only for missing decisions. One canonical explanation per proposition; don't teach conflicting lists across views.

Proposed logical schema: a Unit manifest (unitId, chapterId, prerequisites/related, canonical note path/anchors/revision, requirement IDs, legacy section/session refs, recall refs, assessment refs, unresolved IDs, separate legal/teaching/assessment/independent/publication states). Assessment reference (bank, set/form, item ID, revision, option IDs, primary unit, related units, tested rule IDs, anchor, note-only trace, release eligibility). Rule/evidence stays in existing V10 ledger and applicable existing data/rules governance; don't create competing legal ID registries. Unit manifest is a reference overlay, not a second curriculum or duplicated bank. Decide actual paths at V11-01 after inspecting canonical pipeline/builders; generated pages come from one canonical source and freshness tests.

## 5. Assessments and local learner data

**Practice expansion is an explicit parallel deliverable.** See [Practice expansion](PRACTICE_EXPANSION.md) for 60-unit/9-chapter/mixed practice, new original questions for gaps and a proposed fresh 120-item holdout subject to independent gates. Use the relevant project-local skills in [Skill registry](SKILL_REGISTRY.md). No existing form/history changes.

- Retain main A–H and Retake A–C as distinct named timed forms. Baseline 60 remains diagnostic; no revealing answer-linked tables during a timed/hidden-feedback test. Keep original form/packet versions, time limits, score/submit behavior, storage and backup contracts.
- Reuse existing questions only after auditing legal applicability, all-option rationale, note anchor, ownership, meaning duplicates, existing preview/release policy. Do not sum overlapping banks or count a familiar question as unseen. Never silently mix question pools into fixed mocks or score a HOLD claim as definite. Question-level mapping is distinct from set-level ownership. Preserve all original bank files and revision history; revise via governed current-hash process, no retroactive regrading.
- Speed Run supports shuffled questions/options and weak retries with stable IDs; current ?note= link can show notes, not yet a verified unit start/return contract. Audit and extend engine with unit-specific entry/return and safe stable IDs rather than rebuilding it. Verify timed vs learning feedback, randomization and key stability in real browser. Existing static periodic B-A-D-C patterns are a noted issue; shuffling alone is not a substitute for item quality review.
- Keep 54 legacy sets/1,080 items preserved, 25 sets/500 author-traced, 29/580 still pending at baseline. Re-map actual questions and note-only solvability. C01 and C07 currently own 540/1,080 primary set items; C02/C03 own 20 each and C09 zero. Audit other banks before adding original missing material; 20-item Speed Run rounds where useful, no padding or forced duplication. Include original paired cases on conditional boundaries and plausible distractors; no protected/commercial/recalled item copying. Holdout assessment must actually be fresh for the learner.
- Recall: existing 600 records (eligible vs reference-only), filter by canonical unit, preserve card IDs and revision semantics; fix factual errors by new revision, retain prior results. Generate/reconcile master tables and drug/number lookup from canonical rules; no mismatched separately maintained values.
- Existing localStorage schemas differ (main engines, guided study, Speed Run, labeling, advanced, diagnostic, mastery, mocks, old notes/legacy). Inventory exact keys, adapters, revision validation and backup contracts before coding. First use non-mutating read adapters and preserve underlying engines. Show reading, recall, first attempt, repeats, and delayed review separately. A previously read legacy session is evidence, not proof the new unit is mastered. Missing/incompatible storage is not zero progress. No user record uploads.
- If migration necessary: versioned backup, dry run, conflict report, explicit consent, idempotent migration, rollback, test synthetic histories and multi-tab races, never erase original keys. No forced one-namespace rewrite. Export/restore compatibility and progress privacy are release gates. Cross-device automatic sync is not required.

## 6. Execution stages — resume by evidence, not message count

### V11-01: baseline, full asset inventory and crosswalk
Read governance and handoff, recheck latest main/QA and working tree. Pin baseline; use existing 9/60 and session/set ownership. Complete section/item/recall-level mappings of all Main and Retake assets, inspect current legal candidates and unresolved conflicts, identify duplicates and note-only gaps, map all 8 V10 work packages without marking them complete. Inventory exact data paths, build/generator ownership, router and storage schemas. Reconcile stale progress.json counts with latest remaining-work and actual ledger; compute distinct counts from one validated snapshot. Decide canonical note/manifest paths, log decisions. Exit: traceable disposition for all assets with source/revision; explicit uninspected records; proposed structure reviewed; originals untouched. This commit contains only a topic-level seed, not a PASS for V11-01.

### V11-02: integrated Learn shell and real pilot
Implement 9/60 TOC/availability, resume and search, unit reader and clear navigation while retaining old routes, link assessment/review access to same engines. Implement C04.04 pilot (with C04.05/C04.06 boundary and old label practice). Actually reconcile and rewrite content from both sets of notes; include one rule-based master table, filtered recall, mapped questions, exact return links and due/incorrect flow. Demonstrate read -> memorize -> recall -> quiz -> error -> exact explanation -> retry. Compare old URLs, storage/revision compatibility, back/forward/reload, 390/768/1440 widths, keyboard/no-JS reading. Exit: end-to-end observed PASS for pilot only; other units visibly preview/planned; not a link-list shell.

### V11-03: produce all 60 integrated units and close sources in context
Batch A C04/C03/C01/C05 (26), B C02/C06/C07 (21), C C08/C09 (13). For each unit do source closure + complete English narrative + rule ledger trace + examples/checklists + existing question/recall alignment together. Work from source-checked material immediately while unresolved claims remain explicit HOLD. Do not wait for all legal research before teaching and do not increase candidate counts for their own sake.
Carry V10 P1/P2/P3 source blockers (below). Reconcile 363 existing holds by distinct scope, duplicate evidence, legal conflict, inaccessible source or documented non-applicability/supersession; don't mark resolved without evidence. Keep stable rule IDs. Work remaining 203 federal provisional headings with official reconciliation and in-scope clause extraction; headings are not atomic denominators. Exit: 60 usable chapters/units have honest content/status, each teaching-complete only when all material in-scope rules/exceptions explained and source-checked; material HOLD prevents that status. Track source-check vs teaching vs independent acceptance.

### V11-04: complete assessment/recall integration
Finish 580 remaining legacy traces and re-trace changed notes/keys; exact question owner and tested-rule mapping across all appropriate banks; repair weak distractors/answer-pattern risk; fill chapter/unit gaps only after deduplication. Preserve fixed forms and distinct history, add fresh holdout only under governance. Build filtered due/incorrect/uncertain review and lookup; test correct and incorrect answers, return links, shuffle semantics, learning/timed feedback, retries and persistence. Exit: 1,080-item trace complete with dispositions; all relevant other items/cards mapped or excluded/held with reason; no unreviewed item promoted.

### V11-05: independent legal/realism review, date freeze and release
All 22 Board reference entries forward trace to actual operative clauses -> note/assessment or justified disposition; backward trace each material claim, question and distractor -> current official source. Verify actual January exam date and pre-March-2027 blueprint applicability and current amendments/compliance/effective dates. Independent current-hash legal and realism review and final adjudication according to existing repo policy, not same-author rerun. If independent reviewer or licensed/authorized source unavailable, retain explicit HOLD; do not lower gates.
Run targeted existing tests and necessary extensions, inspect workflow conclusions, generated freshness and link/anchor checks; browser test actual main-to-unit-to-quiz-to-review, old URL redirects, existing state and backups, denied storage, multi-tab, keyboard/no-JS reading, 390/768/1440 reflow. Test actual Pages payload against commit/revision, not CI alone. No claims about Safari/iPad if not tested. Exit: all material applicable rules taught or valid disposition, 60 independently accepted units, applicable bank release gates passed, real public Pages verified; otherwise retain honest partial preview.

## 7. Legal coverage and unresolved work at baseline

Latest [remaining-work-packages.json](../retake-v10/remaining-work-packages.json): 2378 requirement candidates, 2015 SOURCE_CHECKED (84.7%), 363 HOLD; 105 CMR first-pass headings 55/55, federal heading disposition 295/498 with 203 pending, 12 federal section holds, 1 MA105 section hold. 500/1080 author traces; 0/60 independently accepted; eight macro packages not completed. C01–C03 readers are draft previews in source, actual Pages not confirmed. SOURCE_CHECKED is not full legal completeness and denominator remains unknown. Some progress.json aggregate fields still show earlier 2,276; do not treat as authoritative current counts. Read current history and underlying ledger, not only this snapshot.

Key open sources: 105 CMR 700 final promulgation/operative date; 105 CMR 150 conflicting posted text and MAP scope; BORIM Policy 15-05 inaccessible full body; applicable USP 795/797/800/825 authorized editions and requirements (public FAQ is not full text); MLID/current drug/formulation lists, detailed federal products/chemicals and DEA manual; remaining active/superseded Board/DCP policy details; January applicability and effective vs compliance dates. Last V10 next queue P1-L/P2-I includes 150/MAP, 700/BORIM/MLID, held Board sources, 1310.08/.09, 1308.11 product inventory, 1301.72, MA 9.19/9.22/9.23 operations and C06/C07 readers. Carry it into corresponding V11 units without dropping unresolved dependencies. P1–P8 remain open until original gates have evidence; V11 is a workflow reorganization, not a reset of research or independent gates.

## 8. Progress and acceptance

Use distinct axes and do not fabricate a global completeness percentage:
- Source census: actual heading/section dispositions with denominators and legal status, explicit unknown total atomic denominator.
- Source-checked teaching-complete units / 60 (complete applicable conditions/exceptions, official current sources, note-only test, no material HOLD).
- Independently accepted units / 60 (legal and assessment independent evidence, accepted current revisions).
- Actual author-traced and independently reviewed items / respective counts; new/revised/hold and publication states separate.
- Release/public verification / unit and bank counts. Individual learner progress (reading, recall, first/repeat answers, delayed reviews) separate from developer completion.

For every unit: full scope mapped, precise official legal citation/operative date, complete clear English explanation, contextual checklist/examples, comparison where relevant, rule-note-question trace plus fresh fact variant solvable from notes, duplicates/conflicts resolved, material gaps not hidden, independent acceptance, actual publication and navigation verified. Preview is allowed for adequately scoped source-checked material with honest warnings; formal release gates unchanged. Record checks as PASS/FAIL/HOLD/NOT_TESTED with evidence, commit/date and next step in progress.json; append checkpoints and retain old V10 history.

## 9. Repository governance and entry points

Planning supplement: [Practice expansion](PRACTICE_EXPANSION.md) · [six local Codex skills and eight new public reference files](SKILL_REGISTRY.md). Skills under .agents/skills/; use by task. No new questions, legal approvals or site changes yet.

Read [Codex handoff](CODEX_HANDOFF.md), [asset inventory and initial crosswalk](ASSET_CROSSWALK.md), [machine-readable mapping](asset-crosswalk.json), [checkpoint](progress.json). Existing plans: [V10 README](../retake-v10/README.md), [curriculum](../retake-v10/curriculum.json), [requirement contract](../retake-v10/REQUIREMENT_LEDGER.md), [remaining packages](../retake-v10/remaining-work-packages.json), [V10 progress](../retake-v10/progress.json), [skill adaptation](../retake-v10/SKILL_ADAPTATION.md), [Retake V1–V9 README](../retake/README.md). Follow [MA architecture](../ARCHITECTURE.md), [editorial guide](../STUDY_EDITORIAL_GUIDE.md), [source-use](../SOURCE_USE_POLICY.md), [question standards](../QUESTION_AUTHORING_STANDARD.md), [audit workflow](../AUDIT_WORKFLOW.md), [release policy](../RELEASE_POLICY.md). Root AGENTS.md is UMPJE-scoped; adapt appropriate principles, don't impose UMPJE law/numbering or alter it. Use current repository MA tests and audit config, not obsolete vendor-specific diagrams. Board list: https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download (source mapped in V10; not newly audited in this documentation-only task).

Planning decisions: retain V10 IDs, prioritize labeling pilot, single canonical Learn entry, reuse engines with compatibility adapters, no separate V11 site, no law validation or public deployment claims in this commit. Actual integration, independent review and live deployment remain unexecuted. See progress.json for next action.

## Implementation preview · 2026-12-14

See [implementation inventory](INVENTORY.md), [pilot evidence](PILOT.md), [pending questions](pending.csv), [source access](source-access.csv) and [checkpoint history](progress.json). From the repository root run python scripts/audit_v11.py, python scripts/build_v11.py and python scripts/verify_v11.py. Use --write on the first two in that order to regenerate the overlay and readers. The preview remains subject to all acceptance gates above.
