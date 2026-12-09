# F3 DEA exact-draft independent delta review

Review date: December 9, 2026 (America/New_York). Reviewed by the independent legal reviewer after separate author drafting. Public baseline: `0f1c4b1086fd3ba098f711d885bfca1b1a0875a7`. Research baseline supplied for the round: `3f567813a90ffd59f178e794e25b590b3125921e`.

## Final bounded disposition

| Frozen objective | Frozen scope | Independent exact-draft result |
|---|---|---|
| UMPJE-CH21-U03 — Separate registration requirements and location exceptions | FEDERAL | **PASS** |
| UMPJE-CH21-U05 — DEA number structure and verification limitations | FEDERAL | **PASS** |

**Required repairs: none.** These recommendations apply to the exact drafts identified below. They resolve the two frozen federal objectives without changing their scope. They do not approve all of Ch21, the whole guide, state-law overlays, research-personnel or treatment-program operating objectives, the separate LTCF objective, or formal release. The reviewer made no public-page or ledger edits.

## Exact reviewed content

| File in both staged variants | Bytes | SHA-256 |
|---|---:|---|
| site/umpje/chapter-21.html | 50,137 | `b59e3da3407b98993c81a7775cbbe5419166b67574ad8c7b87e50216c42a30c8` |
| site/umpje/appendix-a01.html | 41,686 | `e957da3056216687400b3bfec4679089f7ac1fb85388ad862e9e5a2a29ee8258` |

Both `f3-staged-main` and `f3-staged-research` were independently hashed and contain identical bytes for these files. The original baseline copies were already matched to exact GitHub blob SHAs. Baseline A04 was read for relevant consistency in the source review; no A04 edit is needed.

Review locations: Ch21 `#UMPJE-R-0048`, existing nearby registration material, `#v4-02c-05`, new `#dea-locations-f3-21`, `#ems-registration-21`, new `#ems-first-delivery-f3-21`; A01 new `#A01-EMS30`. The preceding source review and follow-up statutory check are recorded in `f3-dea-source-review.md` and `f3-dea-source-review.json`.

## U03 findings

| Claim group | Result and reason |
|---|---|
| General rule and prescribing-only office | PASS. Existing principal-location rule and same-state, no-stock, no-regular-administration/other-dispensing conditions remain intact. |
| Warehouse and sales office | PASS. New text limits warehouse eligibility and names the referenced carrier/warehouseman categories without creating patient-dispensing permission. The sales-office stock/sample and sales-order distribution limits are present. |
| Freight facility | PASS. Required documented notice, relevant SACs, operational particulars and approval are retained. The SAC's response period is distinguished from automatic approval. |
| Veterinary nonprincipal site | PASS. Registered veterinarian, ordinary practice, licensing in the destination state and nonprincipal-site conditions are present. No general second-office exemption is created. |
| EMS designated stationhouse | PASS. The correct agency, stationhouse designation, online name/address notice, 30-day first-delivery trigger and registered-origin route are explicit. The appendix repeats the same conditions and trigger. |
| Mobile OTP | PASS. The row is limited to the applicable treatment registrant; written notice, explicit approval before operation, same-state boundary and applicable mobile operating/security limits are preserved. |
| Related research sites | PASS. Same city or county and common institutional control are cumulative conditions. All research/storage/administration sites require prior identification/notice. The separate researcher-personnel clock is not imported. |
| LTCF automated dispensing | PASS. Each operating retail pharmacy's separate registration at each LTCF is distinguished from the fee exemption. |

The regulatory checks use [21 CFR 1301.12(a), (b)(1)–(5), (c)](https://www.ecfr.gov/current/title-21/section-1301.12), [1301.20(a)–(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301/subject-group-ECFR0f5a129834f0129/section-1301.20), [1301.13(e), including (e)(4)](https://www.ecfr.gov/current/title-21/section-1301.13), and [1301.27](https://www.ecfr.gov/current/title-21/section-1301.27). Warehouse statutory-recipient references were separately checked against [21 USC 822(c)(2)](https://uscode.house.gov/us/usc/t21/s822/) and [957(b)(1)(B)](https://uscode.house.gov/us/usc/t21/s957/).

The statutory exceptions use [21 USC 822(e)(3)–(4)](https://uscode.house.gov/us/usc/t21/s822/). The research-site effective date is supported by [Pub. L. 119-26 §§3(c), 7(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ26/html/PLAW-119publ26.htm). The source review separately records the mobile statute, retroactive cross-reference correction, and original regulatory effective dates. None is treated as a future-2027 permission.

The author's additional sentence that this EMS route does not permit distributor shipment directly to an unregistered stationhouse was independently checked against the final rule's designated-location explanation. That explanation expressly distinguishes delivery to the registered agency/hospital from subsequent agency delivery to a designated site: [91 FR 5216, discussion III.C](https://www.govinfo.gov/content/pkg/FR-2026-02-05/html/2026-02288.htm). This is an affirmative source check of the new sentence, not an inference merely from the omission of distributor language in §1301.20(b).

## U05 findings

The entire existing “DEA number verification” subsection, from its heading to the following heading, is byte-identical to the source-reviewed baseline. SHA-256 of that HTML subsection: `c23feafe5dd2044799e022e57abcce516d7ba2e8c7f2965232aab739182aa43c`.

PASS carries forward the completed independent visual inspection of printed pages 43–44 of the official [2022 DEA Pharmacist's Manual](https://www.deadiversion.usdoj.gov/GDP/%28DEA-DC-046R1%29%28EO-DEA154R1%29_Pharmacist%27s_Manual_DEA.pdf), together with the current [DEA validation-tool listing](https://www.deadiversion.usdoj.gov/drugreg/registration.html), [institutional suffix/list rule](https://www.ecfr.gov/current/title-21/section-1301.22), and [superseded X-waiver qualification](https://www.deadiversion.usdoj.gov/faq/buprenorphine-faq.html). The author has not converted historical format guidance into an exhaustive current prefix catalogue, actual credential validation, or proof of prescribing authority.

## Consistency and preservation checks

All existing Ch21 and A01 IDs remain. Ch21 adds two IDs; A01 adds one. No duplicate IDs were found in these two drafts. The existing Ch21 recall sections are byte-identical. The full baseline-to-draft differences are the location table/cross-references, EMS paragraph/source label and A01 memory row; the unrelated state comparison and other teaching sections remain unchanged.

These are targeted content-preservation checks, not a claim of a complete site-wide link, mobile, deployment or CI audit. No actual prescriber or facility credential was authenticated. Source currency and visual-evidence hashes are retained in the preceding source report. Publication and cumulative objective adjudication remain separate author actions.
