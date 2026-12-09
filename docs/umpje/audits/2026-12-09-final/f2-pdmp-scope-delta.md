# F2 PDMP scope — final frozen delta review

**Date:** December 9, 2026  
**Reviewer:** `/root/pdmp_scope_review`  
**Public text author:** `/root`  
**Disposition:** **PASS for the bounded source corrections below. All four whole PDMP objectives remain HOLD.**

The reviewer independently checked current official sources, then read the exact frozen Chapter 13 and Appendix A07 drafts. The reviewer did not author or mutate the public pages. The detailed source assessment is in `f2-pdmp-scope-review.md` and its JSON companion; this document records acceptance of the actual corrected text.

## Exact files examined

| Draft | SHA-256 computed from the file bytes |
|---|---|
| Main Chapter 13 | `2a94ca8ba287db56d28addde372278f8686b0152ecde165d41701c2640753dad` |
| Main Appendix A07 | `4d133bf89b0a4544ab776da17225c2da752b0ca2e337cfb5bdbcd40d29d98293` |
| Research Chapter 13 | `822db7bb144bb7032dea216f5c64263d3a2742c51878044f990171073a93edbb` |
| Research Appendix A07 | `4d133bf89b0a4544ab776da17225c2da752b0ca2e337cfb5bdbcd40d29d98293` |

Paths are under `reviews/f2-staged-main/site/umpje/` and `reviews/f2-staged-research/site/umpje/`. The hashes agree with the author's announced final freeze. Public baseline: `c2191d1091def4bd6fa350176e749393bd47451c`; research baseline: `7e53394c1a5789e6990ff03b4b3117604bc7677d`.

## Bounded findings accepted

| Area | Result on the frozen draft | Governing source |
|---|---|---|
| Florida reporting | Covered reporting, preceding-business-day zero activity, reporting dispenser's correction/resubmission within **seven business days after program notice**, and requested/approved extension are accurately separated from query rules. Effective rule date is August 8, 2023. | [FAC 64K-1.004(3),(4),(7)](https://flrules.org/gateway/RuleNo.asp?ID=64K-1.004); [adopted Word text](https://flrules.org/gateway/readFile.asp?file=64K-1.004.doc&sid=0&tid=27374096&type=1); [2026 §893.055](https://www.flsenate.gov/Laws/Statutes/2026/893.055) |
| Florida query | The specified query-failure three-day supply pathway remains bounded. Reporting extensions do not create query permission, and nonopioid Schedule V/hospice query exclusions do not automatically become reporting exclusions. | [§893.055(3),(8)](https://www.flsenate.gov/Laws/Statutes/2026/893.055) |
| Maryland reporting | At-least-every-24-hour data/zero reports, failure notice within 24 hours of discovery, backlog as soon as possible and within 24 hours of restoration, and **three business days after notification** for rejected data are correctly distinguished. The hospice inpatient exemption requires an applied-for, granted two-year waiver with identification and inspection conditions. | [COMAR 10.47.07.03(B)–(G)](https://regs.maryland.gov/us/md/exec/comar/10.47.07.03) |
| Maryland delegation | Competence, authorized purpose, confidentiality and delegate-breach responsibility remain with the pharmacist as stated; the dispensing decision is retained. The immediate notices for suspected delegate compromise and changed authority/employment are properly distinguished. | [Health–General §21-2A-04.3](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&enactments=false&section=21-2A-04.3); [COMAR 10.47.07.05(A),(B)](https://regs.maryland.gov/us/md/exec/comar/10.47.07.05) |
| Maryland query outage | **HOLD retained.** The pharmacist reasonable-belief trigger is correctly attributed; prescriber exceptions are not imported into the pharmacist provision. | [§21-2A-04.2(c)–(e)](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&enactments=false&section=21-2A-04.2) |
| North Carolina delegation | Approved patient-care delegation is separated from the current agency account implementation. The November 10, 2026 end of unlicensed-delegate access is stated as agency implementation, with no blanket technician or employee authority. | [§90-113.74(c)(1)](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74.html); [NCDHHS updates](https://www.ncdhhs.gov/divisions/mental-health-developmental-disabilities-and-substance-use-services/north-carolina-drug-control-unit/nc-controlled-substances-reporting-system/nc-controlled-substances-reporting-system-program-updates); [Board November 5, 2026 notice](https://www.ncbop.org/) |
| North Carolina query | The targeted-drug definition, listed triggers, preceding 12-month review and documentation, and fraudulent/duplicative prescription withholding are accurately bounded. **Pharmacy query-outage HOLD remains**; neither a prescriber exception nor a reporting-failure rule is borrowed. | [§90-113.74D](https://library.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74D.html); [§90-87(26a)](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-87.html) |
| West Virginia pharmacy implementation | The active pharmacy rule supports pharmacist initial Schedule II/any opioid/any benzodiazepine review for nonterminal patients and at least annual review if controlled-substance dispensing continues. The registered-technician agent, designation, confidentiality and termination notices are supported. The missing-implementation reason is resolved; **query-outage HOLD remains** because §8 supplies no outage permission. | [Active 15 CSR 8, effective April 14, 2022](https://apps.sos.wv.gov/adlaw/csr/ruleview.aspx?document=17457); [final rule §§7.3.n, 7.6–7.7, 8.1](https://apps.sos.wv.gov/adlaw/csr/readfile.aspx?DocId=55196&Format=PDF) |
| Ohio unchanged statements | The bounded access, reporting and query summaries remain supported. No general three-day outage cap is introduced. | [OAC 4729:5-5-08(D)–(G)](https://codes.ohio.gov/ohio-administrative-code/rule-4729:5-5-08); [ORC 4729.80](https://codes.ohio.gov/ohio-revised-code/section-4729.80); [OAC 4729:8-3-04](https://codes.ohio.gov/ohio-administrative-code/rule-4729:8-3-04) |

## Findings resolved during delta review

1. The initial staged Chapter 13 still listed Montana and West Virginia reporting timing as unresolved after adding their previously resolved reporting rows. **The stale paragraph has been removed in both frozen branches.**
2. Maryland's initial phrase “segregation/inspection conditions” could imply physical segregation of drug stock. **Both Chapter 13 and A07 now state “identifying qualifying hospice-inpatient dispensing and accepting inspections.”** This accurately summarizes the waiver condition without inventing a stock-storage duty.

No blocking finding remains within this reviewer's assigned scope.

## Consistency and release boundaries

Florida and Maryland reporting language agrees between Chapter 13 and Appendix A07. The matched PDMP section is the same across main and research apart from the branch in the research-ledger link. The two A07 files are byte-identical. The stale MT/WV unresolved paragraph and ambiguous segregation phrase are absent.

Chapter 13 retains **12 conditional / 2 HOLD** for reporting and **4 conditional / 4 HOLD / 6 pending** for query/outage comparisons. The MT/WV reporting rows expressly carry prior evidence without new independent approval. Both branches explicitly say that whole PDMP objectives remain HOLD. The independent-review queue still records **68 bounded PASS / 0 REVISE / 232 HOLD**; this delta earns no additional whole-objective verification credit.

| Objective | Disposition |
|---|---|
| UMPJE-CH13-U07 | HOLD |
| UMPJE-CH13-U08 | HOLD |
| UMPJE-CH13-U09 | HOLD |
| UMPJE-CH13-U10 | HOLD |

The Rhode Island legal delta belongs to the separate RI reviewer and is not cleared by this report. MT/WV reporting rows are synchronization of prior work, not new approval of every reporting exception. Full fields, additional jurisdictions, all permission/disclosure routes and all query exceptions remain outside this bounded clearance. This review does not establish a complete 300-objective legal approval or formal release, and it does not verify GitHub commits, deployment, mobile behavior, complete links or CI.

