# Independent operations delta review — December 9, 2026

## Decision

**The three reported correction sets are resolved within the reviewed boundaries.** This review accepts the specified local repairs; it does not approve the whole book or establish publication or deployment.

The pinned baseline remains **14 PASS / 4 REVISE / 83 HOLD**, covering all 101 assigned objectives. Applying this narrow delta produces **15 PASS / 0 REVISE / 86 HOLD**. Only four objectives received a new decision; the other 97 retain their baseline decisions. In particular, none of the original 83 HOLD objectives is promoted.

Public baseline: `1078840f63bc3aea2a7afcbfb76fb493bec8434d`. Research baseline: `61aa3b90784a778e232a0c938b8da3739a9130bf`. The candidate is the local snapshot identified by the SHA-256 values below, not a claimed new repository commit. Review date: December 9, 2026, America/New_York.

## Correction decisions and remaining boundaries

| Objective | Baseline | Delta | Finding |
|---|---|---|---|
| UMPJE-CH21-U09 — MATE training and exemptions | REVISE | **HOLD** | Expanded eligibility teaching and links are acceptable. The pharmacy-school graduate route remains unresolved under the amended statutory curriculum wording. |
| UMPJE-CH23-U07 — Pharmacy-to-practitioner distribution | REVISE | **HOLD** | Practitioner-distribution security scope is corrected. Full independent verification of the exemption criteria and state boundaries remains incomplete. |
| UMPJE-CH23-U09 — Suspicious orders / trading partners / DSCSA | REVISE | **HOLD** | The omitted practitioner bridge is corrected. The separate DSCSA and state-law branches remain incomplete. |
| UMPJE-CH28-U02 — Federal EPCS system requirements | REVISE | **PASS** | The chapter now states the signing factors and provider audit/certification schedule with adequate sources and actor distinctions. |

### OPS-01: practitioner-distribution bridge — resolved

Reviewed Chapter 23 anchors: `UMPJE-R-0061`, `UMPJE-R-0390`, `v4-02c-07`, and the `gap-c2-23-essentials` navigation/summary copy. They now explain that §1301.76(c) incorporates §1301.74(a), (b), and (e) for practitioners using the listed distribution routes. The wording identifies recipient verification, suspicious-order duties and carrier/warehouse precautions, including the qualifying pharmacy-stock-transfer situation. It also preserves the distinction from ordinary dispensing to a patient and from DSCSA obligations.

The correction is supported by [21 CFR 1301.76(c)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301/section-1301.76) and [21 CFR 1301.74(a), (b), (e)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301/section-1301.74), independently read on December 9 with eCFR currency through December 7, 2026. The baseline source gap for the complete §1307.11 conditions and the incomplete state/DSCSA branches are not removed by this repair.

### OPS-02: MATE eligibility teaching — resolved for the bounded lesson

Reviewed Chapter 21 `UMPJE-R-0081`, `v4-02c-05`, and Appendix `A01-19`. The new table identifies the physician certification alternatives, qualifying training, the five-year recent-graduate window and eight-hour curriculum requirement. The lesson distinguishes physician and nonphysician pathways, preserves the June 27, 2023 first-applicable-registration/renewal and one-time boundaries, and points readers to the operative statute rather than relying on the older FAQ alone.

The new limitation accurately identifies the pharmacy-school addition alongside the retained physician-assistant/advanced-practice-nursing curriculum language. It does not infer an automatic PharmD exemption. This is appropriate teaching of an unresolved boundary. Because the complete objective includes applicable registrant exemptions, the whole objective remains HOLD until sufficient authoritative support resolves that route; this is not a remaining defect in the corrected bounded explanation.

Primary support: [21 USC 823(m)(1)–(4), official OLRC text](https://uscode.house.gov/us/usc/119-124/t21/s823/), independently read December 9, 2026, with relevant amendments under Pub. L. 119-44 of December 1, 2025. The [current OLRC target](https://uscode.house.gov/us/usc/t21/s823/) resolves and displays laws through Pub. L. 119-154 of December 2, 2026. That final target check verified its header and reachability; it is not represented as a separate full reading of every amended subsection. The [DEA 2023 MATE FAQ](https://www.deadiversion.usdoj.gov/faq/MATE_Act_faq.html) remains useful historical agency guidance, but it does not incorporate all later statutory category changes.

### OPS-03: EPCS authentication and audit cadence — resolved

Reviewed Chapter 28 `v41-operations-28`. The amended table now states two of the three practitioner-signing factors—knowledge, biometrics and possession of a qualifying separate hard token—and distinguishes those factors from pharmacy permissions. It states the application provider's independent third-party audit or DEA-approved certification requirement before use, on relevant functionality changes, or every two years, whichever occurs first. The existing archival and noncompliance handling remain appropriately separated.

Primary support: [21 CFR Part 1311, Subpart C](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-C), particularly §§1311.115 and 1311.300, independently read December 9, 2026, with eCFR currency through December 4. PASS applies to this bounded federal system objective. State mandates and downtime exceptions retain their separate objective dispositions.

## Exact candidate and verification

| Candidate file | SHA-256 |
|---|---|
| `site/umpje/chapter-21.html` | `7cff1717e6ec69beebb975f3a1974c6a9bbbbe8caf57267074537ae062757f0b` |
| `site/umpje/chapter-23.html` | `5e5254d12d86d81e04b5a82663350e9ae71e90b428da9992cc23cfb345becb32` |
| `site/umpje/chapter-28.html` | `804a9586a60cd3d67b1ba68a28844a8eeb7bb9c812c3912f676b3c981b6db51b` |
| `site/umpje/appendix-a01.html` | `59e11cba6ca1115d252e8ac9c31e7b0b4fafdb6acb9ed9d505fd71599ff261de` |

Read the visible-text diffs for all four files and confirmed that the saved candidate bytes match the root working files. All correction anchors exist. The Chapter 21 internal route-table link and A01-19 link target are valid. The combined disposition set contains 101 unique objective IDs. Baseline files remain unchanged.

A01-32's HIPAA timing revision appears in the Appendix A01 diff but is outside this operations delta acceptance. Chapter 11's crosslink belongs to the controlled-substances review. No remote edits, commits, questions, deployment claims or new whole-book approval were made.

## Files

The machine-readable companion records each correction resolution, the four objective changes, all 101 dispositions after applying the delta, the remaining HOLD boundaries, exact candidate hashes and source-verification limitations. The original baseline JSON, Markdown and TSV remain the authoritative record of the pinned public version.
