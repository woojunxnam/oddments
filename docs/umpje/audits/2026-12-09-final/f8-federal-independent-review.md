# F8 independent federal source and draft review — Chapters 23 and 24

Review date: 2026-12-10 (America/New_York). Reviewer: separate AI session `/root/f7_federal_validation`. This is an independent source/draft review of the specified teaching, not external professional certification, formal guide approval, canonical packet release, or question-bank approval.

## Final exact-draft result

**ACCEPT / bounded PASS for all seven listed FEDERAL objectives after the corrections were read back on both branches.** The final section below supersedes preliminary correction recommendations. The separate JSON record contains exact SHA-256 hashes and objective-specific decisions. No state, canonical-release or question-bank release approval was granted.

## Fixed scope and inputs

- Public source commit: `1c45c80812f1d6776e5cc6834739edf31d51ea10`.
- Compared with preceding public commit `6d923504ba5965abf20318dd1cccc4ebfc298019`; fetched the four predecessor pages rather than assuming the F7 change log was complete.
- Read current Chapter 23, Chapter 24 and Appendix A04, the F7 audit note, authoring/verification policy, Study Preview policy v1.2, and the unchanged curriculum matrix.
- The seven objectives below were already classified **FEDERAL** in `coverage-matrix.json` and `LEGAL_COVERAGE_MATRIX.md`. This review does not change their scope. State overlays remain separate, including all unresolved loss, disposal, recordkeeping and distributor permissions.
- Chapter 22 review was handed to the inventory reviewer to avoid duplicate work.
- Current eCFR pages generally displayed currency through December 8, 2026; §§1301.74 and 1300.05 displayed through December 7. Operative sections, not future-effective notices, were applied.

## Preliminary federal objective decisions

| Objective | Primary authority and checked decision | Decision before final correction readback |
|---|---|---|
| UMPJE-CH23-U06 — III–V purchasing records and supplier eligibility | §§1304.21(d), 1304.22(a)(2),(c), 1301.13(e), 1301.76(c), 1307.11. Actual transaction dates, quantities, drug/form, supplier/recipient information and absence of a Form 222 requirement are supported. | Add an explicit supplier-authorization sentence; then accept within unchanged federal scope. No national state wholesale approval. |
| UMPJE-CH23-U07 — pharmacy-to-practitioner distribution | §1307.11(a)–(c), §1301.76(c), §1301.74(a),(b),(e). Recipient registration, both-party records, I–II order forms, calendar-year numerator/denominator, exactly-5% ceiling, anticipated-excess registration, registered LTCF ADS exclusion and security bridge all match the source. | Source and current teaching ACCEPT. |
| UMPJE-CH23-U08 — business/stock transfer | §1301.52(d)–(e). Prior notice, content, waiver, no-objection condition, transfer-date final/initial inventory, copies, I–II forms, transfer of records, prior accuracy versus custody and final/initial reports all supported. | Add the prescribed notice delivery method; then accept federal scope. |
| UMPJE-CH24-U02 — discovery, notice and Form 106 | §1301.76(b), separately §1301.74(c). Written Field Division notice within one business day and electronic Form 106 within 45 days after discovery are distinct clocks. No invented investigation grace period or fixed pill threshold. | Source and current teaching ACCEPT. |
| UMPJE-CH24-U06 — registrant stock versus ultimate-user disposal | §§1317.05, 1317.15, 1317.30, and existing collector material. Pharmacy stock, lawful patient collection, authorized decedent-property handler and LTCF-only route are distinguished. Practitioner pickup restrictions are retained in the underlying teaching. | Source and current teaching ACCEPT. |
| UMPJE-CH24-U07 — Form 41 and destruction documentation | §1304.21(e), §1317.05(a)(4)–(5), §1317.95(c)–(d), DEA Form 41 instructions. Actual destruction/causing destruction differs from transfer; assistance application is distinct from ordinary retention; B(1)/B(2), witnesses, date/place/method, two-year retention and qualified administration-residue exception verified. | Current federal teaching supported. Spell out the no-identifier law-enforcement package fields and distinguish old canonical packet adjudication. |
| UMPJE-CH24-U09 — non-retrievable, witnesses, records | §§1300.05(b), 1317.90, 1317.95(a)–(d), 1304.21(e). Four transport/destruction routes, employee duties through endpoint and appropriate destruction record are supported. | Add a plain definition of non-retrievable before accepting the complete objective. |

These are evidence-based preliminary recommendations. Final exact-draft acceptance must identify and read the corrected files; this table alone does not assert that proposed edits were made.

## Corrections and exact suggested wording

1. **III–V supplier authority:** “For a Schedule III–V acquisition, the supplier must be authorized under DEA registration or a specific exemption to distribute that substance. Examples include an appropriately registered distributor or manufacturer, and a registered practitioner meeting the limited-distribution conditions in §1307.11. The absence of a Form 222 requirement does not authorize an otherwise unlawful supplier.” Cite §§1301.13(e), 1307.11 and the existing record provisions.
2. **Business-transfer notice:** replace generic “submits” wording with “submits in person or by registered or certified mail, return receipt requested,” under §1301.52(d). Keep the 14-day advance period, individual SAC waiver, required information and no-objection condition.
3. **Non-retrievable meaning:** “Non-retrievable means an irreversible change that makes the controlled substance unavailable and unusable for all practical purposes, so it cannot be transformed back into a controlled substance or controlled-substance analogue. Sealing a bag or moving stock to a waste area is not, by itself, that endpoint.” Cite §1300.05(b); the example is a direct application of the definition, not a claimed approved method.
4. **Form 41 law-enforcement collection material:** where a mail-back package or liner received from law enforcement lacks an identification number or marked size, record the law-enforcement agency's name and the size if known. Do not open the material. DEA Form 41 instructions B(2).
5. **Residue precision:** throughout any newly adjudicated text, preserve all conditions: dispensed for immediate administration at the practitioner's registered location; remaining after administration; cannot or may not be used further. A useful remaining dose in a multidose vial is not automatically within the exception.

## Canonical R-0063 — separate finding

Fetched `docs/umpje/phase1/phase1b/phase1b-b1.json` at the fixed public commit, blob `be1fe10812da70cd277d8df494508864459939e2`.

The R-0063 statement correctly specifies destruction under §1317.95(c)/(d), two employee witnesses, complete Form 41 and applicable laws. The rule remains `SOURCE_VERIFIED`, `AUTHOR_SOURCE_CHECK_ONLY`, with no audit IDs/adjudication and `release_eligible: false`; historical/public “held” labels are not equivalent to an independently adjudicated release.

Its exception says broadly that a remainder from immediate administration is instead recorded under §1304.22(c). That text should explicitly require the unusable/not-permitted-to-be-used-further condition in §1304.21(e). Do not promote the unmodified canonical rule or linked questions. An independent bounded public-teaching disposition may cite the corrected supplemental teaching while explicitly leaving canonical lifecycle and formal question release unchanged, as earlier bounded objective decisions did. This distinction must be visible in the audit record; it is not an all-state disposal approval.

## Source register

- [21 CFR 1304.21](https://www.ecfr.gov/current/title-21/section-1304.21): actual transaction dates; destruction records and administration-residue exception. Retrieval refs `turn878826123view2`, `turn652833067view0`.
- [21 CFR 1304.22](https://www.ecfr.gov/current/title-21/section-1304.22): dispenser receipt/distribution records; reverse-distributor receipt/return/destruction linkage. Refs `turn570970780view2`, `turn688457587view2`.
- [21 CFR 1301.13](https://www.ecfr.gov/current/title-21/section-1301.13): independent and coincident authorized activities. Ref `turn461313646view1`.
- [21 CFR 1307.11](https://www.ecfr.gov/current/title-21/section-1307.11): the bounded limited-distribution exemption. Ref `turn387348575view2`.
- [21 CFR 1301.52](https://www.ecfr.gov/current/title-21/section-1301.52): delivery method, advance notice, stock/records transfer and reporting. Refs `turn570970780view0`, `turn688457587view3`.
- [21 CFR 1301.76](https://www.ecfr.gov/current/title-21/section-1301.76): practitioner theft/loss and distribution-security bridge. Ref `turn570970780view1`.
- [21 CFR 1301.74](https://www.ecfr.gov/current/title-21/section-1301.74): recipient inquiry, suspicious orders, carriers and nonpractitioner loss reporting. Ref `turn189123706view0`.
- [21 CFR 1317.05](https://www.ecfr.gov/current/title-21/section-1317.05): registrant disposal and assistance. Ref `turn878826123view1`.
- [21 CFR 1317.15](https://www.ecfr.gov/current/title-21/section-1317.15): reverse distributor, 30-calendar-day destruction clock. Ref `turn201232867view2`.
- [21 CFR 1317.30](https://www.ecfr.gov/current/title-21/section-1317.30): lawful ultimate users, decedents and LTCFs. Ref `turn201232867view1`.
- [21 CFR 1300.05](https://www.ecfr.gov/current/title-21/section-1300.05): non-retrievable and employee definitions. Ref `turn189123706view1`.
- [21 CFR 1317.90](https://www.ecfr.gov/current/title-21/section-1317.90): destruction standard and applicable laws. Ref `turn201232867view3`.
- [21 CFR 1317.95](https://www.ecfr.gov/current/title-21/section-1317.95): four transport/destruction routes and witnesses. Ref `turn878826123view3`.
- [DEA Form 41 instructions](https://www.deadiversion.usdoj.gov/21cfr_reports/surrend/surrend.html): fields, no opening, witnesses, retention and ordinary non-submission. Refs `turn878826123view0`, `turn688457587view1`.

## Other bounded F7 finding passed to the Chapter 22 reviewer

The December 2 telemedicine final rule exists and is effective January 1, 2027: [91 FR 77660 / 2026-24421](https://www.govinfo.gov/content/pkg/FR-2026-12-02/html/2026-24421.htm), ref `turn420317783search2`. Its future-effective classification is supported. The separate-inventory sentence should retain the importer/exporter exception in §1304.11(e)(4). Chapter 22 final findings and decisions belong to the separate inventory review.

## Limits

No repository mutation, deployment, browser QA, external reviewer certification, state-core approval, USP approval or formal exam-bank release was performed by this reviewer. No copyrighted third-party study material was used. Current public teaching was compared against primary federal law and official DEA instructions; irrelevant historical and state-candidate rules were not promoted.


## Final correction readback — 2026-12-10

Read the completed `f8/main/` and `f8/research/` drafts after the author made the specified changes. The III–V supplier-authority paragraph, prescribed business-transfer notice method, non-retrievable definition, complete law-enforcement package/liner condition, and narrowed R-0063 residue exception all match the independently retrieved primary sources. Both branches contain the same corrected legal propositions.

| Objective | Final decision | Bounded finding |
|---|---|---|
| UMPJE-CH23-U06 | PASS — frozen FEDERAL scope | Current federal acquisition records and explicit supplier registration/exemption conditions are complete within the frozen federal scope. |
| UMPJE-CH23-U07 | PASS — frozen FEDERAL scope | Recipient authority, two-party records, I-II ordering, 5% calculation, anticipated excess, ADS exclusion and security bridge are supported. |
| UMPJE-CH23-U08 | PASS — frozen FEDERAL scope | Prescribed notice method, timing/waiver, contents, no-objection condition, stock inventory, record custody and applicable reporting are supported. |
| UMPJE-CH24-U02 | PASS — frozen FEDERAL scope | Discovery-based written initial notice and electronic Form 106 clocks are clearly distinguished and supported. |
| UMPJE-CH24-U06 | PASS — frozen FEDERAL scope | Registrant-owned stock and lawful ultimate-user collection, decedent-property and LTCF pathways are correctly separated. |
| UMPJE-CH24-U07 | PASS — frozen FEDERAL scope | Form 41 applicability, documentation/retention/submission, B1/B2 fields, law-enforcement-origin material and qualified residue exception are supported. |
| UMPJE-CH24-U09 | PASS — frozen FEDERAL scope | Non-retrievable definition, destruction endpoints, four route-specific witness rules and correct record responsibility are supported. |

### Exact reviewed file hashes

| Branch | File | SHA-256 |
|---|---|---|
| main | site/umpje/chapter-23.html | `94e9d6aa11e4129209683b1a1bad533a1c830ee1723fe50d91e81745a0ee6b21` |
| main | site/umpje/chapter-24.html | `2b7af59b488dd0821fc79f965047a1e9976e9070936ed9dad789556e803e38f0` |
| main | site/umpje/appendix-a04.html | `1ba4e63e6527b646c78bc9f7a33da67ba6dad2150bb1fa39839e9a36547cda55` |
| main | docs/umpje/phase1/phase1b/phase1b-b1.json | `2865cb703bed33ed597fbcc6750398a79d34bbada4999689f447520315ed09da` |
| research | site/umpje/chapter-23.html | `c60119748692d475bc30bc59fd09b024048ce5df91a2fcbd5291530dd36c55a5` |
| research | site/umpje/chapter-24.html | `c60d21a376be27a1b3cf709837ee6b216d1e5966a056556e27cc6dcaf1c5f24e` |
| research | site/umpje/appendix-a04.html | `1ba4e63e6527b646c78bc9f7a33da67ba6dad2150bb1fa39839e9a36547cda55` |
| research | docs/umpje/phase1/phase1b/phase1b-b1.json | `2865cb703bed33ed597fbcc6750398a79d34bbada4999689f447520315ed09da` |

### R-0063 version 2 precision and preservation

The revised exception is ACCEPTED: it now requires the remainder after immediate administration at the practitioner's registered location to be unusable or legally unavailable for further use. This does not waive recordkeeping. The version was incremented to 2 and its two source metadata entries refreshed to the observed eCFR currency and review date. Only `/rules/25/exceptions`, `/rules/25/version`, and the two authority `source_version` / `checked_at` pairs changed. All other 31 rules, all 21 questions in this packet, other top-level data and existing release/status flags were preserved. The packet is identical on both branches at the reviewed SHA-256. This review does not claim that the other 251 project questions were separately examined; the author's wider preservation QA covers the full bank.

The historical canonical hold/release process remains distinct. Current R-0063 teaching has now received this independent substantive review, but `release_eligible: false`, existing lifecycle flags, and formal question-bank gates remain unchanged. State disposal evidence is not promoted by the federal review.

Final decision record: `f8-federal-independent-review.json`. Exact readback text and file evidence: `f8-federal-exact-draft-readback.json`.
