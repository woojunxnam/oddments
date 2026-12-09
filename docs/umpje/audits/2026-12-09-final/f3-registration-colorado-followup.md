# F3 — DEA registration and Colorado PDMP reporting HOLD follow-up

**Reviewed December 9, 2026 (America/New_York). Decision: retain Study Preview; formal whole-guide approval remains HOLD.**

Public parent: `0f1c4b1086fd3ba098f711d885bfca1b1a0875a7`. Research parent: `3f567813a90ffd59f178e794e25b590b3125921e`. Each branch is updated from its own parent. This continuation resolves selected existing blockers; it creates no new curriculum or question-bank work.

## Adjudication

| Unit | Before | F3 result | Evidence boundary |
|---|---|---|---|
| UMPJE-CH21-U03: separate registration and location exceptions | HOLD | PASS | Frozen FEDERAL objective; current regulatory and statutory exceptions and exact final teaching reviewed independently. |
| UMPJE-CH21-U05: DEA number structure and verification limitations | HOLD | PASS | Existing edition-qualified teaching retained. Official manual pages visually inspected independently and by the author; format does not authenticate a registration or prescription. |
| CS-PDMP-001 / Colorado | HOLD | AUTHOR_SOURCE_REVIEW_CONDITIONAL | One reporting-evidence cell, `core_approval=false`; scheduled December 16 adopter only. No cross-state objective promotion. |
| CH13-U07–U10 | HOLD | HOLD | Reporting, query, access and jurisdiction coverage still have residual blockers. |

The [cumulative objective overlay](f3-objective-adjudication.json) applies five overrides to the unchanged historical 68/232 register: the three F2 decisions plus these two F3 decisions. Current totals are **73 bounded PASS / 227 HOLD / 0 REVISE = 300**. There are **298 unchanged objective dispositions compared with F2**. No canonical `verified_complete` or formal-release flags change. Independent AI sessions are distinct review passes, not external professional certification.

The research ledger changes exactly one of 1,274 cells: **698 conditional / 206 HOLD / 370 PENDING**, comprising **694 operational + 4 scheduled conditional**. The reporting pool is 12 operational conditional, one scheduled conditional (Colorado), and one HOLD (Rhode Island). These are legal-evidence counts, not teaching completion, probability of passing, or nationally approved rules. The [Colorado delta](f3-colorado-delta.json) confirms all other 1,273 cells are unchanged, including their approval-field presence/absence. No cell has `core_approval=true`.

## Federal teaching repaired and checked

Chapter 21 now separates the ordinary per-location rule from narrow exceptions. Its [location table](https://woojunxnam.github.io/oddments/umpje/chapter-21.html#dea-locations-f3-21) covers storage warehouses, sales offices, same-state prescribing-only offices, freight-forwarding facilities, EMS stationhouses, offsite veterinary practice, mobile OTP components and qualifying research sites. The LTCF automated-dispensing discussion distinguishes an additional registration from a registration-fee exemption.

Two superficially similar 30-day rules have different actors and triggers:

| Rule | Actor and trigger | Boundary |
|---|---|---|
| EMS stationhouse | Registered EMS agency notifies DEA at least **30 days before the first delivery** to its designated unregistered stationhouse, providing name and physical address through DEA's online system. | Transfer is from the agency's registered location. Do not infer direct distributor shipment to an unregistered stationhouse. |
| Freight-forwarding facility | Relevant DEA SAC responds to the documented request within **30 days after confirmed receipt**. | Written notices and approval are required; expiration of the response period does not grant automatic approval. |

[A01's matching memory row](https://woojunxnam.github.io/oddments/umpje/appendix-a01.html#A01-EMS30) carries the EMS clock and cross-link. The research-site exception requires sites in the same **city OR county**, under the same institution, organization or agency's control, and notice in the application or before the activity. It has no borrowed 30-day site-notice clock. Pub. L. 119-26 made this amendment effective July 16, 2025 regardless of implementing-rule finalization. Mobile OTP operation has its own same-state and prior explicit written-approval conditions.

For U05, the original DEA manual page was read visually rather than relying only on extracted text. The current paragraph remains byte-identical: the cited 2022 manual explains the two-letter/seven-digit format and its qualified examples. A plausible number or matching format is not proof of active registration, permitted schedules, state authority or a legitimate prescription. No real registrant was authenticated in this review, and no checksum shortcut or historical X-waiver requirement is added.

Primary authorities checked: [21 CFR 1301.12](https://www.ecfr.gov/current/title-21/section-1301.12), [1301.13(e)(4)](https://www.ecfr.gov/current/title-21/section-1301.13), [1301.20(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301/subject-group-ECFR0f5a129834f0129/section-1301.20), [1301.27](https://www.ecfr.gov/current/title-21/section-1301.27), [21 USC 822](https://uscode.house.gov/us/usc/t21/s822/), [957](https://uscode.house.gov/us/usc/t21/s957/), [Pub. L. 119-26 sections 3(c) and 7(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ26/html/PLAW-119publ26.htm), [2026 EMS final rule](https://www.govinfo.gov/content/pkg/FR-2026-02-05/html/2026-02288.htm), [DEA Pharmacist's Manual, printed pp.43–44](https://www.deadiversion.usdoj.gov/GDP/%28DEA-DC-046R1%29%28EO-DEA154R1%29_Pharmacist%27s_Manual_DEA.pdf), and [DEA registration portal](https://www.deadiversion.usdoj.gov/drugreg/registration.html). Individual source dates, the EMS April correction and edition boundaries are in the [independent source review](f3-dea-source-review.md) and [exact-draft review](f3-dea-delta.md).

## Colorado reporting: current source chain and distinct clocks

The old historical version 11189 could not support a current deadline. Review now joins the official **August 21, 2026 compilation (version 12670)**, the **November 30, 2026 effective amendment**, and **2026 CRS Title 12**. The November amendment changes Rule 23.00.20's program retention provision; it does not replace the reporting/correction/exemption provisions inspected here. Version 12670 is not mislabeled as a fully consolidated November rule. Official eDocket/Register checks are documented in the [source report](f3-colorado-source-review.md).

| Reporting decision | Bounded Colorado rule |
|---|---|
| Covered drugs | Colorado Schedule II–V within the statutory reporting scope; **testosterone prescriptions are excluded**. This is a PDMP exception, not a scheduling change. |
| Ordinary nonexempt outlet report | Daily, by the outlet's **next regular business day**. |
| Zero report | An open business date with no reportable transactions uses the same next-business-day deadline, subject to the qualifying exemptions. |
| PDMP/prescriber-identified error | Acknowledge and resubmit within **10 business days after notice**. |
| Qualifying hospital outpatient supply exceeding 24 hours | Report by **the end of the following day**; do not substitute the ordinary business-day clock. |
| Never-dispense exemption | Required attestation and renewal reaffirmation; initial specified form within **14 days after receiving** the OSP registration or DEA license, as applicable. This is not a reporting grace period. |
| No automation | A Board waiver must actually be granted. A request by itself does not excuse reporting. |

Hospital/EMS and limited-supply conditions, solely qualifying IRB/FDA investigational interventional research, attestation and waiver boundaries remain explicit. A prescriber-query technical-failure provision is not an automatic dispensing-reporting extension. Colorado stays scheduled for December 16; none of its separate access/query, transfer or initial-fill HOLD cells is promoted.

Chapter 13's [closed optional state-reference detail](https://woojunxnam.github.io/oddments/umpje/chapter-13.html#co-pdmp-f3-13) and A07 agree. State-specific clocks remain outside national numeric memorization.

Primary sources: [SOS compilation version 12670, Rule 23.00.10/.30/.50/.90](https://www.sos.state.co.us/CCR/GenerateRulePdf.do?fileName=3+CCR+719-1&ruleVersionId=12670); [eDocket 2026-00396](https://www.sos.state.co.us/CCR/eDocketDetails.do?trackingNum=2026-00396); [adopted amendment](https://www.sos.state.co.us/CCR/Upload/AGORequest/AdoptedRules02026-00396.docx); [official 2026 CRS index](https://content.leg.colorado.gov/agencies/office-legislative-legal-services/2026-crs-titles-download) and [linked Title 12 §§12-280-402–404, 407–408](https://olls.info/crs/crs2026-title-12.htm). The testosterone exclusion's May 23, 2025 effective date appears in the statutory source notes. [Independent final delta](f3-colorado-delta.md).

## Exact candidate and technical verification

Only five public pages change: Chapter 21, Chapter 13, A01, A07 and index. Research-specific Chapter 13 and index content is preserved on that branch. A04 needs no change. The frozen 272 question drafts, original MA notes/banks, existing recall questions and canonical release flags are preserved.

The [final static QA](f3-static-qa.md) verifies the 43-asset F2 baseline and checks all **40 HTML pages, 1,652 internal links, 279 scroll-wrapped tables and 190 asset references**. All **1,565 prior IDs, 189 MA disclosure blocks and 146 recall sections** survive unchanged. No static errors were found. External URLs are inventoried, not claimed HTTP-healthy; this is not complete accessibility, browser interaction or legal certification.

| Public file | Main SHA-256 | Research SHA-256 |
|---|---|---|
| chapter-21.html | `b59e3da3407b98993c81a7775cbbe5419166b67574ad8c7b87e50216c42a30c8` | Same |
| appendix-a01.html | `e957da3056216687400b3bfec4679089f7ac1fb85388ad862e9e5a2a29ee8258` | Same |
| chapter-13.html | `55ffa80cd53a453d627d71453763abbdf5568bdffa568319a02a657b629ed753` | `63bf275bdaf62e516f285b78562c1b9542e43cb814d0e7388be18d0433ab7045` |
| appendix-a07.html | `84c67d6fb1c670fd4b00f339b040cd9c80c6cd0f8cc764331c7ea443058d0580` | Same |
| index.html | `d97cb8f7cdaa5dfc56ce6031c64352b68be7a30501d70fbd4f398b03e8d531ac` | `dee9544d19fbc7f9c887bd9e26f75a4f766c4cad29dd8de275f25b0a1fd2b15c` |

Research ledger SHA-256: `c471481af334e5ee29802c84408b38271927230928d8211f8bb86c2cfe59eb7a`. Exact reviewed hashes are binding; source changes require a relevant delta check.

## Publication and remaining gates

[Archived F2 publication/mobile observations](f2-publication-mobile.md) concern the parent commit only: its Pages deployment and exact 43-asset publication step succeeded; the four actual 390×844 captures cover only top viewports. They do not certify F3's newly changed pages or full mobile interaction. [F3 publication record](f3-publication.json) tracks the post-commit check separately.

Remaining acceptance gates are **227 objective HOLDs**, unresolved current cross-state scope, authorized current full USP text and independent technical adjudication, broader mobile/interaction checks, and current applicable CI/publication verification. Formal whole-guide and question release remain HOLD. The existing [final acceptance register](../../FINAL_ACCEPTANCE.md) is the single remaining-work register.
