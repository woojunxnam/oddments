# Chapter 28 — Pharmacy Technology and Automation

Checked 2026-12-04. Provisional Study Preview. Independent review pending.

A valid prescription, a lawful pharmacy arrangement, an authorized actor and a compliant technology system are separate requirements. Learn which record must survive, who is responsible, and what changes when technology or location changes.

## UMPJE-R-0248 · Application noncompliance requires a stop

**FEDERAL.** Before initial use, a pharmacy must ensure its electronic controlled-substance prescription (EPCS) application has been audited or certified as required. If the application provider notifies the pharmacy that the application is noncompliant, the pharmacy must immediately stop using it to process controlled-substance prescriptions. Resume only after notice of compliance and installation of relevant updates.

21 CFR 1311.200(a)–(d) distinguishes initial assurance, subsequent noncompliance and any identified limitations on additional required prescription information.

**Example:** The vendor notifies the pharmacy that its EPCS application failed compliance. The pharmacist cannot simply keep processing controlled prescriptions because the screen still works.

**Exam trap:** Do not assume that a software outage creates an exception allowing an oral Schedule II prescription. A replacement prescription must independently satisfy the applicable prescription rules.

- [§1311.200(a)–(d)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)

## UMPJE-R-0249 · An image is not a replacement for the electronic prescription record

**FEDERAL.** The receiving pharmacy must retain the electronic prescription record. The last intermediary must digitally sign immediately before transmission, or the first pharmacy application must digitally sign on receipt, unless the transmitted practitioner's digital signature is verified under the regulatory pathway. When the practitioner's signature is transmitted, verify it and check the certificate revocation list, and archive the record with the verification indication.

A practitioner may sign through a compliant EPCS application without transmitting the practitioner's individual digital signature; the receiving application must check or display the signing indication as required. Do not infer an unsigned prescription solely from a missing handwritten or displayed signature image.

**Example:** An EPCS database record was deleted, and only a screenshot remains. Do not use the screenshot as an original paper Schedule II prescription. Escalate to recover the compliant electronic record or arrange a lawful replacement after checking dispensing status.

**Exam trap:** A visual copy cannot by itself restore the missing electronic record, audit history or required signature evidence. Recovery depends on what authentic electronic record and associated evidence actually survive.

- [§1311.205(b); §1311.210; §1311.305(a)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)
- [§1306.08(a),(d)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306)
- [§1306.11(a)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306)

## UMPJE-R-0250 · Authorized access and traceable dispensing

**FEDERAL.** The pharmacy application must limit access to authorized users by role or individual. The application must support recording the date and quantity dispensed and the name or initials of the dispenser for each dispensing, and maintain the required audit trail of events, actions and changes.

The pharmacy assigns permissions only to authorized employees. The audit trail includes the event's date and time, type, applicable user identification and success or failure; audit records must be protected against unauthorized deletion and must not be modifiable.

**Example:** A technician uses an assigned account to enter authorized data. The pharmacist's authorized functions and subsequent dispensing documentation remain distinguishable.

**Exam trap:** Authorization to access software is not authorization under state law to perform every pharmacist function. Never use shared credentials as a substitute for attributable records.

- [§1311.200(e)–(f); §1311.205(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)

## UMPJE-R-0251 · Audit daily; report qualifying incidents within one business day

**FEDERAL.** The pharmacy application must analyze its audit trail at least once each calendar day and generate an incident report. The pharmacy determines whether an identified event compromised or could have compromised prescription record integrity. Report a qualifying security incident to DEA and the application service provider, if applicable, within one business day.

The daily review and the reporting deadline are separate requirements. Authorized access changes may be auditable events but are not automatically reportable security incidents.

**Example:** Unauthorized alteration of an EPCS record is identified and determined capable of compromising record integrity. Apply the one-business-day reporting rule.

**Exam trap:** Do not automatically apply the theft/significant-loss reporting or DEA Form 106 rules to a prescription-record security incident. Analyze both if the facts implicate both.

- [§1311.215](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)

## UMPJE-R-0252 · Daily backup and retrievable electronic retention

**FEDERAL.** The pharmacy application must back up controlled-substance prescription records daily. Electronic prescription records must be retained electronically for at least two years from creation or receipt, or longer when other applicable law requires. Records must be readable, readily retrievable and available to DEA on request.

When changing application providers or transferring prescription files to another pharmacy, preserve a readable, retrievable electronic format capable of display and printing. Digitally signed records must be migrated with their digital signatures.

**Example:** A pharmacy changes vendors. Exporting screenshots while discarding the original digitally signed electronic records is not sufficient.

**Exam trap:** Distinguish the federal minimum from a longer state retention requirement. Printing for inspection is not permission to destroy the required electronic record.

- [§1311.205(b); §1311.305(a)–(d)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)

## UMPJE-R-0253 · Replacement prescriptions and transmission errors

**FEDERAL.** An electronic controlled prescription is invalid if required prescription information changes during transmission. If a pharmacy receives a paper or oral controlled prescription previously transmitted electronically to the same pharmacy, check the records and void one if both were received. If the electronic prescription was originally transmitted to another pharmacy, check with that pharmacy.

If the original electronic prescription at the other pharmacy was not dispensed, that pharmacy must void or cancel it; if it was dispensed, the receiving pharmacist must not dispense the paper prescription and must void it. Apply the exact applicable replacement pathway and separate prescription validity rules.

**Example:** A patient presents a valid paper prescription after an EPCS failure. The pharmacist checks where the original was sent and whether it was dispensed before proceeding.

**Exam trap:** A replacement is not an initial electronic transfer under §1306.08(e)–(f). A Schedule II fax ordinarily requires the original manually signed prescription before dispensing unless a specified exception applies; emergency oral Schedule II rules are separate.

- [§1306.08(d)–(f); §1306.11](https://www.ecfr.gov/current/title-21/chapter-II/part-1306)
- [§1311.200(g)–(i)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311)

## UMPJE-R-0254 · Central fill: Schedule II record responsibilities

**FEDERAL.** For Schedule II central filling, the retail pharmacy sends the required prescription information to the central fill pharmacy. For a paper original, record CENTRAL FILL and the specified central fill identity, transmitting pharmacist and transmission date; for an electronic prescription, add the specified information to the electronic record. The retail pharmacy retains the original prescription for two years from filling.

Both pharmacies document their parts of the transaction. Retail records include receipt date, delivery method and receiving employee. Central fill retains the transmitted information, retail identity and DEA number, receipt and filling dates, filling pharmacist, and delivery date and method.

**Example:** The retail pharmacy sends a valid Schedule II prescription to a central fill pharmacy, which prepares the medication. Both pharmacies have record obligations; outsourcing filling does not outsource accountability.

**Exam trap:** Central fill requires applicable authorization; it is not simply forwarding a prescription for independent dispensing. State requirements can add restrictions.

- [§1306.15](https://www.ecfr.gov/current/title-21/chapter-II/part-1306)

## UMPJE-R-0255 · Central fill: Schedule III–V and refill accounting

**FEDERAL.** Schedule III–V central fill records must include the number of refills already dispensed and remaining. Retail retains the original prescription for two years from the last refill under the text of §1306.27.

The retail pharmacy must record the transmission and central fill details and its receipt of the filled prescription; central fill records receipt, fill or refill, pharmacist identity and delivery details. These are in addition to the transmitted prescription and refill information.

**Example:** A retail pharmacy sends a Schedule IV refill to central fill. The central fill pharmacy must receive refill accounting information, not merely the medication name and quantity.

**Exam trap:** Central filling does not create new authorized refills or extend a prescription's lawful refill period. The two-year rule does not override longer applicable retention requirements.

- [§1306.27](https://www.ecfr.gov/current/title-21/chapter-II/part-1306)

## UMPJE-R-0256 · Florida: centralized filling is a defined arrangement

**STATE_VARIABLE.** Florida permits centralized prescription filling between pharmacies with the same owner or a written contract specifying services, responsibilities and compliance. Each pharmacy must maintain a policy and procedure manual covering the required matters.

The manual addresses compliance, the pharmacists responsible for dispensing and counseling, tracking, pharmacy identification on labels, data confidentiality and integrity, and quality assurance. Centralized filling under this statute is not considered a prescription transfer or wholesale distribution.

**Example:** Two separately owned Florida pharmacies propose central filling. They need the statutory written agreement and both must maintain required policies.

**Exam trap:** This is a named Florida example, not a national rule. Check federal controlled-substance requirements and the jurisdiction's separate licensing and service restrictions.

- [§465.0265](https://www.flsenate.gov/Laws/Statutes/2026/465.0265)

## UMPJE-R-0257 · Florida: distinguish outpatient devices from facility systems

**STATE_VARIABLE.** Florida's outpatient automated pharmacy system provisions require the statutory location conditions, Board notification of location and changes, and access to live, real-time pharmacist counseling before dispensing. These outpatient systems may not dispense substances controlled under federal or Florida law.

A Florida-licensed pharmacist may supervise the system electronically without being physically present at the system. The statute separately addresses systems serving specified facilities; do not apply the outpatient restriction as a blanket rule for those systems.

**Example:** A Florida outpatient dispensing device offers a Schedule IV drug. Electronic supervision and a counseling link do not remove the outpatient controlled-substance prohibition.

**Exam trap:** This provision does not grant unlimited authority for remote operation of a retail pharmacy or technician final verification. Facility automated systems require their own analysis.

- [§465.0235](https://www.flsenate.gov/Laws/Statutes/2026/465.0235)

## UMPJE-R-0258 · Florida: automation requires testing and documented quality assurance

**STATE_VARIABLE.** Under Florida's outpatient automated pharmacy system provisions, policies address authorized access, stocking, pharmacist verification, patient confidentiality, and quality assurance. The system must be tested before first use, on restart, and following modifications affecting filling, stocking, restocking or verification.

The policies must be reviewed annually with documentation. Preserve the specified policies and quality assurance records for four years. Document required dispensing information and the pharmacist responsible for verifying dosage and directions and providing counseling.

**Example:** A modification changes the system's stocking verification workflow. Do not rely only on the previous annual policy review; perform the required testing.

**Exam trap:** Validation and barcode accuracy do not themselves confer authority to perform final checking. State-specific personnel rules remain a separate unresolved decision family.

- [§465.0235](https://www.flsenate.gov/Laws/Statutes/2026/465.0235)

## Exam essentials

- **EPCS compliance:** Stop immediately on noncompliance notification; resume after compliance notice and relevant updates.
- **Audit:** At least once each calendar day; qualifying incident report within one business day.
- **Records:** Daily backup; federal EPCS minimum two years; preserve digital signatures on migration.
- **Duplicate prescription:** Verify receipt and dispensing at the original destination; apply the correct void/cancel rule.
- **Central fill:** Both pharmacies keep required records; II retention from filling, III–V from last refill under §1306.27.
- **Automation:** Identify setting, actors and state law; no universal final-check authority.

## Changed-fact exercises (unscored)

**A compliant EPCS record is recoverable from a backup, rather than only a screenshot. What changes?**

Recovery may preserve the original electronic record and required signature evidence. Verify the recovered record, audit integrity and prior dispensing before proceeding. A screenshot alone is not enough.

**A pharmacy's audit identifies a routine authorized access change. Is every such event reportable within one business day?**

No. Analyze the audit report and determine whether the event compromised or could compromise prescription record integrity. Report qualifying incidents; audit daily regardless.

**Change the setting from a Florida outpatient automated dispensing device to a system serving a specified long-term care facility. Can the outpatient controlled-substance prohibition be automatically carried over?**

No. Identify the separate facility provisions, then verify controlled-substance and state requirements for that arrangement. This does not establish unrestricted permission.

## MA ONLY

### UMPJE-MA-0062 · Shared pharmacy services: agreements, patient choice and continuity

MA Board Policy 2021-02 §III requires shared pharmacy services in the United States, shared ownership or written agreement, secure shared access, joint responsibility, documented training and annual policy review, and a continuity-of-care plan. Retail pharmacies notify patients and provide an opportunity to opt out.

**Exam reminder:** Do not generalize Massachusetts retail patient opt-out and continuity requirements to all states.

[Board Policy 2021-02 §III, revised February 6, 2025](https://www.mass.gov/doc/2021-02-shared-pharmacy-service-models-including-central-fill-remote-processing-and-telepharmacy-pdf/download)

### UMPJE-MA-0063 · MA central fill: separate license and delivery restrictions

Under MA Board Policy 2021-02 §IV, central fill requires a Massachusetts resident or nonresident retail pharmacy license. Schedule II–V prescriptions return to the originating pharmacy. Massachusetts Schedule VI prescriptions may be delivered to the patient except those requiring MassPAT reporting. The CENTRAL FILL notation is not required for MA Schedule VI. Central filling of sterile or complex nonsterile compounded preparations is prohibited.

**Exam reminder:** Massachusetts Schedule VI is not a federal schedule. Do not assume a direct-to-patient delivery rule for II–V.

[Board Policy 2021-02 §IV, revised February 6, 2025](https://www.mass.gov/doc/2021-02-shared-pharmacy-service-models-including-central-fill-remote-processing-and-telepharmacy-pdf/download)

### UMPJE-MA-0064 · Remote processing versus telepharmacy

MA Board Policy 2021-02 §§V–VI separates remote processing (no final verification or dispensing) from telepharmacy. A Massachusetts-licensed technician may perform remote processing for a Massachusetts retail or institutional pharmacy without onsite pharmacist supervision. Telepharmacy permits remote final product verification and clinical pharmacist services within the policy's licensure, technology and record conditions; at least one licensed pharmacist must be onsite at the dispensing pharmacy.

**Exam reminder:** Remote final verification does not authorize a pharmacist-free MA dispensing site. Verify the actor, function and service location.

[Board Policy 2021-02 §§V–VI, revised February 6, 2025](https://www.mass.gov/doc/2021-02-shared-pharmacy-service-models-including-central-fill-remote-processing-and-telepharmacy-pdf/download)


## Open limitations

- Detailed remote processing, technician loading, barcode final-check delegation and standalone telepharmacy authorizations across states
- MA automated dispensing devices: full current primary policy and exact authorized roles and setting exceptions; direct source access incomplete
- Cross-jurisdiction prevalence and common-state promotion; no national numerical rule inferred from Florida or Massachusetts
- HIPAA technical safeguards: coordinate with Chapter 08 and separately check current rulemaking before expanding
