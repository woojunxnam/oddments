# F8 independent governance and integrity review

Review date: December 10, 2026. Scope: frozen curriculum classification, objective arithmetic, and F6-to-F7 state-ledger integrity. This is **not a legal acceptance review of the fourteen final teaching blocks**, a professional certification, or a deployment check. No repository content, statuses, or questions were changed by this reviewer.

## Decision

**ACCEPT the scope reconciliation and conditional arithmetic.** All fourteen nominated objectives are classified **FEDERAL** in both current copies of the unchanged curriculum: `coverage-matrix.json` and `LEGAL_COVERAGE_MATRIX.md`. None of the nominated fourteen has a frozen `STATE_VARIABLE`, `STATE_PRINCIPLE_CANDIDATE`, or `MIXED_REQUIRES_SEPARATE_CLAIMS` classification. All fourteen remain HOLD after the original corrected register and the eight cumulative F4 overrides. None overlaps an F4 override.

If, and only if, separate current-source legal reviewers accept the complete federal claim set actually present in the final pages for all fourteen objectives, the cumulative tally becomes **90 bounded PASS / 210 HOLD / 0 REVISE / 300 total**. The arithmetic is 68 original PASS + 8 prior cumulative overrides + 14 new unique overrides = 90. This governance review alone grants **zero new legal PASS decisions**.

The matrix explicitly describes scope labels as expected evidence categories, not adjudicated findings. Thus the word FEDERAL is not itself evidence sufficient for legal acceptance. The proposed adjudication must explain why older state-overlay objections do not prevent acceptance of the complete frozen federal objective, preserve the original objection and its associated unresolved state work, and cite new independent legal acceptance evidence. No scope renaming or deletion is required or justified.

## Fourteen objective identities and original states

“Original” below means the original audit assignment before correction. “Corrected register” is the immutable 68/232 register; F4 leaves all fourteen unchanged.

| Objective | Frozen scope in both matrices | Original | Corrected register / pre-F8 | Objective text |
|---|---|---|---|---|
| UMPJE-CH22-U02 | FEDERAL | HOLD | HOLD | Biennial inventory timing and opening or closing stock designation |
| UMPJE-CH22-U03 | FEDERAL | HOLD | HOLD | Newly scheduled substances and inventory on effective date |
| UMPJE-CH22-U04 | FEDERAL | HOLD | HOLD | Exact count versus estimate based on schedule and container conditions |
| UMPJE-CH22-U05 | FEDERAL | HOLD | HOLD | Inventory of damaged, expired, returned or pending-disposal stock |
| UMPJE-CH22-U08 | FEDERAL | HOLD | HOLD | Separate records versus readily retrievable records |
| UMPJE-CH22-U09 | FEDERAL | HOLD | HOLD | Federal retention periods and authorized record locations |
| UMPJE-CH22-U10 | FEDERAL | HOLD | HOLD | Electronic record access, audit trails and retrieval |
| UMPJE-CH23-U06 | FEDERAL | HOLD | HOLD | Schedule III–V purchasing records and supplier eligibility |
| UMPJE-CH23-U07 | FEDERAL | REVISE | HOLD | Pharmacy-to-practitioner distribution and applicable registration threshold |
| UMPJE-CH23-U08 | FEDERAL | HOLD | HOLD | Transfer of business or stock and controlled distribution documentation |
| UMPJE-CH24-U02 | FEDERAL | HOLD | HOLD | Discovery date, initial notification and DEA Form 106 deadlines |
| UMPJE-CH24-U06 | FEDERAL | HOLD | HOLD | Registrant stock versus ultimate-user controlled drug disposal |
| UMPJE-CH24-U07 | FEDERAL | HOLD | HOLD | DEA Form 41 and applicable destruction documentation |
| UMPJE-CH24-U09 | FEDERAL | HOLD | HOLD | Non-retrievable destruction, witnesses and record responsibility |

`UMPJE-CH23-U07` is the one historical REVISE in this set. Its identified practitioner-bridge correction was already recorded as resolved in the original register; its current disposition is HOLD. A new adjudication must preserve that history rather than report fourteen original HOLDs or erase the prior correction.

## State and mixed work that must remain unresolved

This classification check does **not** resolve any state-law evidence cell or the following adjacent units:

- CH22-U06: state inventory triggers; CH22-U11: mixed reconciliation; CH22-U12: state retention/logs.
- CH23-U09: mixed suspicious-orders/trading-partner/DSCSA integration.
- CH24-U04: mixed discrepancy/breakage logs; CH24-U05: state reporting; CH24-U12: mixed EPA/state waste-program integration.
- The four CH13 PDMP objectives and the MD/NC/WV matched query-outage cells remain outside this proposed federal closure.

For CH22-U05 and CH24-U06, final federal review must still cover the actual ownership/custody and collector boundaries; relabeling the unit FEDERAL does not waive those facts. For CH23-U06/U07, final federal review must include all applicable federal eligibility and distribution conditions. For CH24-U07/U09, the held canonical R-0063 record is a separate disposition: either adjudicate the exact revised canonical claim under the proper evidence, or explicitly retain that record's HOLD and avoid presenting this objective review as release of that record. The federal timing/status claims in these pages also need current-operative rather than merely future-published authority.

No canonical verified-complete flags, formal release status, question-bank status, state `core_approval`, or all-adopter completeness should change as a side effect of this bounded objective adjudication. Report 90/210 as objective-review dispositions, never as the percentage of the entire guide legally complete or of exam readiness.

## State evidence ledger integrity

A programmatic deep comparison was performed between the F6 local file `work/research/docs/umpje/v2/adopter-coverage-v4.json` and the fetched F7 ledger in `current/research/docs/umpje/v2/adopter-coverage-v4.json`.

- Both contain **91 unique propositions and 1,274 state cells**, with matching proposition IDs.
- **Exactly five** state statuses change from PENDING to AUTHOR_SOURCE_REVIEW_CONDITIONAL: inventory EVENT AZ/KS and inventory CYCLE AZ/KS/MD.
- The **other 89 propositions are deeply identical**. In the two changed propositions, unrelated state rows are unchanged.
- Only the `reviewed_active` metadata changes within those two propositions: EVENT 5 → 7 and CYCLE 6 → 9. The only other top-level change is the current summary.
- F6: **701 conditional / 210 HOLD / 363 PENDING**. F7: **706 conditional / 210 HOLD / 358 PENDING**. Both sum to 1,274.
- These five changes are previous F7 evidence additions, not fourteen F8 objective closures. Do not count the same change twice or conflate the coincidentally equal 210 HOLD counts in the prospective objective register and the state ledger.

This comparison confirms structural preservation, not the legal correctness of the five new source claims. Their independent source acceptance is a separate review. Any subsequent wording corrections should preserve the counts unless explicitly supported status changes are adjudicated.

## Evidence snapshots

Hashes identify the exact local evidence read by this reviewer. Fetch/materialization can affect a final newline; use Git blob hashes from the repository readback for commit-level identity.

- `current/main/docs/umpje/coverage-matrix.json` — SHA-256 `fb04d07cb45ab2fd83c48da4233885ccdcbbfd2a5db7e626d56e190a773e7ef8`
- `current/main/docs/umpje/LEGAL_COVERAGE_MATRIX.md` — SHA-256 `1b9cd6e677176827712600cb92227689ce91e6fea460d803a35c4d8f1bf05d41`
- `current/main/docs/umpje/audits/2026-12-09-final/objective_dispositions.json` — SHA-256 `59268966f5784618bc1a4225fe500fa12d5f763ee044d881d97542b110525c93`
- `current/main/docs/umpje/audits/2026-12-09-final/f4-objective-adjudication.json` — SHA-256 `bee7de6691f9de70822ae87edc75bb97b017b4f48457a06def80839ef59ee387`
- `work/research/docs/umpje/v2/adopter-coverage-v4.json` — SHA-256 `3fbd23504207206939b3028bc6e07ec6628caceb104031db3ccd27d5010ffd64`
- `current/research/docs/umpje/v2/adopter-coverage-v4.json` — SHA-256 `b14da485dad7a6eefdf769c9b89d129c4c10ad015f3f116253a3d8aa9e337a5b`

## Publishing dependency

Before publishing the new objective count, attach the independent legal acceptance records for the final content, preserve the frozen original register, apply the eight prior overrides once, apply only the accepted new overrides once, recount all 300 unique objective IDs, and record remaining state work explicitly. If one proposed objective is not accepted, leave it HOLD and reduce the proposed PASS count accordingly.

## Final focused governance readback

The F8 cumulative adjudication, closure report, both final index pages, the independent legal-review evidence, and the staged source-packet changes were read after the fourteen legal acceptances were reported.

**ACCEPT — governance, counting, scope preservation, and staged preservation claims.** This is a readback of the legal reviewers' recorded decisions, not a second substantive legal review by this governance reviewer.

- All eight prior override objects are deeply equal in every field and value to F4. There are 22 unique cumulative overrides; none is applied twice. The original 300-objective register is outside the staged write set.
- Applying the cumulative overrides independently produces 90 PASS and 210 HOLD. The remaining HOLD scope counts are independently reproduced: 22 STATE_PRINCIPLE_CANDIDATE, 53 STATE_VARIABLE, 67 MIXED_REQUIRES_SEPARATE_CLAIMS, 38 FEDERAL, and 30 PROFESSIONAL_STANDARD. The retained-target list contains only actual HOLDs.
- Each new objective points to independent legal evidence as well as this governance record. The Chapter 22 final fingerprints and every Chapter 23/24/A04/canonical-packet fingerprint in the legal evidence match the staged files on both branches. The prior conditional Chapter 22 findings were explicitly superseded by the final readback.
- Both index pages give 90/210, clearly separate those objective counts from the 706/210/358 state-cell counts, retain the four PDMP HOLDs and USP limitations, and make no whole-guide or formal question-release claim. No historical 68/232 or 76/224 count is presented there as the current total. The main index's older navigation date is explicitly a navigation date, with content-specific dates delegated to the chapters.
- All cumulative override `formal_release_approval` values and `formal_guide_approval` remain false. R-0063 receives bounded acceptance of the corrected substantive text, while its canonical release/status flags remain unchanged and release_eligible remains false. The report explains this separation.
- The staged files remain within UMPJE documentation and learner pages. The only edited source packet changes R-0063; direct JSON comparison on both branches confirms all 21 packet questions, all 31 other rules, and all other top-level fields are unchanged. No other question-bank or MA source file appears in the staged write set. This supports the preservation claim at staging time; committed-tree verification remains the editor's post-commit step.

One minor wording correction was requested in the closure narrative: its phrase “Two authority currency fields were updated” should read “Source currency was updated for both authority entries,” because the pointers show source_version and checked_at in each of two entries. This does not change a legal claim, disposition, hash-bound teaching record, or count. At the instant of this review, the static-QA and publication reports were still pending staging; their linked filenames must be supplied before those outputs are represented as complete.

The F8 retained_targeted_HOLDs value uses a list of IDs, while F4 used a list of objects with reasons. This is valid JSON and the IDs all resolve to HOLDs; no known consumer failure was established. Preserving the earlier object shape is a reasonable editorial/data consistency improvement, especially if a downstream reader expects reasons.

Readback fingerprints:

- F8 adjudication: SHA-256 `a05b4c507b4a103103fbba327ef6c6e619c1b18f60411b5345806d9b3d597fe7`.
- F8 closure narrative before the minor wording correction: SHA-256 `f3ca5f3b24ce7b6b74c8794746ccde99c74e2dd349aa74f6ec14bfe704008eba`.
- Main index: SHA-256 `9da1eba5a4e3e81596b9829f608ecc28493c609f35024c5a30bbae6cdaa1ed4c`.
- Research index: SHA-256 `06de921f37a2049ffce07bda0c3c93226cc7a46abd9d0bc66d652cd5c7e62d21`.

No publication, browser QA, external professional approval, state-cell promotion, or final question release is certified by this readback.
