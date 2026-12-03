# Chapter 23 — Phase 1B Batch 2 supplement

**Study Preview / AUDIT_PENDING** · checked 2026-12-03 · federal baseline only. See [batch status](README.md).

## CSOS eligibility, schedule and location — UMPJE-R-0082

**Rule.** The signer of the latest DEA registration/renewal application, an authorized registration applicant signer, or a person with power of attorney to sign controlled orders may obtain a DEA CSOS certificate. Its ordering scope is limited to authorized schedules and any narrower POA scope. A purchaser must obtain a separate CSOS certificate for every registered location for which Schedule I–II orders will be signed. The registrant designates a coordinator and remains responsible.

**Conditions and exceptions.** POA does not authorize every schedule or prescribe; a coordinator is not automatically an authorized signer.

**Exam reminder.** CSOS is stock ordering; EPCS is patient prescribing.

**Authority:** [1311.10; 1311.15; 1311.20; 1311.35](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-B). Checked 2026-12-03.

## CSOS private key: 24 hours — UMPJE-R-0083

**Rule.** Only the certificate holder may access or use the certificate and private key. Use required secure storage; protect against unauthorized use and do not make backup copies of the private key. Report substantiated loss, theft or compromise of the private key or password to the Certification Authority by revocation request within 24 hours. Apply for a new certificate after revocation.

**Conditions and exceptions.** This is not the DEA Form 106 theft/significant-loss clock for controlled inventory.

**Exam reminder.** 24 hours from substantiation — certificate holder and key/password.

**Authority:** [1311.30(a)–(e)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-B). Checked 2026-12-03.

## CSOS renewal and expiration — UMPJE-R-0084

**Rule.** A CSOS certificate expires with the DEA registration on which it is based. Generate a new key pair and obtain a new certificate at registration expiration or when underlying information changes. The Certification Authority notifies holders 45 days before expiration. Before expiry, online renewal is available twice; every third renewal requires a new application and documentation. Expired before applying: submit a new application and required documentation.

**Conditions and exceptions.** Changing registration name/address, subscriber name or authorized schedules can require a new certificate even before expiration.

**Exam reminder.** 45-day notice is not an extension of validity.

**Authority:** [1311.40(a)–(d)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-B). Checked 2026-12-03.

## CSOS departure or privilege revocation: six hours — UMPJE-R-0085

**Rule.** A registrant granting POA must notify the DEA Certification Authority within six hours after the individual leaves employment or loses privileges; advance notice may be given where applicable. Keep a list of persons granted POA to sign controlled orders.

**Conditions and exceptions.** The separate 24-hour key/password compromise duty rests with the certificate holder. Distinguish revoking ordering authority from ordinary controlled-stock theft reporting.

**Exam reminder.** Six hours: registrant and departed/revoked POA holder.

**Authority:** [1311.45(a)–(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-B). Checked 2026-12-03.

## Supplier checks before filling CSOS orders — UMPJE-R-0086

**Rule.** Before filling a digitally signed order, the recipient verifies signature and order integrity, certificate expiration against the signing date, certificate validity using the revocation list, and ordering authority using certificate extension data. Cached revocation lists may be used only until they expire.

**Conditions and exceptions.** An electronic file with a visible typed name is not a substitute for a valid digitally signed order.

**Exam reminder.** Check identity/integrity, date, revocation and authority before fulfillment.

**Authority:** [1311.50(a)–(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1311/subpart-B). Checked 2026-12-03.


## Draft questions — not publicly scored

### UMPJE-Q-0046

A purchaser orders Schedule II stock for two separately registered locations using CSOS. What certificate arrangement is required?

A. One certificate for all locations by common ownership
B. A separate CSOS certificate for each registered ordering location
C. One certificate for each patient prescription

**Proposed key: B.**

- A — Ownership alone is not an exception.
- B — 1311.35 requires separate location certificates.
- C — CSOS covers orders, not patient prescriptions.

Rule: UMPJE-R-0082.

### UMPJE-Q-0047

What is the reporting interval after substantiation that a CSOS private key has been compromised?

A. 6 hours
B. 45 days
C. 24 hours

**Proposed key: C.**

- A — Six hours covers a registrant's POA departure/revocation report.
- B — 45 days is unrelated to the key-compromise rule.
- C — 1311.30(e) uses 24 hours from substantiation.

Rule: UMPJE-R-0083.

### UMPJE-Q-0048

What is the CSOS registrant's reporting deadline when a POA holder leaves employment?

A. 6 hours
B. 24 hours
C. Two business days

**Proposed key: A.**

- A — 1311.45(a) specifies six hours.
- B — 24 hours is the private-key compromise pathway.
- C — The rule is not a two-business-day clock.

Rule: UMPJE-R-0085.

### UMPJE-Q-0049

Before filling a digitally signed order, which date does the supplier compare with the certificate expiration?

A. The next inventory date
B. The date of the patient's prescription
C. The date the order was signed

**Proposed key: C.**

- A — The inventory date is unrelated.
- B — CSOS is an order for stock.
- C — 1311.50(a)(2) checks validity against the signing date.

Rule: UMPJE-R-0086.


## Remaining holds

See overall batch ledger; remaining objectives are partial.
