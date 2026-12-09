# Independent controlled-review delta adjudication

**All five concrete instructional defects are resolved in the inspected local files.** The added lessons pass their narrow source checks. Three affected objectives can move to PASS; two remain HOLD because the larger frozen objectives contain unresolved source-dependent branches.

Review date: December9, 2026 (America/New_York). Reviewer: `independent_controlled_review`, who did not write these edits. Baseline public commit: `1078840f63bc3aea2a7afcbfb76fb493bec8434d`; research commit: `61aa3b90784a778e232a0c938b8da3739a9130bf`. Original [baseline report](controlled_review.md) and [objective JSON](controlled_review.json.gz) are preserved.

This review covers the exact local file hashes below. It is not a statement that a commit, deployment or public-page update succeeded. No new questions were created and this reviewer made no repository-source edits.

## Decisions

| Finding / objective | New lesson | Whole objective after delta | Finding and remaining boundary |
|---|---|---|---|
| F01 / UMPJE-CH10-U04 | **PASS — defect resolved** | **PASS** | The new table defines legal narcotic and depressant/stimulant categories and explicitly explains cocaine's legal narcotic status despite stimulant pharmacology. This supplies the missing answer-changing distinction. No remaining hold for the bounded legal-category lesson. Other drug-catalogue objectives retain their own holds. |
| F02 / UMPJE-CH10-U05 | **PASS — defect resolved** | **HOLD** | The new lesson defines the designated immediate-precursor category, distinguishes List I/List II chemicals from controlled schedules, and requires exact product-specific exclusion/exemption conditions. It does not overstate OTC status or precursor classification. Full objective includes current exempt/excluded products. The official current exempt-product list/version and exact catalogue entries remain unreconciled. General lesson PASS does not remove that evidence hold. |
| F03 / UMPJE-CH10-U07 | **PASS — defect resolved** | **HOLD** | The ordinary scheduling procedure now identifies agency authority, initiating routes, HHS evaluation and binding scientific/medical role, opportunity for hearing, and effective action versus proposal. Separate statutory routes are appropriately identified. The previously checked limited 2026 marijuana and new-drug examples remain qualified. This reviewer did not complete the broader current marijuana litigation/stay, hemp-product and dispensing-authorization review. The frozen objective includes marijuana status review; retaining HOLD avoids converting the narrower procedural fix into comprehensive current-status approval. |
| F04 / UMPJE-CH11-U09 | **PASS — defect resolved** | **PASS** | The expanded current-statute lesson specifies physician credential routes, recognized training, relevant recent-graduate conditions, five-year window and eight-hour curriculum, one-time/date/veterinarian limits, and the current amended provider examples. Ch11 now directly links to that lesson. The amended pharmacy-school clause's curriculum inconsistency is explicitly identified without inventing an automatic PharmD exemption. PASS for the general buprenorphine/MATE registration-and-qualification decision framework, not a conclusion that an individual PharmD graduate automatically satisfies §823(m)(1)(B)(ii). That specific curriculum/implementation determination remains HOLD, and state prescribing authority is still required. This delta does not independently review the rest of Chapter21. |
| F05 / UMPJE-CH14-U04 | **PASS — defect resolved** | **PASS** | The new lesson states the >60% format trigger, excludes required principal-display-panel information, distinguishes format modifications from FDA exemptions/deferrals, identifies the authorized requesting parties and FDA grounds, and rejects pharmacist-created small-package exemptions. Actual product-specific warning or FDA exemption details must still be checked when such a product is presented. No general deletion of directions/warnings is approved. |

After adjudicating only these five deltas, this reviewer's 65-objective rollup is **31 PASS, 34 HOLD, 0 REVISE, 0 NOT REVIEWED**. The 60 other baseline rows keep their original dispositions. This is not a full-book approval or an automatic change to canonical release flags.

## What was checked

The new Ch10 table now supplies the statutory categories, immediate-precursor designation and distinction between listed chemicals and controlled schedules. The ordinary scheduling paragraph accurately identifies initiation, the HHS scientific/medical role, hearing and effective-action boundary. It does not override the page's current product/exemption uncertainty.

The new Ch14 section correctly identifies the >60% small-package format threshold while excluding required principal-display-panel information. It identifies FDA as the exemption/deferral decision maker and does not authorize pharmacists to omit warnings or directions merely because a package is small.

The Ch21 MATE table now uses current §823(m), gives the applicable credential/training/recent-graduate pathways, and preserves the specific pharmacy-school/curriculum textual uncertainty. I independently read current OLRC §823(m) in this review; the more limited 2023 FAQ was not treated as controlling after the 2025 amendments. Ch11's Buprenorphine row now directly links to `chapter-21.html#UMPJE-R-0081`, and A01-19 cites current §823(m). This makes the relevant expanded lesson reachable from the assigned objective. No automatic PharmD exception or new state prescribing power is inferred.

## Exact reviewed files

| File | SHA-256 | Bytes |
|---|---|---:|
| site/umpje/chapter-10.html | `bb18bdf2ad02ff63fd092fa926fcdd4b3435cddf513a0a3e7cabc24b325be160` | 41442 |
| site/umpje/chapter-11.html | `117faa810b2a9ec4388ea1a46f211f2bb4d2a5a1fa6b3d1366a7fa1230409089` | 84050 |
| site/umpje/chapter-14.html | `ce80acb62beb302a3d06172dea8bd3d9def2e31314ff336f1f184d604eaf0d16` | 77517 |
| site/umpje/chapter-21.html | `7cff1717e6ec69beebb975f3a1974c6a9bbbbe8caf57267074537ae062757f0b` | 44058 |
| site/umpje/appendix-a01.html | `59e11cba6ca1115d252e8ac9c31e7b0b4fafdb6acb9ed9d505fd71599ff261de` | 40955 |

## Official evidence

All sources were independently read in the baseline session and the changed text was compared against them on December9. The version and scope details below prevent a narrow source check from implying complete product/state verification.

- **S04:** [21 USC 802(9), (17), (23), (32), (41), (45)](https://uscode.house.gov/us/usc/t21/s802/). OLRC through Public Law 119-154 (2026-12-02). Extent: READ_SELECTED_PROVISIONS.
- **S02:** [21 CFR 1308.11–.15, .31–.32](https://www.ecfr.gov/current/title-21/chapter-II/part-1308). eCFR displayed current through 2026-12-07. Extent: READ_SELECTED_PROVISIONS.
- **S05:** [21 USC 811(a)–(e), (h)](https://uscode.house.gov/us/usc/t21/s811/). OLRC through Public Law 119-154 (2026-12-02). Extent: READ_ORDINARY_PROCESS_AND_PRECURSOR_PROVISIONS.
- **S08:** [21 CFR 1300.01(b), pharmacist, prescription, anabolic steroid definitions](https://www.ecfr.gov/current/title-21/chapter-II/part-1300/section-1300.01). eCFR displayed current through 2026-12-07. Extent: READ_SELECTED_DEFINITIONS.
- **S19:** [2026-20757, revocation of certain exempt prescription product exemptions](https://www.federalregister.gov/d/2026-20757). Published 2026-10-09; effective 2026-11-09. Extent: READ_SCOPE_NOT_RECONCILED_CURRENT_EXEMPT_PRODUCT_LIST.
- **S03:** [21 USC 812(b)](https://uscode.house.gov/us/usc/t21/s812/). OLRC through Public Law 119-154 (2026-12-02). Extent: READ.
- **S16:** [91 FR 22714–22723, limited marijuana scheduling rule](https://www.govinfo.gov/content/pkg/FR-2026-04-28/html/2026-08176.htm). Published/effective 2026-04-28. Extent: READ_LIMITED_CLASSIFICATION_SCOPE_NOT_EXHAUSTIVE_LITIGATION_REVIEW.
- **S17:** [91 FR 68470; centanafadine Schedule III](https://www.federalregister.gov/d/2026-22208). Published/effective 2026-10-30. Extent: READ.
- **S18:** [91 FR 72775; oveporexton Schedule IV](https://www.federalregister.gov/d/2026-23075). Published/effective 2026-11-12. Extent: READ.
- **S09:** [21 CFR 1301.11(c), .22(c), .23(a),(c)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301). eCFR displayed current through 2026-12-07; individual .23 URL failed but Part 1301 succeeded. Extent: READ_SELECTED_PROVISIONS.
- **S12:** [21 USC 823(m), including 2025 amendments](https://uscode.house.gov/us/usc/t21/s823/). OLRC through Public Law 119-154 (2026-12-02). Extent: READ_CURRENT_TRAINING_TEXT.
- **S31:** [DEA MATE FAQ, older guidance](https://www.deadiversion.usdoj.gov/faq/MATE_Act_faq.html). Relevant guidance dated 2023-08-31; current page retrieved 2026-12-09; use current statute S12 for amended details. Extent: READ_AND_CHECKED_AGAINST_NEWER_STATUTE.
- **S22:** [21 CFR 201.66(c), (d)(10), (e)](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-201/subpart-C/section-201.66). eCFR displayed current through 2026-12-07. Extent: READ.

## Remaining holds

CH10-U05 still requires a reconciled current official exempt-product list and exact product matching. CH10-U07's full current marijuana status/litigation/product-authority scope was not exhaustively reviewed. The amended MATE pharmacy-school curriculum route remains a specifically disclosed implementation/eligibility question, not a presumed exemption. State authority, full USP text, all-adopter PDMP/transfer/refill/label evidence, and complete REMS program instructions remain as recorded in the other baseline HOLD rows.

The general legal-category, scheduling, MATE and Drug Facts lessons should not be withheld merely because these narrower or broader evidence holds remain. Equally, the new lessons must not be used to claim those unresolved branches have been verified.

