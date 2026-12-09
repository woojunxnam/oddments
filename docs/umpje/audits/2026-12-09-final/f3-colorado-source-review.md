# F3 Colorado PDMP reporting source review

**Review date:** 2026-12-09  
**Reviewer:** /root/pdmp_ri_independent  
**Scope:** Existing CS-PDMP-001/CO reporting cell only. No public source or ledger edits were made by this reviewer.

## Decision

**The current-rule-version HOLD can be resolved for a bounded reporting proposition. Recommend AUTHOR_SOURCE_REVIEW_CONDITIONAL, with core_approval=false.** The parent must independently read the sources, author the exact public/ledger changes, and obtain a final draft delta review before treating this recommendation as implemented.

Colorado remains a **scheduled adopter starting 2026-12-16** in the existing ledger. This review gives no operational-adopter credit, no universal/national reporting rule, no whole-Chapter-13 approval, and no objective-level PASS. Preserve all other state-cell statuses and the 71 bounded PASS / 229 HOLD objective totals.

## Repository material inspected

| Item | Exact baseline |
| --- | --- |
| Main head | 0f1c4b1086fd3ba098f711d885bfca1b1a0875a7 |
| Main Chapter 13 | site/umpje/chapter-13.html; Git blob 1f590f31529f2e3768eba7c483b30c741b8f8b79 |
| Main Appendix A07 | site/umpje/appendix-a07.html; Git blob dd40aa9e59c2103cd25a593ca3a27b2c11b14d34 |
| Research head | 3f567813a90ffd59f178e794e25b590b3125921e |
| Research ledger | docs/umpje/v2/adopter-coverage-v4.json; Git blob ff00ba52d2a9f3e7b2cc585db0fda690875d88c5 |

Both public reporting rows cite historical version 11189 and withhold a current operational clock. CS-PDMP-001/CO has status HOLD, checked_at 2026-12-08, evidence_batch V4.1-E5-02, and core_approval=false. Colorado transfer and CII initial-fill rows are separate HOLD work and were not reviewed for closure here.

## Operative source chain as of December 9

1. [SOS version history](https://www.sos.state.co.us/CCR/DisplayRule.do?action=ruleinfo&agencyID=87&agencyName=Division+of+Professions+and+Occupations+-+State+Board+of+Pharmacy&deptID=18&deptName=Department+of+Regulatory+Agencies&ruleId=2254&seriesNum=3+CCR+719-1) labels the August 21, 2026 correction as its current compilation. The page's public HTML identifies **ruleVersionId=12670**. [The official PDF](https://www.sos.state.co.us/CCR/GenerateRulePdf.do?fileName=3+CCR+719-1&ruleVersionId=12670) has 382 pages. Relevant printed/PDF pages are 277–284: definition at 277; ordinary/zero timelines at 278; correction at 280–281; exemptions at 283–284. The correction filing is [2026-00336](https://www.sos.state.co.us/CCR/eDocketDetails.do?trackingNum=2026-00336).
2. The [CCR landing page](https://www.sos.state.co.us/CCR/Welcome.do) expressly says the compilation is current only through **2026-10-31**. Therefore the August compilation alone is insufficient for a December 9 conclusion.
3. [eDocket 2026-00396](https://www.sos.state.co.us/CCR/eDocketDetails.do?trackingNum=2026-00396) records a **permanent rule**, adopted **2026-10-01**, AG opinion **2026-10-21**, published **2026-11-10** in **49 CR 21**, and effective **2026-11-30**. Its [official adopted DOCX](https://www.sos.state.co.us/CCR/Upload/AGORequest/AdoptedRules02026-00396.docx) and [redline DOCX](https://www.sos.state.co.us/CCR/Upload/AGORequest/Redline2026-00396.docx) were downloaded and inspected directly. These are amendment documents, not a consolidated replacement of every rule. For Rule 23 they add section 23.00.20's retention provision, leave definitions and section 23.00.30 shown with ellipses, and do not amend the reporting, zero-reporting, correction, or exemption text reviewed here. The adopted file contains no tracked insertions/deletions; the redline independently confirms the Rule 23 amendment scope.
4. The official [November 10 Register](https://www.sos.state.co.us/CCR/RegisterContents.do?Month=11&Volume=49&Year=2026&publicationDay=11/10/2026&yearPublishNumber=21) confirms the November 30 effective date. The [November 25 Register](https://www.sos.state.co.us/CCR/RegisterContents.do?Month=11&Volume=49&Year=2026&publicationDay=11/25/2026&yearPublishNumber=22), the latest published issue as of review, contains no later Board of Pharmacy amendment.
5. The public [SOS eDocket search](https://www.sos.state.co.us/CCR/eDocketCriteria.do) was submitted for agency **A87**, filing dates **08/01/2026–12/09/2026**. It returned exactly two entries: correction **2026-00336** and permanent rule **2026-00396**. No later Pharmacy filing appeared in that date range. The request fields and result snapshot are recorded in the JSON report.
6. Current statutory scope was read from the Legislature's [2026 CRS index](https://content.leg.colorado.gov/agencies/office-legislative-legal-services/2026-crs-titles-download), which links to the official [2026 Title 12 HTML](https://olls.info/crs/crs2026-title-12.htm) and [PDF](https://olls.info/crs/crs2026-title-12.pdf). The index identifies the text as current through the 2026 Second Regular Session. Relevant sections: 12-280-402(1),(3); 12-280-403(1.5); 12-280-404(2)(c),(4)(c); 12-280-407(1); 12-280-408.

**Conclusion from the chain:** Use the August 21 compilation together with the November 30 adopted amendment and 2026 statutes. Do not call version 12670 alone a full November 30 consolidated rule.

## Verified claim boundaries

| Element | Bounded conclusion | Exact authority |
| --- | --- | --- |
| Responsible actor | The reporting responsibility belongs to the covered prescription drug outlet/pharmacy. Rule definition covers resident and nonresident pharmacies registered with the Board. The Part 4 statute also names federally owned/operated DEA-registered pharmacies and telepharmacy outlets. Do not substitute a generic prescriber query duty. | Rule 23.00.10(k), .30(a); CRS 12-280-402(3), -404(2)(c), -407(1) |
| Drug scope | Part 4 defines controlled substances as Colorado Schedule II–V drugs. **Testosterone prescriptions are excluded** by the 2025 statutory amendment; a blanket 'all Schedule II–V' teaching statement is incomplete. | CRS 12-280-402(1), -403(1.5), -404(2)(c)(I)–(II) |
| Ordinary deadline | For nonexempt covered transactions, the outlet reports daily, no later than its next regular business day. This is the outlet's business-day clock, not an elapsed 24-hour clock. | Rule 23.00.30(a) |
| Zero report | An open business date with no reportable dispensing transactions requires a zero report by the next regular business day; the zero-report definition concerns transactions required to be reported. Retain qualifying exemptions. | Rule 23.00.10(n), .30(b), .90 |
| Error correction | Errors identified by the PDMP or a prescriber must be acknowledged and resubmitted by the outlet within 10 business days after notice. This is not a routine submission extension. | Rule 23.00.50(a)–(b) |
| Repeated failure | Two failures to report dispensing data or zero reports within 30 days may be referred for discipline. This does not authorize the first omission or a 30-day filing period. | Rule 23.00.30(e) |
| Hospital setting | Qualifying hospitals, hospital chart-order/limited-supply transactions, and specified EMS actors have exemptions. A hospital outlet's outpatient supply exceeding 24 hours remains reportable; Rule .90(a)(2) uses the **end of the following day** for those transactions. Keep this clock distinct from the ordinary business-day clock. A qualifying hospital pharmacy's attestation is required for daily/zero-report exemption. | CRS 12-280-408(1); Rule 23.00.90(a)(1)–(3) |
| Lack of automation | The outlet must apply for and **receive** a Board waiver. The rule considers the waiver only where the pharmacy has no electronic automation; a written request alone does not establish an exemption. | CRS 12-280-408(2); Rule 23.00.90(a)(4) |
| Investigational research | The exemption covers controlled-substance dispensing solely for an IRB-approved interventional research trial using FDA-regulated investigational drug products. Do not broaden to all research dispensing. | Rule 23.00.90(b) |
| Never-dispense attestation | The approved written attestation concerns an outlet that will never dispense controlled-substance prescriptions to Colorado patients and must be reaffirmed on renewal to retain exemption. The rule specifies 14 days after OSP registration for the out-of-state attestation route and 14 days after DEA license receipt for the in-state route; these are not reporting grace periods. | Rule 23.00.30(c)–(d), .90(c) |
| Technical failure | The statutory attempted-access protection in -404(4)(c) concerns a practitioner/designee's **query before prescribing** an opioid or benzodiazepine. It does not establish reporting relief. No automatic reporting outage extension was established by the reporting authorities inspected. | CRS 12-280-404(4)(c), contrasted with Rule .30, .50, .90 |

The testosterone exclusion took effect **May 23, 2025** under HB25-1309 §§4–5, as recorded in the source notes to CRS 12-280-403 and -404. The rule compilation's general controlled-substance wording must be read subject to the statute. No gabapentin reporting obligation is added by this review; an earlier proposal/fiscal description is not operative authority.

## Proposed public wording

**Source label:** 3 CCR 719-1 Rules 23.00.10(k),(n), .30, .50, .90 (official compilation version 12670, effective Aug. 21, 2026), checked against permanent amendment 2026-00396 effective Nov. 30, 2026; 2026 CRS §§12-280-402–404, -407–408.

**Chapter 13 / A07 reporting cell:**

> Conditional — Colorado remains a scheduled adopter for December 16, 2026. A covered outlet reports reportable Schedule II–V dispensing daily, no later than its next regular business day. Testosterone prescriptions are excluded by statute. For an open day with no reportable dispensing transactions, submit a zero report by the same business-day deadline. Errors identified by the PDMP or a prescriber must be acknowledged and resubmitted within 10 business days after notice. Apply the specific hospital, research, approved-waiver, and attestation exemptions; a hospital outlet's outpatient supply exceeding 24 hours follows the separate end-of-following-day rule. Prescriber query protection during technical failure does not create a reporting extension. State reference only; no national deadline or active-adopter approval.

This draft is a study paraphrase, not an agency quotation. A shorter A07 version may omit correction/exception detail only if it links to the Chapter 13 detail and retains the testosterone exclusion and distinct hospital clock.

**Suggested remaining_limit:** Selected reporting actor/drug/ordinary-zero/error clocks verified through current official compilation plus the November 30 amendment. CO remains scheduled until December 16; no core or objective approval. Apply transaction-specific exemptions and separate hospital outpatient following-day clock; no reporting outage extension inferred from prescriber-query protection. Technical submission fields and unestablished operational outage procedures are outside this bounded approval.

## Ledger impact if the parent accepts and verifies the exact draft

- Change only CS-PDMP-001/CO: HOLD → AUTHOR_SOURCE_REVIEW_CONDITIONAL; retain core_approval=false.
- Update checked_at to 2026-12-09 and attach the source chain and final independent delta report.
- Conditional cells: 697 → 698. HOLD: 207 → 206. PENDING: 370 unchanged. Scheduled conditional: 3 → 4. Operational conditional: 694 unchanged.
- Keep all 91 propositions, all 1,274 cells, Colorado's scheduled-adopter flag, approved_common_rules=0, and the 71/229 objective totals unchanged. Recompute actual totals rather than replacing existing bookkeeping blindly.

## Limitations and next step

DORA PDMP and Pharmacy pages returned HTTP 403 during this review. The legal determination therefore rests on the official SOS rule/register/eDocket chain and Legislature's current statutes. It does not establish vendor data fields, discretionary outage handling, or agency-specific operational procedures beyond the cited rules. These limits do not prevent the narrowly defined ordinary reporting cell from becoming conditional.

Await the exact revised public pages and ledger for an independent final delta check. This source review does not claim any commit, deployment, or final-draft approval.

## Evidence files

Local evidence is indexed with SHA-256 hashes in the companion JSON. Primary artifacts include the official rule PDF, adopted and redline DOCX files, raw version history, eDocket search result, Register issues, and 2026 CRS HTML. No source page was edited or rendered as a different official version.
