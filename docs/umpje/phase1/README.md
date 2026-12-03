# UMPJE Phase 1A — Federal controlled-substance foundations

Status: **DRAFT / AUDIT_PENDING**  
Author source check: 2026-12-03  
Language: English  
Matrix: [Phase 0](../coverage-matrix.json) (unchanged)

This first production batch covers federal prescription validity, controlled prescribing, refills/partial fills, transfers, inventory/records, and theft/loss. It is not a complete treatment of any of the six chapters. Each record uses the UMPJE namespace and references a Phase 0 learning unit. No MA bank or public site is changed.

## Deliverables

| Chapter | Guide | Author-checked rule records | Units touched | Draft SBAs |
|---|---|---:|---:|---:|
| 09 | [Prescription Validity](chapter-09.md) | 6 | 6 | 3 |
| 11 | [Controlled Substance Prescribing](chapter-11.md) | 10 | 8 | 3 |
| 12 | [Filling, Refilling and Partial Filling](chapter-12.md) | 8 | 7 | 3 |
| 13 | [Prescription Transfers and PDMP](chapter-13.md) | 4 | 4 | 3 |
| 22 | [Controlled Substance Inventory and Records](chapter-22.md) | 6 | 8 | 3 |
| 24 | [Theft, Loss and Drug Disposal](chapter-24.md) | 3 | 3 | 3 |
| Total | | 37 | 36 | 18 |

- [Structured rules, questions, holds and progress overlay](phase1a.json)
- [Draft record schema](phase1a.schema.json)
- [Fail-closed draft validator](validate_phase1a.py)
- [Author structural check report](qa-phase1a.json)

## Progress semantics

- 36/300 curriculum units have at least one author-checked rule draft; **0 units completed**.
- 37 author source-checked rules; **0 independently audited, 0 released**.
- 18 original draft questions; **0 released**.
- 6 hold groups covering 32 identified units. A hold may coexist with partial federal coverage. The untouched unit list and the original matrix remain the authoritative backlog.
- Source as-of dates describe the displayed operative text, not the historical effective dates. Relevant 2023 amendment dates are documented for six records; remaining historical dates are unresolved. That and the required independent audit/adjudication prevent release.

## Hold register

- **H01 — Telemedicine and controlled prescribing.** Check the operative federal telemedicine rule and any temporary extension, including applicability and end dates, before authoring. (1 units).
- **H02 — OUD treatment, methadone and buprenorphine.** Require a fresh current Part 1306/Part 1301 and applicable federal treatment-rule review. Do not import outdated waiver or emergency dispensing language. (2 units).
- **H03 — Prescription corrections and EPCS annotations.** Separate permitted annotation, transmission alteration, and substantive changes; verify current federal guidance and identified state rules. (4 units).
- **H04 — State-law and unresolved mixed-scope rules.** No national numerical claim or assertion of majority-state practice without enacted state evidence. Federal facts in this batch do not settle state-specific rules. (15 units).
- **H05 — Discrepancy handling, disposal and hazardous waste.** Review current Parts 1304 and 1317 plus applicable EPA and state provisions; do not equate reverse distribution, ultimate-user collection and destruction. (8 units).
- **H06 — Complete transaction record and reconciliation duties.** Additional section-by-section review of receipt, distribution and disposition rules required. (2 units).

## Next production batch

Phase 1B: Chapters 10 (schedules, classification and nonprescription sales), 21 (DEA registration and powers of attorney), 23 (ordering and receipt), remaining Chapter 24 disposal and collection rules, and remaining federal pieces of Chapters 9, 11–13 and 22. Recheck dated legal changes, including telemedicine/OUD rules. Build state evidence separately. No publication until current-hash legal/realism reviews and final adjudication are complete.

## Validation and release boundary

The draft validator checks structure and deliberately rejects release claims. It is not an independent legal audit or a full release system. The rule content is not a released canonical rule set; semantic hash generation and independent adjudication infrastructure are required before a released status is possible. Chapter files are review artifacts, not public site output. No actual examination questions or recalled materials are used.

## Phase 1A-QA (2026-12-03)

[Second-pass review ledger](audit/PHASE1A_QA.md) · [Verification Standard v1.1](../VERIFICATION_STANDARD_V1_1.md). The 37 rule records and 18 draft question keys were re-examined, with revisions synchronized to the study guides. No independent review or release. The original author QA file remains historical evidence.

## Phase 1B — first production batch (2026-12-03)

[Phase 1B-B1 draft packet](phase1b/README.md). Separate namespace continuation; Phase 1A baseline and independent audit status unchanged. 32 new rule drafts, 21 new question drafts; no release.

## Owner-approved Study Preview (2026-12-03)

[Author disposition of independent audit](audit/PHASE1A_PREVIEW_ADJUDICATION.md) · [v1.2 preview policy](../VERIFICATION_STANDARD_V1_2.md). Known material findings corrected or isolated for narrow read-only notes. All original question and final release flags remain blocked. Preview route: `/umpje/`.
