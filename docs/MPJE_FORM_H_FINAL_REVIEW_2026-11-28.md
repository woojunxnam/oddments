# Form H — bounded final legal and item review
Date: 2026-11-28
Status: **ITEM REVIEW COMPLETE; TARGETED SOURCE RECHECK COMPLETE; NOT RELEASED.** This is an AI editorial review of the author draft, not independent human pharmacist/legal certification or a fresh exhaustive source-by-source legal sign-off.

## Scope and results
Reviewed H001–H120 stems, all 600 option texts and their answer-key assignments against the legal decisions and citations in the four JSON files, starting from commit 06e05b52a233e76cf8ac823eafc6992a44fb2843. Rechecked high-risk current law and overlapping regulation/policy wording with official Massachusetts and federal source text and codified copies. Selected rationales received detailed source review; all 600 were checked automatically for key/rationale polarity, not all 600 independently source-verified. No changes to Forms A–G, exam histories, or production pages.

Independent structural checks before edits: 120 ordered unique IDs, 120 unique normalized H stems, 600 distinct-in-item choices and rationales with key polarity, valid SBA/SATA key counts, critical-error flags only on incorrect options, 22 competencies, area counts 26/40/29/25, 72 SBA and 48 SATA, tiers 36 direct/60 scenario/24 integrated, zero errors. SBA positions A/B/C/D/E: 13/15/16/15/13; SATA 2/3/4 correct: 13/30/5. No new A–G similarity scan performed (prior batch audit is retained as historical evidence). No psychometric validation.

## Corrections incorporated
- H043: distinguish the annual vaccinating-pharmacist policy from the text of the biennial CE renewal requirement. Clarified both relevant rationales and added codified regulation cross-reference.
- H056: clarify MOR discrepancy investigation and current reporting scope; 247 CMR 9.21(8)(c) and Policy 2026-01 must be read with applicable federal/state reporting duties. Explicitly distinguish unconfirmed losses from covered confirmed losses/thefts under the Board policy. Retain the key.
- H110: expressly test the text of Policy 2023-04 rather than asserting its older quantity as controlling current law. Clarify the different quantity in the later 247 CMR 9.04(12), effective 12/6/2024, and the policy-specific PMP exclusion. In practice follow governing law and obtain Board clarification where authority appears inconsistent. Retain the key. Naming this specific policy is an intentional exception to the default no-source-hint preference, necessary to identify the authority being tested.

Post-edit verification at f334fad96aa7404785feeb901b7abaa81f622f1d: 120 IDs, 600 choices, 120 unique H stems, zero detected structural or key-polarity errors; all 120 answer keys and area/competency/type/tier fields unchanged; exactly H043/H056/H110 changed, remaining 117 identical to baseline. Existing batch audits reflect the pre-review drafts.

## Targeted legal evidence reviewed
- NABP legacy competency statements apply to exams before March 1, 2027: https://nabp.pharmacy/programs/examinations/mpje/competency-statements/
- Professional practice standards, including hospital recipient restrictions, work hours, returns, pharmacy operation, identification, APS, and security: https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-9-04 ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-9-10 ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-9-19 ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-9-21
- Interstate prescribing and quantity/validity: https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section18 ; https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section23
- 2026 pharmacist prescribing and administration guidance: https://www.mass.gov/doc/pharmacist-prescribing-of-certain-medications/download ; https://www.mass.gov/doc/pharmacist-administration-of-medications-pdf/download
- E-prescribing exceptions: https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download
- Vaccine policy and continuing education: https://www.mass.gov/doc/2023-02-vaccine-administration-pdf/download ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-4-03 ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-4-06
- Intern supervision and Schedule II handling: https://www.mass.gov/doc/2026-02-ratios-supervision-and-dedicated-training-personnel/download ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-8-05
- Loss/theft and sterile environmental monitoring: https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download ; https://www.mass.gov/doc/2026-03-action-level-environmental-monitoring-results/download
- Defective preparations: https://www.mass.gov/doc/2024-04-defective-drug-preparations-pdf/download
- Prescription changes and continuity: https://www.mass.gov/doc/2018-01-permitted-prescription-changes-and-additions-pdf/download ; https://www.mass.gov/doc/2023-04-continuity-of-care-pdf/download
- Federal partial fills and transfer clocks: https://www.law.cornell.edu/cfr/text/21/1306.13 ; https://www.law.cornell.edu/cfr/text/21/1306.08 ; https://www.law.cornell.edu/cfr/text/21/1306.25
- HIPAA access exception: https://www.hhs.gov/hipaa/for-professionals/faq/under-what-circumstances-may-a-covered-entity/index.html
- Packaging: https://www.law.cornell.edu/cfr/text/16/1700.14
- Disciplinary reporting and closure: https://www.law.cornell.edu/regulations/massachusetts/247-CMR-10-03 ; https://www.law.cornell.edu/regulations/massachusetts/247-CMR-6-13

Several official PDF direct fetch/image requests returned HTTP 403; indexed official text or codified regulation copies were available for the targeted checks. Not all cited source URLs or every option's current legal basis were independently revalidated in this pass; this report must not be treated as an exhaustive independent legal approval. No confirmed key error was found in this bounded pass; that does not prove there are none.

## Release gates remaining
1. Integrate the 120-question H exam, fixed manifest, 150-minute flow, SBA/exact-match SATA, resume/expiration, review/retake and isolated history; maintain existing banks/history.
2. Run actual browser/mobile/desktop regression tests, verify full scoring including unanswered and partial SATA, and confirm final public page/asset only after merge. H PR #299 remains draft until release checks.
3. F PR #297 was independently observed open, draft and mergeable=false on 2026-11-28. Resolve its merge status and check its separate browser/deployment gate before EFGH mixes.
