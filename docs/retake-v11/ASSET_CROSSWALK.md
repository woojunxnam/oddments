# Existing Learn and Retake: asset comparison and preliminary integration crosswalk

Baseline f372da5c88d5e40a9712208b0e9e3042358e9be6, inspected site/index.html, site/retake/index.html, existing V10 curriculum and remaining-work ledger. Scope: all 33 existing Learn cards (6 groups, 27 English links, 6 Korean-only). This is a **topic-level proposal**, not a completed section/rule/item audit. The exact old URLs are retained in [asset-crosswalk.json](asset-crosswalk.json); current V10 unit IDs are canonical. Candidate links identify where to inspect individual paragraphs; not automatic copying or exclusive allocation.

| Existing Learn topic | English guide? | Candidate canonical units |
|---|---|---|
| Legal foundations | Korean only | C01.01 |
| Pharmacist licensure & continuing education | Yes | C01.02, C01.03, C01.07 |
| Interns, technicians & supervision | Yes | C01.04, C01.05, C01.06 |
| Pharmacy licensing & manager of record | Yes | C07.01, C07.02, C07.03, C07.08 |
| Discipline & inspection | Korean only | C01.07, C07.03, C07.07, C07.08, C08.06 |
| Schedules, DEA & MCSR | Yes | C02.01, C02.02, C02.04, C06.01 |
| Prescription validity & required elements | Yes | C03.01, C03.02, C03.03, C03.04 |
| Schedule II core rules | Yes | C03.03, C03.04, C04.01, C04.02, C06.04, C06.05 |
| Schedule II partial fills & out-of-state prescriptions | Yes | C03.01, C03.02, C03.04, C04.02 |
| Refills & transfers | Yes | C04.01, C04.03 |
| MassPAT, opioids & OUD | Yes | C03.03, C03.05, C04.02, C05.04, C05.06, C06.08 |
| Prescription labeling & interchange | Yes | C04.04, C04.06 |
| Packaging & returns | Korean only | C04.05, C04.07 |
| Counseling & DUR | Yes | C05.01, C05.02 |
| REMS & restricted distribution | Yes | C09.03 |
| Privacy & confidentiality | Yes | C09.04 |
| Immunization & medication administration | Yes | C05.03, C05.06 |
| Collaborative drug therapy management | Yes | C05.05 |
| Pharmacist prescribing & public health | Yes | C05.03, C05.04, C05.06, C09.05 |
| Restricted sales | Korean only | C02.03, C02.04 |
| Ordering & inventory | Yes | C06.02, C06.03, C06.04 |
| Security, loss & disposal | Yes | C06.05, C06.06, C06.07 |
| Storage & shipping | Yes | C04.08, C07.04, C06.05 |
| Shared services, automation & institutional pharmacy | Yes | C07.05, C07.06, C07.09 |
| Quality improvement & reporting | Korean only | C07.07, C06.06, C08.07 |
| Environmental monitoring | Korean only | C08.02, C08.03, C08.04, C08.06, C08.07 |
| Nonsterile compounding | Yes | C08.01, C08.02, C08.06 |
| Sterile compounding | Yes | C08.01, C08.03, C08.06, C08.07 |
| Hazardous drugs, outsourcing & nuclear pharmacy | Yes | C08.04, C08.05, C08.08 |
| FDA, DSCSA & drug recalls | Yes | C09.01, C09.02, C09.03 |
| Deadlines, quantities & record retention | Yes | Cross-course reference linked to canonical units |
| Drug directory: generic, brand & schedule | Yes | C02.02 |
| Legal conflicts & effective dates | Yes | Cross-course reference linked to canonical units |

### Concrete integration examples
- Label-interchange: C04.04 (container labels) and C04.06 (substitution). Use retake labeling, master required-documents, labeling practice and Speed Run evidence; distinguish order, record and container fields (related C03.02/C07.09), and packaging (C04.05). New canonical explanation + rule anchor, not two guides under one heading.
- Schedules-registration: split drug classification/formulations (C02.01–.04 as applicable) from DEA/MCSR credential lifecycle (C06.01); add existing classification lab and forms/registration tables. Never merge MA and federal schedule definitions without preserving scope.
- Pharmacy-MOR and discipline-inspection: separate individual discipline C01.07 from pharmacy facility lifecycle, inspections and facility discipline C07.01/.02/.03/.07/.08 and specialty C08.06. Use existing retake facility, required-documents and inspection materials. The same clock has one owner.
- Refills-transfer: C04.01/.03; link C04.02 when partial/emergency applies, C03 prescription validity when relevant. Reconcile prior retake correction and controlled pathways guides.
- Compounding: distinguish nonsterile, sterile, HD, nuclear, federal framework, facility lifecycle, outsourcing and compounding quality. Incorporate previous notes and retake technical tables only after exact scope/edition checks.
- Numbers/records, drug directory, open register: shared lookup/reference views derived from actual canonical rule anchors, not competing textbooks.

## Practice / reference assets and integration contract

| Existing asset | Where to inspect | Desired role |
|---|---|---|
| Main Mock A–H (8 x 120) | site/mpje-side-notes/exam-simulation-30/ | Comprehensive assessment, unchanged form/revision/history; optional note-linked post-exam review |
| Mixed mocks, Random 10, 48 five-question sets | same directory | supplementary drills, trace actual reuse; never claim mixed is fresh merely by shuffle |
| Existing banks, released/preview/held | data/questions/, site/verified-law/, site/practice-expansion/, site/draft-practice/, site/legacy.html | retain existing status; audit eligible practice links, archive originals |
| Retake 41 sessions / 600 recall records | site/retake/study-data.json, study.html, recall.html, study-engine.mjs | map by actual existing session and card IDs to canonical unit; preserve versioned history |
| Retake Speed Run 54 x 20 + focused study notes | site/retake/speed-run/catalog.json and engine | note/item trace, filtered unit entry and return; preserve set IDs, author preview and weak retry |
| Retake labeling 10 and advanced 290 | site/retake/content.json, practice.html, advanced-practice.html and associated data/engine | check exact applicable claim, integrate practice and rationale into unit flow; preserve keys/revisions |
| Retake baseline 60 | site/retake/diagnostic-data.json, diagnostic.html | separate diagnostic with delayed feedback; connect results to units |
| Retake Mock A–C | site/retake/mock-a-data.json, mock-b-data.json, mock-c-data.json and mock*.html | separate named forms from Main A–C, no history mixing |
| Main notes daily/flashcards/drug directory | site/notes/, site/mpje-side-notes/drug-memorization/ | read existing history, dedup at concept level, link relevant canonical rules |
| Retake master tables, required-documents, drug lab, mastery | site/retake/master-tables.html, required-documents-master.html, drug-schedule-lab.html, mastery.html | lookup generated/reconciled to canonical rules, filtered review by owner |
| V10 source research | docs/retake-v10/ | audit evidence and source closure, never learner-facing competing curriculum |

Existing curriculum validates 41 legacy session and 54 legacy set primary owners; import these links rather than reinventing. Next step is to expand to per-section, per-rule, per-question/card, version/status and exact anchor. Do not consider this file proof that notes have been read, legally reconciled, merged or published. Question set ownership is not the same as question decision coverage. Every asset requires a documented disposition and every unit needs a gap analysis.
