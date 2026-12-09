# F2 independent PDMP scope review — OH, FL, NC, MD; bounded WV addendum

Review date: 2026-12-09 (America/New_York). Reviewer: separate agent `pdmp_scope_review`, not the author of the proposed F2 public-page changes.

## Inputs and scope

- Repository: `woojunxnam/oddments`.
- Public baseline: `c2191d1091def4bd6fa350176e749393bd47451c`; `site/umpje/chapter-13.html` blob `dcf117d6e457cc357a18909f0d30f3eec16d4edb`.
- Research baseline: `7e53394c1a5789e6990ff03b4b3117604bc7677d`; `docs/umpje/v2/adopter-coverage-v4.json` blob `de427470f00b05147038518d57e61678bef78418`.
- Objective dispositions: existing CH13-U07–U10 all HOLD. Reviewed current primary law against existing public teaching and matching CS-PDMP-001–003 cells.
- Focus: answer-changing reporting/query distinctions, authorized delegates, privacy and interstate sharing. Rhode Island is assigned to a different reviewer. WV review added at root's request, confined to the pharmacist query/agent provisions in the active final rule.

**Recommendation:** retain the four whole-objective HOLD dispositions. Several specific gaps are now resolved and suitable for a carefully bounded public correction. No independent approval of all 14 participant-state procedures, every reporting field, full exception census, or the formal guide is implied.

## Findings ready for correction

### F2-SCOPE-01 — Florida zero reports and error correction are now established

**Disposition: bounded source finding PASS; replace the obsolete “no zero-report finding” limit.**

Florida's current rule index lists FAC 64K-1.004 as effective August 8, 2023. The latest adopted Word document was successfully retrieved as application/msword (HTTP200), after the ordinary web parser could not extract it. Do not rely on the obsolete Board PDF that still says seven-day initial reporting and Schedules II–IV.

Under current FAC 64K-1.004:

- (3): report ordinary covered dispensing as soon as possible and by the close of the next business day. When there are no dispensing transactions to report for the preceding business day, submit the required zero-activity report.
- A reporting extension of no more than 30 days may be granted on request with qualifying evidence of mechanical/electronic failure, matters beyond the dispenser's control, or the system's inability to receive submissions. This is not an automatic 30-day grace period.
- (4): the **reporting dispenser** corrects and resubmits errors/omissions within **seven business days after receiving electronic or written notice** from the program manager or support staff.
- (7): an authorized correction request prompts program review; the program asks the reporting dispenser to correct identified errors. A reviewing pharmacist does not edit another dispenser's source record.
- (6): exemption-notification requirements are separate from a day with no reportable transactions.

Agency instructions corroborate daily zero reports for dispensers without a Notification of Exemption from Reporting on file. The linked operational dispenser guide describes the close-of-next-business-day zero-report deadline and includes closed weekends. If teaching weekend detail, identify it as the linked operational guide, not as wording added to the statute.

Official sources:
1. [Current rule index](https://flrules.org/gateway/RuleNo.asp?ID=64K-1.004).
2. [Final adopted Word rule, notice 27374096](https://flrules.org/gateway/readFile.asp?file=64K-1.004.doc&sid=0&tid=27374096&type=1).
3. [DOH dispenser instructions](https://www.floridahealth.gov/statistics-data/prescription-drug-monitoring-e-forcse-2/information-for-dispensers/).
4. [Fla. Stat. §893.055(3)](https://www.flsenate.gov/Laws/Statutes/2026/893.055).

Raw official-rule retrieval is recorded separately in `reviews/f2-fl-rule-source.md`. Firecrawl scrape ID: `01a25bc7-0665-75ff-9b48-3753893804fc`.

### F2-SCOPE-02 — Florida query exceptions do not become reporting exceptions

**Disposition: existing bounded query teaching KEEP; strengthen the distinction.**

Fla. Stat. §893.055(8) imposes consultation before covered prescribing or dispensing for patients age 16 or older; it identifies nonopioid Schedule V and admitted-hospice exclusions. Paragraphs (a)–(b) address specified nonoperational/temporary technical or electrical failures, record the reason, and limit supply to three days in that failure pathway. Do not export the three-day cap to Ohio or to every statutory exclusion.

A nonopioid Schedule V drug can be excluded from the consultation duty while its dispensing is still reportable: §893.055(3)(b)'s reporting exclusions list administration, Department of Corrections dispensing, and patients under 16. They do not give a general reporting exemption for nonopioid Schedule V or all hospice patients. The Board's FAQ confirms dispenser consultation on both new and refill dispensing, subject to statutory exceptions. The prescriber's refill statement must not be substituted for the dispenser duty.

Sources: [2026 §893.055(1),(3),(8)](https://www.flsenate.gov/Laws/Statutes/2026/893.055); [Board Pharmacy FAQ, consultation/refills](https://floridaspharmacy.gov/frequently-asked-questions/?pg=2); [Board Nursing FAQ, statutory exclusions and failure pathway](https://floridasnursing.gov/frequently-asked-questions/?pg=3). The statute controls over incomplete agency shorthand.

### F2-SCOPE-03 — North Carolina current delegate accounts changed in November 2026

**Disposition: bounded current agency implementation finding PASS; expand generic delegate teaching.**

The statute permits a person authorized to receive data for patient care to delegate receipt to persons under direction and supervision **with Department approval** (§90-113.74(c)(1)). That clause is not automatic account access for every employee.

NCDHHS's official program-update page established a transition from November 10, 2025 through November 10, 2026 for unlicensed delegate accounts. The Board's November 5, 2026 update states that remaining unlicensed delegate accounts would be deactivated on November 10, 2026. Therefore the current December 9 teaching should not imply that an old unlicensed delegate account remains usable. Eligible individuals need an approved licensed-delegate account. The agency's list includes CPhT, RN and other designated licensed categories; do not convert that list into universal technician permission.

The official FAQ also says:
- select the supervising user for whose behalf the search is made, and obtain supervisor approval;
- supervisors can review delegate activity;
- when the relevant supervisor leaves, the delegate must update the system, select a new supervising user and obtain approval; account authority does not automatically transfer.

Label this as **current agency account policy/implementation under statutory approval**, not a new statutory pharmacist scope rule or nationwide requirement.

Sources: [§90-113.74(c)(1)](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74.html); [NCDHHS program update and linked FAQ](https://www.ncdhhs.gov/divisions/mental-health-developmental-disabilities-and-substance-use-services/north-carolina-drug-control-unit/nc-controlled-substances-reporting-system/nc-controlled-substances-reporting-system-program-updates); [Board November 5 notice](https://www.ncbop.org/); [Unlicensed-delegate FAQ](https://www.ncdhhs.gov/unlicensed-delegate-sunsetting-faqs/download?attachment=).

### F2-SCOPE-04 — North Carolina targeted-drug definition and outage boundary

**Disposition: defined trigger PASS; matched pharmacist outage exception remains HOLD.**

§90-113.74D(a) requires the dispenser, before dispensing a **targeted controlled substance**, to review and document the preceding 12 months when a listed trigger exists. The triggers are reasonable belief of nonmedical seeking, prescriber geography, patient geography, insured patient paying cash, and specified potential-misuse indicators. Under (b), suspected fraudulent or duplicative targeted prescriptions require withholding delivery until the prescriber can be contacted and medical appropriateness verified.

Define “targeted controlled substance” using §90-87(26a): the substances in §90-90(1) or (2), or §90-91(d). It does not mean all Schedule II–V drugs. The incorporated groups include cocaine and buprenorphine; Schedule II stimulants under §90-90(3) are outside this particular definition. This does not waive other legitimacy or professional duties for excluded drugs.

§90-113.74C(a) contains a prescribing-practitioner outage/documentation/later-review clause; §90-113.73(a) contains a **reporting** outage/documentation/prompt-catch-up clause. Neither can be relabeled as a dispenser's pre-dispensing query exception. No matched pharmacist outage permission was established in this review. Keep that narrow HOLD.

Sources: [§90-113.74D](https://library.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74D.html), [§90-87(26a)](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-87.html), [§90-90](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-90.html), [§90-91(d)](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-91.html), [§90-113.74C](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74C.html), [§90-113.73](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.73.html).

### F2-SCOPE-05 — Maryland reporting corrections and hospice waiver are distinct

**Disposition: bounded source finding PASS.**

COMAR 10.47.07.03 confirms current chapter reporting clocks: at least every 24 hours including zero reports; technical failure notice within 24 hours of discovery; covered backlog as soon as possible and no later than 24 hours after reporting means are restored.

Add the omitted correction rule in .03E: rejected incomplete or inaccurate data must be corrected and resubmitted **within three business days after notification**. This is not the initial reporting clock.

Under .03F(5), hospice-inpatient dispensing is exempt only when the pharmacy has applied for and received the specified waiver. Under .03G, the pharmacy must distinguish qualifying inpatient-hospice dispensing from other covered dispensing and accept unannounced onsite verification; the waiver lasts two years. An approved waiver from the reporting deadline in .03C is a different mechanism. Do not imply universal hospice exemption, and do not infer patient-history query permission from either reporting waiver.

Source: [COMAR 10.47.07.03(B)–(G)](https://regs.maryland.gov/us/md/exec/comar/10.47.07.03).

### F2-SCOPE-06 — Maryland delegation and interstate sharing have explicit limits

**Disposition: bounded source finding PASS; pharmacist outage remains HOLD.**

Health–General §21-2A-04.3 permits authorized delegate requests if the delegator takes reasonable steps to assure competence, remains responsible for lawful access/confidentiality and delegate breaches, and retains the prescribing/dispensing decision informed by the data.

COMAR 10.47.07.05A requires registration and credentials; the delegator must make reasonable efforts including reviewing/auditing available logs, immediately notify the Department/agent and relevant licensing entity of suspected delegate compromise, and immediately notify the Department/agent of registration changes including departure or loss of authority. Compromised individual credentials are reported as soon as reasonably possible under A(3), a different timing expression.

Interstate requests under .05H require an authorized user, approved submission, authority of the other program/agency administrator, appropriate use/redisclosure attestation and a patient to whom the user anticipates providing, provides or has provided care. Automated interoperability requires a written agreement and safeguards. .09D allows treatment sharing with a licensed health professional only consistently with applicable law. Connectivity is not blanket permission.

§21-2A-04.2(e) supplies the pharmacist/delegate reasonable-belief query trigger and keeps corresponding responsibility with the pharmacist. The failure provisions in (c)–(d) identify prescribers. No pharmacist outage pathway was established; preserve HOLD on that subclaim.

Sources: [§21-2A-04.3](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&enactments=false&section=21-2A-04.3); [COMAR .05(A),(B),(H)](https://regs.maryland.gov/us/md/exec/comar/10.47.07.05); [COMAR .09D](https://regs.maryland.gov/us/md/exec/comar/10.47.07.09); [§21-2A-04.2](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=ghg&enactments=false&section=21-2A-04.2).

### F2-SCOPE-07 — Ohio existing bounded teaching remains supportable

**Disposition: KEEP.**

Current OAC 4729:5-5-08(D)–(G) retains the chapter's outpatient controlled-dangerous-drug/gabapentin triggers, one-year report coverage, preceding-12-month review trigger, multiple-prescriber three-month/same-physical-location exception, pharmacist judgment when no immediate report and nondelegable legitimacy decision. Delegates must be licensed/registered under Chapter4729 and approved under ORC4729.80(A)(6). No universal supply cap is created by the outage clause.

ORC4729.80, effective March20,2026, preserves current-patient/pharmacy-purpose/certification access; (A)(14) requires a written interstate agreement and use/dissemination under Ohio law. OAC4729:8-3-04, effective August1,2025, distinguishes 24-hour actual dispensing reports from 36-hour continuity and daily zero reporting; ordinary registered nonbusiness-day exceptions and requested extension remain separate. Existing drug reporting inclusion of gabapentin and specified naltrexone products agrees with 4729:8-2-02.

Sources: [4729:5-5-08](https://codes.ohio.gov/ohio-administrative-code/rule-4729:5-5-08); [4729.80](https://codes.ohio.gov/ohio-revised-code/section-4729.80); [4729:8-3-04](https://codes.ohio.gov/ohio-administrative-code/rule-4729:8-3-04); [4729:8-2-02](https://codes.ohio.gov/ohio-administrative-code/rule-4729:8-2-02); [4729:8-3-01](https://codes.ohio.gov/ohio-administrative-code/rule-4729:8-3-01).

### F2-SCOPE-08 — WV pharmacist implementation is now verified; outage is still unresolved

**Disposition: bounded trigger/agent source finding PASS; outage HOLD.**

The official Secretary of State rule index identifies active 15CSR8 final effective April14,2022. Independently opened the index/final eight-page PDF and visually inspected printed pages6–7 (PDFpages7–8).

- §8.1a: pharmacist access on initially dispensing ScheduleII, any opioid or any benzodiazepine to a patient not suffering terminal illness.
- §8.1b: at least annual access thereafter if the pharmacist continues dispensing a controlled substance.
- §7.3n: pharmacist or registered pharmacy technician as the pharmacist's agent for treating a patient.
- §7.6: Board-form designation; designator responsible for confidentiality; immediate Board notification when agent authority is removed or employment ends, with removal of access.
- §7.7: confidential patient-file storage and limited treatment-related sharing, not unrestricted distribution.

Remove the ledger reason that pharmacist implementation itself is unknown. Section8 contains no outage permission. Do not import a Board of Medicine or Dentistry provision into pharmacy. Keeping CS-PDMP-003/WV HOLD for the matched outage issue is warranted.

Sources: [Active rule index](https://apps.sos.wv.gov/adlaw/csr/ruleview.aspx?document=17457); [final PDF](https://apps.sos.wv.gov/adlaw/csr/readfile.aspx?DocId=55196&Format=PDF). Local images independently inspected: `reviews/f2-wv-p7.png`, `reviews/f2-wv-p8.png`.

## Page/ledger consistency finding

Current Ch13 reporting comparison still displays **10 conditional /4 HOLD** and says MT/WV unresolved, while the current pinned research ledger CS-PDMP-001 has **12 conditional /2 HOLD** (RI,CO). Later E5 details partially update the facts but leave the summary stale. Synchronize the display from the existing ledger and distinguish this reconciliation from a fresh independent review of MT/WV reporting.

## Whole-objective adjudication limits

| Objective | This review | Remaining reason |
|---|---|---|
| CH13-U07 | HOLD; selected authorized-care/delegate/privacy claims corroborated | All participating-state user, purpose, misuse and exception scopes not independently completed |
| CH13-U08 | HOLD; FL zero/correction and MD correction/hospice-waiver gaps resolved | Remaining state rows, current fields and conflicting RI reporting units still require disposition |
| CH13-U09 | HOLD; OH/FL existing scope retained; NC definition and WV implementation clarified | Matched NC/MD/WV pharmacy outage exceptions unresolved; other jurisdiction triggers incomplete |
| CH13-U10 | HOLD; OH/FL/MD interstate boundaries corroborated | Complete participating-state sharing/redisclosure/delegate matrix not reviewed |

This report reviews sources and existing content; it does not yet certify the author's final F2 draft. Request a delta check after the exact edited pages are ready. No public page, canonical coverage status, question bank or GitHub ref was modified by this reviewer.

