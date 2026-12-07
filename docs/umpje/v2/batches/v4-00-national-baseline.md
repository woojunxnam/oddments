# V4-00 — fixed baseline, source locator intake and whole-book routing

Checked 2026-12-07. Parent commit `3cbfb81dce5c10eb5a3dc24cd2deac4dad2dfada`, active branch `umpje-v2-scope-reset`. Main branch returned older `d2857e74d02ef161257b8ff5d7f1688cd99be56b`; do not publish or overwrite main. No independent reviewer or live site validation in this batch.

## What was actually checked

Fetched all 29 numbered chapter HTML files at the parent commit; each returned blob SHA matched the fixed Git tree. Scanned all HTML elements carrying UMPJE-R identifiers and tracked nested `details.state-research` membership against the 390-rule V2 scope audit, including non-article anchors. 383 anchors, 123 baseline state-scope IDs, 113 in optional state-research disclosures, 10 outside, zero missing state-scope IDs. Chapter 02's old Ohio matrix is inside the optional disclosure at this parent (older public version can still differ); it is not a national matrix. Nine local Chapter 25 IDs R-0331–R-0339 and Chapter 26 R-0228 outside; the latter is a program-related classification question, not automatically a state-law error. Named-state headings outside the state-research blocks found in Chapter 25 (Ohio CQI example); heading scan is not exhaustive prose/memory-table detection. Structural check only; no claim about legal accuracy, visible rendering, entire prose, approved commonality or completed objective.

Existing baseline: 29 numbered previews, 390 rule drafts, 272 unreleased question drafts, 283/300 linked in part, 17 unlinked, historical 17/29 V2 substantive passes, five of eight partial appendices, 24 archived government files per V3 checkpoint. Preserve these historical metrics and distinguish V4. No V4 chapter or objective is certified complete.

| Ch | Canonical title | Rule anchors | State-scope IDs | In optional research | Outside | Work pack | Required state-overlay/learning research (scope triage pending) |
|---:|---|---:|---:|---:|---:|---|---|
| 01 | Scope of Pharmacy Practice | 12 | 12 | 12 | 0 | A | Prescribing pathways; collaborative authority; protocols; diagnosis/testing and delegation |
| 02 | Pharmacy Personnel | 12 | 12 | 12 | 0 | A | Credentials, technical tasks, counseling, final/technical checks, ratios, remote personnel |
| 03 | FDA and Drug Regulation | 25 | 0 | 0 | 0 | C | Retain federal approval, adulteration, misbranding, DSCSA; state product/distribution overlay only if relevant |
| 04 | Federal Compounding Law | 16 | 0 | 0 | 0 | C | 503A/503B federal core; state authority and standards adoption cross-reference |
| 05 | Nonsterile Compounding | 6 | 5 | 5 | 0 | D | State adoption, personnel authority, facilities, BUD and documentation; authorized USP access |
| 06 | Sterile Compounding | 9 | 8 | 8 | 0 | D | State adoption and oversight; sterile permit/training; authorized USP edition and technical requirements |
| 07 | Hazardous Drugs and Safety | 11 | 3 | 3 | 0 | D | State adoption and enforcement; federal OSHA/NIOSH and authorized USP technical standards |
| 08 | HIPAA and Patient Privacy | 17 | 0 | 0 | 0 | B | Federal HIPAA; state confidentiality, access, more protective duties and disclosures |
| 09 | Prescription Validity | 14 | 6 | 6 | 0 | B | Prescription content; practitioner/agent authority; corrections/adaptation; animal-patient fields |
| 10 | Controlled Substance Classification | 13 | 0 | 0 | 0 | C | Federal schedules and exceptions; state scheduling differences and additional controlled drugs |
| 11 | Controlled Substance Prescribing | 17 | 2 | 2 | 0 | B | Federal CSA baseline; state authority, quantity, duration, electronic and emergency pathways |
| 12 | Filling, Refilling and Partial Filling | 13 | 5 | 5 | 0 | B | Federal clocks; state validity, emergency supply, refills, partial-fill overlay |
| 13 | Prescription Transfers and PDMP | 18 | 13 | 13 | 0 | B | Controlled/noncontrolled transfers, PDMP report/query/access/outage/exemptions |
| 14 | Labeling and Patient Information | 21 | 2 | 2 | 0 | B | Federal manufacturer/patient materials; state dispensing label and auxiliary elements |
| 15 | Packaging and Repackaging | 14 | 0 | 0 | 0 | C | PPPA, packaging/repackaging; state permits, packaging exceptions and applicable standards |
| 16 | Patient Counseling and DUR | 13 | 0 | 0 | 0 | B | Offer vs actual counseling; patient/agent; refill/new; documentation and DUR; federal Medicaid boundary |
| 17 | Drug Substitution | 12 | 2 | 2 | 0 | B | Generic and biosimilar substitution, prescriber prohibition, consent, notice and records |
| 18 | Medication Administration and Immunization | 11 | 0 | 0 | 0 | A | Pharmacist/intern/technician authority, protocols, age/training/reporting; current federal overlays |
| 19 | Recalls, Returns and Reuse | 7 | 3 | 3 | 0 | C | Federal recalls/DSCSA; state returns, reuse, donation/repository eligibility |
| 20 | Regulatory Agencies and Enforcement | 19 | 6 | 6 | 0 | E | Federal agencies; state Board jurisdiction, discipline, reporting and emergency procedure |
| 21 | DEA Registration and Authorization | 6 | 0 | 0 | 0 | C | Federal DEA registration; separate state licenses/registrations and exemptions |
| 22 | Controlled Substance Inventory and Records | 9 | 2 | 2 | 0 | C | Federal inventory/retention; state additional trigger, retention and reporting |
| 23 | DEA Ordering and Distribution | 15 | 0 | 0 | 0 | C | Federal DEA ordering/distribution; state facility authorizations/ownership transfer |
| 24 | Theft, Loss and Drug Disposal | 14 | 1 | 1 | 0 | C | Federal reporting/collector rules; state loss reports, destruction and disposal overlays |
| 25 | Liability, Malpractice and Ethics | 12 | 9 | 0 | 9 | E | Negligence, malpractice, vicarious liability, CQI, reporting and discipline; isolate nine local rules |
| 26 | Professional Licensure and Certification | 12 | 12 | 11 | 1 | A | Initial license, renewal/CE, transfer and reinstatement; adjudicate program record R-0228 |
| 27 | Pharmacy Licensure and Management | 11 | 8 | 8 | 0 | A | Facility permits, PIC accountability, closure/ownership changes, supervision |
| 28 | Pharmacy Technology and Automation | 11 | 3 | 3 | 0 | A | Central fill, remote processing, telepharmacy, automation, records and supervision |
| 29 | Storage, Handling and Security | 13 | 9 | 9 | 0 | A | Pharmacist absence, security/access, storage, temperature and applicable USP standards |
| Total | | 383 | 123 | 113 | 10 | | |

## Existing multi-state evidence coverage

Existing `common-state-law-matrix.json` at the fixed parent has 17 propositions. Of 17 × 13 = 221 operational-adopter cells, 54 have at least one prior evidence row (24.4%) and 167 are pending/no prior row; including CO, 54/238 cells have a prior row, 184 pending. Zero propositions have evidence rows for all operational adopters, zero for all 14. This is a presence census, not current-law confirmation or verified support; prior evidence may be conditional, contrary, stale or limited. No new common state-law approval. Many objective topics are not represented yet; do not treat the 17 as exhaustive. See [ledger](../adopter-coverage-v4.json).

## First-pass official source locator index

NABP [participation](https://nabp.pharmacy/programs/examinations/mpje/uniform-mpje/participating-states/) checked 2026-12-07. Operational adopter dates below; CO scheduled separately. Official public sites located via web research on 2026-12-07. These are starting locators only, not archived originals or verified exact legal rules; inspect amendments, primary text and operative dates for each proposition. No PDF or HTML bytes archived in V4-00. Continue GitHub-only archive/manifest/checksums as original documents are acquired and permissions permit.

| State | UMPJE start | Public official source locator | Version/authority note |
|---|---|---|---|
| Arizona (AZ) | 2026-04-01 | [Official source](https://pharmacy.az.gov/statutes-and-rules) | ARS Title 32 Ch. 18; Title 36 Ch. 27–28; AAC R4-23. Check final-rule notices after codification. |
| Florida (FL) | 2026-06-01 | [Official source](https://floridaspharmacy.gov/pharmacy-certifications-statutes-rules/) | FS Ch. 465 and 456; FAC 64B16; additional controlled substance laws. |
| Iowa (IA) | 2026-04-01 | [Official source](https://dial.iowa.gov/licenses/health-professions/pharmacy/pharmacy-laws-rules) | Iowa Code Ch. 124/124B/155A; 481 IAC 550–557 replaced 657 IAC effective 2025-07-16. |
| Kansas (KS) | 2026-04-01 | [Official source](https://www.pharmacy.ks.gov/legal/statutes-regs) | Board lawbook is unofficial; confirm exact statutes and Secretary of State regulations. |
| Maryland (MD) | 2026-06-01 | [Official source](https://health.maryland.gov/regs/pages/regsonline.aspx) | Health Occupations Title 12; COMAR 10.34; official online locator; verify current controlling text and MD Register amendments. |
| Montana (MT) | 2026-06-01 | [Official source](https://prod-boards.bsd.dli.mt.gov/pharmacy/regulations/) | MCA Title 37 Ch. 7; ARM 24.174; board reproductions may differ from official legislative/SOS version. |
| Nebraska (NE) | 2026-06-01 | [Official source](https://dhhs.ne.gov/licensure/Pages/Pharmacist.aspx) | Practice of Pharmacy 172 NAC 128; Pharmacies 175 NAC 8; statutes relating to pharmacy; validate relevant operative provisions. |
| North Carolina (NC) | 2026-04-01 | [Official source](https://www.ncbop.org/legal-resources.html) | NC Pharmacy Practice Act and board rules; board statute compilation date is June 2024; check subsequent current law. |
| Ohio (OH) | 2026-04-01 | [Official source](https://www.pharmacy.ohio.gov/lawsrules/OAC) | Current OAC 4729 series, ORC and rule changes; retain exact section and effective date. |
| Rhode Island (RI) | 2026-04-01 | [Official source](https://health.ri.gov/licensing/pharmacy) | Board licensing, regulations and statutes links; verify current operative sections. |
| Virginia (VA) | 2026-09-01 | [Official source](https://www.dhp.virginia.gov/Pharmacy/pharmacy_laws_regs.htm) | Code Title 54.1 Ch. 33–34; 18VAC110; check emergency central fill provisions and local-only guidance. |
| Washington (WA) | 2026-07-02 | [Official source](https://doh.wa.gov/licenses-permits-and-certificates/facilities-z/pharmacies-and-pharmaceutical-firms/laws-and-rules) | WAC 246-945, RCW pharmacy laws, WAC 246-470 PDMP; verify actual WAC/RCW sections. |
| West Virginia (WV) | 2026-06-01 | [Official source](https://apps.sos.wv.gov/adlaw/csr/rule.aspx?agency=Pharmacy) | WV Code Ch. 30 Art. 5; CSR Title 15; active 15-01 effective 2026-07-01, distinguish proposed versions. |
| Colorado (CO) | 2026-12-16 scheduled | [Official source](https://www.sos.state.co.us/CCR/GenerateRulePdf.do?fileName=3+CCR+719-1&ruleVersionId=11189) | Future adopter; versioned 3 CCR 719-1 document locator only; confirm active edition, CRS Title 12 Art. 280 and 2026 amendments. |

Additional primary locators: [MD Board](https://health.maryland.gov/pharmacy/pages/index.aspx); [MD COMAR](https://regs.maryland.gov/us/md/exec/comar/10.34.10.01); [WV Code §30-5-7](https://code.wvlegislature.gov/30-5-7/); [CO DORA 2026 legislation notice](https://content.govdelivery.com/accounts/CODORA/bulletins/41c4ad8) (guidance/locator, not statute). [NABP model resources](https://nabp.pharmacy/members/board-resources/model-pharmacy-act-rules/) are nonbinding research aids. No current USP full text obtained; preserve material holds. No paid restricted content used.

## Next batch

V4-01 / V4-02A: expand Chapter 02 candidate CS-PERSONNEL-001 from prior OH/WA/FL evidence through all participating states and CO, with matched ordinary-practice scope and exact controlling sections; separately compare CS-PERSONNEL-002 supervision models. Add no unverified national numerical ratio. Begin all-300 objective triage from frozen coverage map, including topics not in prior matrix. Parallel priority: isolate and substantively replace Chapter 25 local memory material, resolve R-0228 category and check public deployment state. No question writing.
