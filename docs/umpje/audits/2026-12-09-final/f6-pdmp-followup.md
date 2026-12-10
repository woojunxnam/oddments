# F6 — PDMP HOLD follow-up and current-source correction

Review date: **December 10, 2026 (America/New_York)**. This record continues F5 and the cumulative F4 adjudication. The parent main commit is `bd19f0b467f40b612c1ff9bcd2b25bcf4495e751`; the parent research commit is `4fa3cb7a86b21bcdfaf3277d42f13556be176e24` on `umpje-v2-scope-reset`.

## Outcome and scope

**Formal whole-guide acceptance remains HOLD.** The current independent objective disposition remains **76 bounded PASS / 224 HOLD / 0 REVISE**, applying the eight cumulative F4 overrides to the unchanged original 68/232 register. No CH13 objective is promoted, no objective scope is narrowed to obtain a PASS, and no question is released.

This follow-up completes an initial source assessment of the seven previously PENDING PDMP cells: Colorado ordinary access and six query/outage jurisdictions. Three gain bounded conditional findings; four become researched HOLDs with explicit source gaps. The cumulative 42-cell PDMP comparison now has **33 conditional / 9 HOLD / 0 PENDING**. This does not mean every prior cell was freshly reverified on December 10, nor that all product, setting, delegate, privacy, or interstate details are complete.

The authoritative V4 ledger remains on the research branch. Main receives the exact [state-evidence delta](f6-state-evidence-delta.json), not a competing second master.

| Evidence category | Conditional | HOLD | PENDING | Total |
|---|---:|---:|---:|---:|
| PDMP reporting, CS-PDMP-001 | 13 | 1 | 0 | 14 |
| Ordinary patient-care access, CS-PDMP-002 | 14 | 0 | 0 | 14 |
| Mandatory query and outage scope, CS-PDMP-003 | 6 | 8 | 0 | 14 |
| All V4 propositions | 701 | 210 | 363 | 1,274 |

Compared with F5, global conditionals increase by three, HOLDs increase by four, and PENDING decreases by seven. A move from PENDING to HOLD records research and an identified unresolved boundary; it is not a new finding that a rule is false. The conditional split is **696 operational-adopter cells and five scheduled-Colorado cells**. All `core_approval` values remain false and approved common-state rules remain zero.

## New evidence and exact boundaries

| Cell or text | Change | What is still not established |
|---|---|---|
| IA query | PENDING → conditional. Iowa Code §124.553(5) expressly does not itself create the pharmacist query duty. Current 481 IAC 556 is used. | This section-specific result does not eliminate another prescribing, payer, practice or special-setting duty. Reporting extensions and pseudoephedrine tracking-system failures are different matters. |
| KS query | PENDING → conditional. K.S.A. §65-1688 expressly limits the duty created by the PMP Act. | No universal exemption from other applicable requirements; reporting remains separate. The section is unlettered in the current official display. |
| CO ordinary access | PENDING → conditional. 2026 CRS §§12-280-403(2), -404(3)(f) support registration, current-patient care access, out-of-state pharmacist access and supervised registered designees. | This does not approve every recipient, interstate redisclosure route, or pharmacy query requirement. December 16 concerns UMPJE adoption; the PDMP laws already operate. |
| MT / NE / VA / CO query | PENDING → HOLD. Verified prescribing, reporting and access provisions are now described with their actors. | A full ordinary-pharmacy query/outage determination, or an exhaustive conclusion that no pharmacy duty exists, remains unsupported. NE additionally needs the complete current July 19, 2026 chapter 18 text. |
| NC trigger | Cash payment is a listed trigger when prescription insurance is **on file with the dispenser**. Suspected fraud/duplication requires prescriber contact confirming **medical appropriateness** before delivery. | No matched dispenser query-outage exemption was established. Existing F2 delegate-sunset work is not counted again. |
| WV exception | §60A-9-7(h) connectivity defense expressly refers to (d)/(f), not query-failure subsection (g). Signed 2016 enactment corroborates the unusual cross-reference. | No blanket pharmacist query waiver, automatic refusal, retrospective deadline or days-supply cap is inferred. |
| RI exception | §21-28-3.20(d) excludes SUD/opioid-dependence medicines from (a)/(c), not the PDMP provision in (b). | Full pharmacy application and matched query-outage scope remain HOLD. The 2026 amendment is to §3.20; it is not a new §3.32 access amendment. |

### Delegation and source versions

Iowa Code §124.553(1)(a) requires a patient-care purpose; an agent must register **if access is delegated**, not for a pharmacist to query personally. Current 481 IAC 556.3(3) supplies the 30-person credentialed-care-professional limit and supervisor responsibility. Its incorporation chain through 481 IAC 550 and Iowa Code §155A.3 includes pharmacists. The old 657 chapter is not used as current authority; the chapter's effective-date delay was lifted August 11, 2025.

Kansas HB 2068 §§5 and 8, published April 30, 2026, removes the former Board-rule catch-all delegate category. Pharmacy technicians and interns remain in the enumerated healthcare-agent category. The enactment is read with the statute page because the latter still displays old text. The future compounding date in a different section does not postpone this delegate change.

Virginia's official page displays current and future versions. The December 10 review uses the version **effective until July 1, 2027**, including the new-course/at-outset/seven-consecutive-day prescribing trigger. It does not apply the future version early.

### F5 source reconciliation

The Arizona corrections are already saved on main and the latest research branch. This follow-up preserves those changes and separately rechecks the exact teaching draft and evidence details. Current ARS §36-2606(F) no longer limits ordinary CII review to a new course. Its (G)/(I) cross-references to prescribing subsection (E) are not silently reassigned to dispensing subsection (F). The statutory outage provision (L), individual credentials, qualified delegates, five-business-day deactivation, reporting clock and future 2027 fields retain their exact scope. This is preservation and separate verification of existing F5 work, not new cell-status credit. The research branch advanced during this review; F6 was rebased onto that current parent, preserving its richer Arizona evidence and historical records.

## Teaching checks using minimal fact changes

These are editorial decision traces, not new bank questions or claims about actual examination items.

| Change one fact | Supported answer boundary |
|---|---|
| NC cash payer has insurance somewhere, but none is on file with this dispenser | The cash/insurance-on-file trigger is not established from those facts alone; assess other triggers separately. |
| Iowa pharmacist queries personally rather than using a delegate | Agent registration is not required merely to query personally; the professional's own registration and lawful purpose still matter. |
| Virginia opioid therapy is already ongoing rather than a newly initiated course | Do not describe the specific initiation trigger as applying to every fill; other applicable review duties remain separate. |
| Colorado pharmacist has an account but the person searched is unrelated to patient care | Registration alone does not authorize a search under the ordinary patient-care pathway. |
| WV system failure affects uploading dispensing records rather than querying a patient history | Apply the reporting provisions; they do not automatically waive a query requirement. |
| RI opioid is for SUD | The cited (d) exclusion cannot itself waive the PDMP requirement in (b). |
| AZ returning patient presents a new ordinary CII prescription | Do not use the superseded new-course-only FAQ shortcut. |

## Independent exact-draft review and repairs

The root editor wrote the page changes. Separate agent sessions reviewed the exact draft against primary sources in three scoped groups: AZ/CO/NC, IA/KS/MT/NE/VA, and WV/RI plus public status wording. These are bounded AI checks, not external professional certification or approval of all 300 objectives.

The review identified and repaired four meaningful problems before publication: Iowa agent registration could sound mandatory for personal access; Virginia's new-course trigger needed its timing; the retained Colorado reporting-only progress statement was stale after new access evidence; and the index's latest-review link/cumulative-coverage wording needed updating. Arizona trainee registration was also made explicit. Final exact-file hashes and bounded reviewer outcomes are preserved in the companion review records.

- [AZ, CO and NC exact-draft review](f6-review-az-co-nc.md)
- [Five-state exact-draft review](f6-review-five-states.md)
- [WV, RI and status-scope exact-draft review](f6-review-wv-ri-scope.md)
- [Static checks and preservation evidence](f6-static-qa.json)
- [Publication observation](f6-publication.json)

## Remaining PDMP HOLD work

The **nine state cells** remaining on HOLD are RI reporting and query/outage for **MD, MT, NE, NC, RI, VA, WV and CO**. Keep the supported portions visible. A missing verified outage pathway is not proof that every state must enact an exception, nor permission to invent mandatory refusal or automatic dispensing.

For NC/MD/WV/RI, the next useful evidence is matched current pharmacy authority or agency clarification, not another generic search for a prescriber exception. For NE, retrieve the operative July 2026 rule. For MT/VA/CO, complete the pharmacy/payer/prescribing-role comparison before asserting a broad ordinary-dispensing conclusion. RI's one-business-day legal clock and 24-hour agency instruction remain source-qualified, not collapsed into one number. No agency or practitioner was contacted in this batch.

CH13-U07–U10 remain held because broad confidentiality/recipient scope, full reporting fields/corrections, complete query exceptions/delegation and interstate access/disclosure are not all independently closed. Other guide HOLDs include full USP source access/technical review and broader responsive, interaction and external-link verification. This batch does not change those gates.

## Official sources

- **AZ:** [ARS 36-2604](https://www.azleg.gov/ars/36/02604.htm), [36-2606](https://www.azleg.gov/ars/36/02606.htm), [36-2608](https://www.azleg.gov/ars/36/02608.htm), [2026 ch.94](https://www.azleg.gov/legtext/57leg/2R/laws/0094.htm), [general effective dates](https://www.azleg.gov/general-effective-dates/).
- **CO:** [2026 official CRS Title 12](https://olls.info/crs/crs2026-title-12.htm), §§12-280-403(2), -404(3)(f), (4); [DORA registration/delegation and prescriber-use explanation](https://content.govdelivery.com/accounts/CODORA/bulletins/3adaf4e).
- **IA:** [Iowa Code 124.553](https://www.legis.iowa.gov/docs/code/2026/124.553.pdf), [current 481 IAC 556](https://www.legis.iowa.gov/docs/iac/chapter/481.556.pdf), [481 IAC 550](https://www.legis.iowa.gov/docs/iac/chapter/481.550.pdf), [Iowa Code 155A.3](https://www.legis.iowa.gov/docs/code/2026/155A.3.pdf).
- **KS:** [K.S.A.65-1688](https://www.kslegislature.gov/b2025_26/laws/065_000_0000_chapter/065_016_0000_article/065_016_0088_section/065_016_0088_k/), [enacted HB2068 §§5,8](https://www.sos.ks.gov/publications/register/Volume-45/Issues/Issue-18/04-30-26-54116.html).
- **MT:** [MCA37-7-1515](https://mca.legmt.gov/bills/mca/title_0370/chapter_0070/part_0150/section_0150/0370-0070-0150-0150.html), [37-7-1503](https://mca.legmt.gov/bills/mca/title_0370/chapter_0070/part_0150/section_0030/0370-0070-0150-0030.html).
- **NE:** [71-2454](https://www.nebraskalegislature.gov/laws/statutes.php?statute=71-2454), [DHHS Medicaid pharmacy guidance](https://dhhs.ne.gov/Pages/Medicaid-Provider-Pharmacy-Services.aspx), [current Title471 index](https://dhhs.ne.gov/Pages/Title-471.aspx).
- **VA:** [54.1-2522.1](https://law.lis.virginia.gov/vacode/title54.1/chapter25.2/section54.1-2522.1/), use the version effective until July1,2027.
- **NC:** [90-113.74D](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_90/GS_90-113.74D.html), [official delegate timeline](https://www.ncdhhs.gov/licensed-delegate-expansion-and-unlicensed-delegate-sunsetting-timeline/download?attachment=).
- **WV:** [60A-9-7(d)–(h)](https://code.wvlegislature.gov/60A-9-7/), [signed2016SB454](https://code.wvlegislature.gov/signed_bills/2016/2016-RS-SB454-SUB2%20ENR_signed.pdf), [active15CSR8](https://apps.sos.wv.gov/adlaw/csr/readfile.aspx?DocId=55196&Format=PDF).
- **RI:** [21-28-3.20](https://webserver.rilegislature.gov/Statutes/TITLE21/21-28/21-III/21-28-3.20.htm), [2026ch313](https://webserver.rilegislature.gov/PublicLaws/law26/law26313.htm), [active PDMP rule](https://rules.sos.ri.gov/Regulations/Part/216-20-20-3).

## Preservation and publication boundary

Exactly three learner-page paths change: Chapter13, A07 and the UMPJE index. Existing research-branch teaching outside the targeted common PDMP section is retained. Original MA notes/banks, 272 UMPJE question drafts and the original objective register are outside the write set. The research branch additionally updates the authoritative ledger; its concurrent F5 evidence and prior publication records are retained. One supporting status note nested within a research-only recall block is updated; its exercise stem, options and answer remain unchanged.

Static checks establish source structure, preservation and selected internal destinations. They are not a new full mobile/browser audit. The current commit's CI/deployment and live-page evidence are reported separately in the publication record; a successful older run is not substituted for the new commit.
