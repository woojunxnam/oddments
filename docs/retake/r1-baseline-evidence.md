# R1 — required-information tables and baseline item packet

Date: 2026-12-11. Parent: a6e09a9a59c6576ff577ec20e2d4a5283c832aab. This batch constructs an initial rule ledger, not a full source-family inventory or a final legal audit. The 60 original fixed screening items are tagged to distinct rule IDs and all 22 January 2027 competency codes; 10/10/20/20 across the four areas. They are not actual recalled exam items or a model of adaptive MPJE scoring. Earlier guides/labeling practice may teach the same rules; new stems do not guarantee a learner's prior knowledge is unseen. Separate final holdouts still planned.

## Source checks
- CE: 247 CMR 4.00 (MA regulation); https://www.mass.gov/doc/247-cmr-4-personal-registration-renewal-continuing-education-requirement/download; 2017-01-13
- TECH: 247 CMR 8.00 (MA regulation); https://www.mass.gov/doc/247-cmr-8-pharmacy-interns-and-technicians/download; Verify current consolidated provision before exam
- PRACT: 247 CMR 9.00 (MA regulation); https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download; 2024-12-06
- LIC: 247 CMR 6.00 (MA regulation); https://www.mass.gov/doc/247-cmr-6-licensure-of-pharmacies/download; 2025-04-25
- FORMAT: 105 CMR 721.000 (MA regulation); https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download; 2024-09-27
- VAX: Board/DCP/Immunization Policy 2023-02 (MA joint policy); https://www.mass.gov/doc/2023-02-vaccine-administration-pdf/download; Common provisions in retrieved 2023 and 2025 revised renditions; see evidence
- S21: M.G.L. c.94C §21 (MA statute); https://www.mass.gov/info-details/mass-general-laws-c94c-ss-21; Current consolidated text, checked 2026-12-11
- S23: M.G.L. c.94C §23 (MA statute); https://www.mass.gov/info-details/mass-general-laws-c94c-ss-23; Current consolidated text, including July 1, 2024 amendment
- DEA6: 21 CFR Part 1306 (Federal regulation); https://www.ecfr.gov/current/title-21/chapter-II/part-1306; Current eCFR checked 2026-12-11
- DEA4: 21 CFR 1304.11 (Federal regulation); https://www.ecfr.gov/current/title-21/chapter-II/part-1304/section-1304.11; Current eCFR checked 2026-12-11
- DEA5: 21 CFR Part 1305 (Federal regulation); https://www.ecfr.gov/current/title-21/chapter-II/part-1305; Current eCFR checked 2026-12-11
- DEA1: 21 CFR 1301.76 (Federal regulation); https://www.ecfr.gov/current/title-21/chapter-II/part-1301/section-1301.76; Current eCFR checked 2026-12-11
- LOSS: Board Policy 2026-01 (MA Board policy); https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download; 2026-03-26
- PPPA: 16 CFR 1700.14 (Federal regulation); https://www.ecfr.gov/current/title-16/chapter-II/subchapter-E/part-1700/section-1700.14; Current eCFR checked 2026-12-11
- OTC: 21 CFR 201.66 (Federal regulation); https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-201/subpart-C/section-201.66; Current eCFR checked 2026-12-11

Opened the live NABP pre-March outline. Inspected current 247 CMR 9 text and screenshots of pages 5, 10, 13 and 14 (zero-index); 247 CMR 6 p.0; Board Policy 2026-01 p.0; 105 CMR 721 p.1. 247 CMR 4 and 8 PDF text was retrieved; screenshot calls for 4 p.1 and 8 p.4 failed. The vaccine policy text displayed a September 2025 revision while page image displayed a September 2023 revision; the two personnel/supervision rules used are common to both. No current vaccine product/age/interval rule is tested from the mismatched versions. For CE questions the ordinary scope is explicit and exceptions/specialty requirements excluded; latest indexed CE policy confirms annual/general limits. Federal eCFR sections were inspected in current part/section text; Form 222 direct section open failed but Part 1305 text contained the exact relevant subsections. State statutes were reviewed on Mass.gov's current consolidated pages. The official rule text, not prior study notes alone, controls this batch.

Excluded disputed continuity and CII/III multidrug packaging combined application, full USP and unclear state/federal boundary decisions. No independent blind reviewer or external expert was run for the 60 items. Answer options and explanations are author-checked; validation of counts/keys/coverage is structural only. Future independent review must separately consider distractors and effective dates.

## Ledger
`site/retake/diagnostic-data.json` contains 60 stable decision IDs, exact source/subsection and scope, actor, rule, trap, review status and one assessment item each. `master-tables.html` is the generated initial rule reference from this packet, plus a document-comparison introduction. Do not change a rule ID to fix wording; update the affected packet version and preserve historical attempts. Existing 10-question labeling set and 82 recall prompts are untouched.

Assessment UI and independent readiness evidence remain separate from content authoring. Build and browser tests, public deployment and independent legal audit must be recorded based on actual observations.

## Interface and in-memory validation

Baseline route uses a separate storage key oddments.mpje.retake.diagnostic.v1, version-specific packet fingerprint, append-only submitted answers, three blocks with pause/resume, exact-match SATA, confidence rating and post-completion review links. 11 pure-function assertions passed in the authoring environment (incomplete/invalid input, restore, conflict/revision rejection, full score, confidence review, denominators and immutable completion). The set has 34 direct and 26 short application items, rather than claiming an official ratio. Actual browser/public QA is separate. Navigation integration follows in next commit.

## Focused QA added

Dedicated existing retake workflow now also validates the 60-item packet and source-table consistency; tests delayed grading, exact SATA, confidence, conflicts, version mismatch, completion, 20-item block pauses, reload/restore, blocked storage, isolated namespaces, and three viewport widths using synthetic answers. No learner answers used. Do not record PASS before inspecting actual workflow results.

## Later workflow observation (December 11, 2026)
The R1 dedicated retake QA run [48822247418](https://github.com/woojunxnam/oddments/actions/runs/48822247418) returned completed/success. This is workflow evidence only, not an independent legal audit or proof of public deployment.
