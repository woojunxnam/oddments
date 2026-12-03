# Chapter 13 — Prescription Transfers and PDMP

> **Phase 1A — author-revised study draft.** 2026-12-03. Independent audit findings addressed in [the disposition ledger](audit/PHASE1A_PREVIEW_ADJUDICATION.md). Not final approval; remaining HOLD topics excluded from the public Study Preview. Original audit and unresolved gates remain available.

## 1. Simple explanation

Separate an initial-dispensing transfer from a transfer for refills. Federal authorization for an eligible electronic Schedule II–V prescription is not a universal authorization to transfer all controlled prescriptions. State law must also permit the transfer.

## 2. Learning objectives addressed in part

- `UMPJE-CH13-U01` — Initial controlled electronic prescription transfer prerequisites
- `UMPJE-CH13-U02` — Controlled refill transfers and transfer-frequency conditions
- `UMPJE-CH13-U03` — Shared real-time databases and authorized transfer personnel
- `UMPJE-CH13-U04` — Sending and receiving pharmacy transfer-record fields

## 3. Federal rule breakdown

### Initial dispensing transfer of an electronic controlled prescription — UMPJE-R-0025

**Rule.** A previously unfilled electronic Schedule II–V controlled prescription may be transferred once at the patient's request between retail pharmacies for initial dispensing, if allowable under state and other applicable law. Send the prescription in electronic form without conversion or alteration of required content; a change to required content invalidates it. Communication is directly between two licensed pharmacists as federally defined in 1300.01(b). Authorized refills transfer with the prescription.

**When it applies.** Unfilled EPCS; initial dispensing; retail pharmacies; patient request.

**Limits and exceptions.** This is not a refill transfer or authority to transfer a paper prescription for initial dispensing. Under 1300.01(b), the federal term pharmacist includes a state-licensed pharmacist and another person authorized by that state to dispense controlled substances under a pharmacist licensed by the state. A qualifying supervised intern may meet that definition; actual state permission and required supervision control. Do not infer independent technician authority. DEA EPCS Q&A (October 6, 2023) expressly applies this definition to initial electronic transfer communication. DEA does not mandate a particular communication medium between the eligible personnel, but the prescription itself must remain electronic.

**Why this matters.** Do not use the old blanket statement that Schedule II prescriptions can never transfer.

**Authority:** [21 CFR 1306.08(e)–(i)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306); text snapshot 2026-12-01.

### Initial transfer records — UMPJE-R-0026

**Rule.** The sender records transferred status, destination pharmacy name/address/DEA registration number, receiving pharmacist name, transfer date and sending pharmacist name. The receiver adds the word “transfer”, originating pharmacy name/address/DEA registration number, transferring pharmacist name, date and receiving pharmacist name. Both pharmacies retain the records for two years from transfer.

**When it applies.** Electronic controlled prescription transferred for initial dispensing.

**Limits and exceptions.** The receiving record must identify the transfer. Software may capture required fields, but the pharmacists must ensure the data are complete and accurate. Both pharmacies retain records for two years from the transfer date.

**Why this matters.** The retention trigger is transfer date, not the last refill.

**Authority:** [21 CFR 1306.08(f),(h)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306); text snapshot 2026-12-01.

### Refill transfer frequency and personnel — UMPJE-R-0027

**Rule.** Schedule III–V prescription information may be transferred for refill dispensing on a one-time basis, except pharmacies sharing a real-time online database may transfer up to the authorized and legally permitted refills. The transfer must be communicated directly between two licensed pharmacists and permitted under applicable state or other law.

**When it applies.** Existing Schedule III–V prescription transferred for refill dispensing.

**Limits and exceptions.** A shared database does not create refills; a common record must meet the manual transfer information requirements in 1306.25(d). Schedule II is excluded. Under 1300.01(b), the federal term pharmacist includes a state-licensed pharmacist and another person authorized by that state to dispense controlled substances under a pharmacist licensed by the state. A qualifying supervised intern may meet that definition; actual state permission and required supervision control. Do not infer independent technician authority.

**Why this matters.** Determine whether the prescription is unfilled or is being transferred for a refill.

**Authority:** [21 CFR 1306.25(a),(b)(1),(e)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306); text snapshot 2026-12-01.

### Refill transfer records and retention — UMPJE-R-0028

**Rule.** For a paper refill transfer, the sending pharmacist writes “VOID” on the face and records the receiving pharmacy name/address/DEA number and receiving pharmacist on the reverse, plus date and sending pharmacist. For electronic prescriptions, add transferred status and corresponding details to the electronic record. The receiving paper/oral record is marked “transfer” and contains all 1306.05 fields, original issue date, original refill authorization, first dispensing date, valid remaining refills, prior refill dates/locations, transferring and original pharmacy names/addresses/DEA numbers/prescription numbers, and sending pharmacist. Electronic transfers include original EPCS data, first dispensing date, remaining refills, dates/locations of earlier refills, transferring pharmacy identifiers and prescription number for each dispensing, sender pharmacist, and original filling pharmacy identifiers if different. The receiver creates an electronic record with all transferred data and receiver name. Retain original and transferred prescriptions for two years from last refill.

**When it applies.** Refill transfer under 1306.25, including shared-database transfers.

**Limits and exceptions.** Pharmacies accessing the same electronic record must satisfy the information requirements of manual transfer. This is a refill transfer, not the separate two-year-from-transfer initial EPCS record rule.

**Why this matters.** Initial EPCS transfer retention starts at transfer; refill transfer retention starts at the last refill.

**Authority:** [21 CFR 1306.25(b)–(d)](https://www.ecfr.gov/current/title-21/chapter-II/part-1306); text snapshot 2026-12-01.

## 4. Real-world examples and decision points

- A patient requests transfer of an eligible, never-filled electronic Schedule II prescription between retail pharmacies. Analyze initial EPCS transfer, including state-law permission, rather than refill transfer.
- Both pharmacies must retain the records. Determine whether the two-year period begins at the initial transfer or the last refill.

## 5. Rapid review

| Concept | Federal rule or decision point | Reference ID |
|---|---|---|
| Initial dispensing transfer of an electronic controlled prescription | Do not use the old blanket statement that Schedule II prescriptions can never transfer. | UMPJE-R-0025 |
| Initial transfer records | The retention trigger is transfer date, not the last refill. | UMPJE-R-0026 |
| Refill transfer frequency and personnel | Determine whether the prescription is unfilled or is being transferred for a refill. | UMPJE-R-0027 |
| Refill transfer records and retention | Initial EPCS transfer retention starts at transfer; refill transfer retention starts at the last refill. | UMPJE-R-0028 |

### Numbers with their triggers

| Number | Trigger | Meaning |
|---|---|---|
| 1 transfer | Initial dispensing of eligible electronic prescription | One-time pathway (UMPJE-R-0025) |
| 2 years | Date of initial-dispensing transfer | Record retention at both pharmacies (UMPJE-R-0026) |
| 2 years | Date of last refill | Refill-transfer record retention (UMPJE-R-0028) |

## 6. Federal versus state law

These rules establish the verified federal baseline for the stated facts only. A state can impose different or additional requirements within its legal authority. Do not treat a federal permission as authority to ignore applicable state restrictions. When a question asks for a state-specific deadline or authorization, identify the jurisdiction and governing rule. No Massachusetts-specific rule is being generalized here.

## 7. Original practice questions — draft, not released

Each item is a three-option single-best-answer question, independently authored from the cited law. Assume the specified federal rule applies; no additional state restriction is present unless stated. Answers are provided for editorial review; scoring and public delivery are disabled until the release gates are met.

### UMPJE-Q-0010

An eligible unfilled electronic Schedule II prescription is transferred between retail pharmacies for initial dispensing under applicable law. How many initial-dispensing transfers does the federal pathway permit?

A. One
B. Two
C. As many as the patient requests

**Proposed answer: A.**

- A — 1306.08(e) permits one qualifying initial transfer.
- B — The initial transfer is a one-time pathway.
- C — Patient request does not remove the one-time limit.

Rule references: UMPJE-R-0025.

### UMPJE-Q-0011

Which event starts the two-year record-retention period for a qualifying initial-dispensing electronic controlled prescription transfer?

A. The date of issue of the original prescription
B. The date of first dispensing by the receiving pharmacy
C. The date of the transfer

**Proposed answer: C.**

- A — Issue date is not this transfer-record trigger.
- B — Dispensing date is not this transfer-retention trigger.
- C — 1306.08(h) measures retention from transfer date.

Rule references: UMPJE-R-0026, UMPJE-R-0028.

### UMPJE-Q-0012

Two pharmacies share a qualifying real-time online database. Under federal law, what limits their Schedule III–V refill transfers when state law permits?

A. The remaining authorized and legally permitted refills
B. One transfer even when both pharmacies share a real-time database
C. An unlimited number of transfers regardless of remaining authorized refills

**Proposed answer: A.**

- A — The shared-database exception remains limited by law and prescriber authorization.
- B — 1306.25(a) provides an exception to the one-time limit for a qualifying real-time database.
- C — Shared access does not create new refills.

Rule references: UMPJE-R-0027.

## 8. Open coverage and release status

- UMPJE-CH13-U05: Noncontrolled transfers, electronic records and state-law constraints — not yet drafted in this batch.
- UMPJE-CH13-U06: Transfers versus forwarding, central fill and change of pharmacy — not yet drafted in this batch.
- UMPJE-CH13-U07: PDMP purpose, authorized users, privacy and misuse — not yet drafted in this batch.
- UMPJE-CH13-U08: Reporting covered drugs, required fields, timing and correction — not yet drafted in this batch.
- UMPJE-CH13-U09: Mandatory query triggers, exemptions and delegation — not yet drafted in this batch.
- UMPJE-CH13-U10: Interstate data sharing and access restrictions — not yet drafted in this batch.

Even the objectives listed in section 2 are only partially covered until the remaining atomic claims and the independent review are complete. No unit is marked complete. No questions or memorization cards are released.

## 9. Official sources

- [21 CFR Part 1306 — Prescriptions](https://www.ecfr.gov/current/title-21/chapter-II/part-1306) (displayed text as of 2026-12-01; checked 2026-12-03).

Amendment date for UMPJE-R-0025: 2023-08-28 ([Federal Register](https://www.federalregister.gov/d/2023-15847)); this date concerns the relevant regulatory amendment, not all older duties.

Amendment date for UMPJE-R-0026: 2023-08-28 ([Federal Register](https://www.federalregister.gov/d/2023-15847)); this date concerns the relevant regulatory amendment, not all older duties.

## Supplemental authorities from audit corrections

- UMPJE-R-0025: [1300.01(b) — pharmacist](https://www.ecfr.gov/current/title-21/chapter-II/part-1300/section-1300.01)
- UMPJE-R-0027: [1300.01(b) — pharmacist](https://www.ecfr.gov/current/title-21/chapter-II/part-1300/section-1300.01)
- [DEA EPCS Q&A (October 6, 2023)](https://www.deadiversion.usdoj.gov/faq/epcs-faq.html) — nonbinding interpretation of transfer communication.
