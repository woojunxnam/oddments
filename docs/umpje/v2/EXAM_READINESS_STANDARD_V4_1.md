# V4.1 — Exam-first study-note conversion and acceptance standard

Adopted 2026-12-08 as a focused implementation addendum to [V4 Master Plan](UMPJE_MASTER_PLAN_V4.md). No restart. No replacement of validated legal research, canonical IDs, protected original notes, existing drafts, or the all-adopter and independent-review gates. The project deliverable is a beginner-friendly English study guide that supports correct answers to pharmacy-law decisions, not an accumulation of legal sources. This addendum changes work order and teaching acceptance, not the legal evidence threshold or NABP's rules.

## A. Verified checkpoint, and what it means

Research baseline: 18e66e657e9714311ad842a1dfce4e32ab00c519; public source baseline: 0ef91e5ef31aaf89232574781a9efc37971f656c. 29/29 numbered chapter drafts; 258/300 objectives with partial V4 author review; 42 still pending; 18 chapters have partial review of every listed objective; 0 independently verified complete chapters/units. Chapter 00 and 6/8 appendix previews in source, 0 independently complete. 272 question drafts frozen. 88 state propositions, 1,232 comparison cells: 660 conditional (657 active + 3 scheduled), 223 HOLD, 349 PENDING. These are not correctness, pass probability, or student readiness percentages. A conditional cell may confirm a variation rather than the same national answer.

Targeted public-source inspection on 2026-12-08 found:
- Chapter 02 still places Ohio-specific staffing counts, CE, technician permissions and remote limits in Exam Essentials. Research and public content are not fully synchronized.
- Chapter 06 has the modern USP study table but also an older Missouri/Ohio-centered Exam Essentials table and example. A learner cannot know which numbers to memorize nationally from the heading alone.
- Chapter 11 contains useful concrete federal decisions but also a named-state cue in the main memorization table.
- Chapter 25 has improved integrated liability/CQI decisions and optional local research; precise, evidence-supported state-common numeric extraction still needs work.
- A01 is an initial limited federal reference, not an exhaustive master deadline table.

This is a targeted diagnostic of five pages, not a claim of whole-book audit. Inspect all remaining pages and both branches before chapter closure. GitHub source storage and prior deployments are distinct from current production behavior; latest public workflow was not complete at the checkpoint.

## B. Official exam boundary

Use [NABP UMPJE scope](https://nabp.pharmacy/programs/examinations/mpje/uniform-mpje/), [official FAQ](https://nabp.pharmacy/help/is-the-uniform-mpje-considered-a-universal-law-exam/) and [official outline](https://nabp.pharmacy/wp-content/uploads/Uniform-MPJE-Content-Outline.pdf) as checked 2026-12-08. The exam covers applicable federal law and shared state-law principles; state-specific MPJE is different. Official scored-domain weights are 30/30/20/20; no official per-chapter frequency, minimum state-agreement percentage or disclosed item pool is assumed. The 13 operational adopters plus scheduled Colorado are a required research pool, not an exclusive official question-source pool. Retain V4's broader-state corroboration and majority-of-50 editorial gates when making those express claims. Do not copy protected exam questions or use restricted sources. Public format/blueprint metadata only. No new formal or informal question-bank items, scores, quizzes or mocks until the existing notes-first gate; short worked explanations (not question items) are permitted.

## C. Teaching from answer to law, not law to citation

For every objective, identify the entry-level pharmacy decision before doing more research. Ask what a student must recall or distinguish to choose a lawful answer. Write an original rule in clear English, identify the actor, setting, product/schedule, permitted/required/prohibited action, trigger, conditions, exception and outcome. Link it to current primary authority. If the source is guidance or technical standard, label its authority and version; do not elevate it to law.

Every learner-facing rule belongs to one of these dispositions:
- MEMORIZE — verified applicable federal requirements or correctly scoped professional-standard numbers, elements, forms, roles and limits. Include units, start event, ending event, and exceptions. Mark provisional technical facts and version boundaries.
- COMMON STATE RULE / NUMBER — matched state law supports a precisely scoped shared decision. Extract actual values, not just a count of reviewed states. Promote only to the extent evidence gates support it; never turn the most frequent value in the adopter sample into a nationwide answer without further corroboration. A candidate is not an approved common rule.
- APPLY — a concrete, source-supported decision tree with branches for facts that change the legal result. Do not give a generic “check state law” as the only lesson. When jurisdiction matters, show conditional outcomes and explicitly separate local law.
- STATE-SPECIFIC / OPTIONAL — named-state details, contrary examples, source evidence and Massachusetts comparisons. No local numbers or unqualified local answers in national Exam Essentials, rapid recall or core tables.
- HOLD — insufficient, conflicting, outdated, unlicensed or inaccessible evidence; record the material gap, precise question, next source, and affected objectives. Teach separately supported concepts without claiming completion.

For each materially state-dependent numerical rule, use an internal normalized value ledger: actor, task, setting, drug class, exact requirement, value/unit, trigger, exception, official URL/version; tally identical values, differing values, no analogue/not applicable with reason, and unknown across the full relevant adopter pool; separately label Colorado until operational. Never tally heterogeneous clocks or conflicting scopes together, e.g., routine prescription retention vs controlled inventory retention; notice date vs occurrence date; work days vs calendar days; annual vs biennial. Reuse the existing proposition/official evidence; do not duplicate research credit. Prioritize high-value unresolved cells capable of changing a student's answer, rather than low-value local minutiae. Expand beyond participating states when necessary to substantiate broader claims. A material unresolved state issue remains a blocker for final approval, not an excuse to invent a common number.

## D. Required student-facing chapter layout

1. What you must know — concise learning goals, source-linked official outline identifiers.
2. Exam Essentials — concrete must-memorize numbers, elements and actor/action rules, with conditions. No named-state bias.
3. Understand the rule — simple explanation and a compact decision/comparison table or sequence when useful.
4. Exceptions and exam traps — identify the single fact that changes the legal result; compare similar forms, clocks and roles.
5. Worked pharmacy situations — original short explanatory examples and changed-fact distinctions (not a new quiz or question bank).
6. Final rapid recall — short English checklist of what to memorize and what to be able to apply; include links back to relevant appendices.
7. Official references and optional local evidence — detailed citations, operative-date/version limitations, state comparison and MA-only material; keep research counts out of the main lesson.

Keep useful existing explanations and tables; revise in place rather than regenerating the whole chapter. No forced quotas of rows, examples or words. A chapter is not improved by merely relocating an ID or adding citations. Avoid dense legal reporting language in core student notes. Preserve direct anchors, existing IDs and previous unscored exercises, with local/MA exercises clearly labeled and optional. Do not generate new test questions in this phase.

## E. Exam-readiness acceptance gate (separate from partial research)

For every chapter/appendix record PASS, PARTIAL or HOLD for:
- Blueprint and objective coverage: each material objective maps to a specific learning anchor; no missing high-value decision.
- Answerability: a learner can identify the rule and choose the lawful action from the notes alone in each material pathway. Inspect what fact changes the result. Internal editorial reasoning, not a scored learner experiment or question-bank creation.
- Memorization completeness: all supported key numbers, clocks, forms, roles and required elements have precise units, scope, exceptions; candidate or local figures cannot silently become national answers.
- Legal scope: authoritative current evidence and applicable edition, contrary evidence, unresolved cells and scope limits; no unsourced legal conclusions.
- Cross-topic consistency: same rule and version in all chapters and A01–A08; no contradictory tables.
- Readability and implementation: straightforward English, concise examples, optional legal-research details, existing IDs, valid anchors and accessible mobile tables. Verify actual public page/CI for the exact commit. No claim of full release before independent legal and educational review.

Track separate objective coverage, concrete memorization-rule readiness, decision-pathway readiness, material blockers, public synchronization and independent verification. Establish real counts from audit; do not invent an overall score or infer readiness from the number of sources. Official 30/30/20/20 domain weighting guides attention without invented subtopic frequencies.

## F. Updated work sequence, no restart

E0: Preserve current checkpoints. Finish targeted student-facing correction of public Chapters 02, 06 and other already identified stale/local essentials; compare research and main, publish only appropriately scoped changes. Reuse vetted research and do not merge blindly. Update source-side navigation/summary consistently; verify production separately.
E1/E2/E3: Close 42 pending objectives in high-value packs; each pack completes an answerability-oriented lesson at the same time as bounded legal verification. Existing partial coverage is reused. Then run the same conversion gate on all previously reviewed chapters; not a second wholesale legal survey. Use targeted research for remaining high-impact material blockers and normalized shared-number extraction. Complete A01–A08 (A07/A08 still missing) and orientation. Retain mandatory all-adopter, source-current, permissions, original-source preservation and independent release controls.
E4: Whole-book cross-chapter/appendix integration; inspect each chapter against the official outline and the gate, document gaps. Run independent review, source checks, build/mobile/link/deployment tests and reconcile. Only then resume the existing V5 question-bank plan. No claim of exam pass probability.

### Exact 42 pending objectives at checkpoint

#### E1 — Prescription decisions (15)

- UMPJE-CH09-U01 — Prescription versus inpatient medication order and authority to issue
- UMPJE-CH09-U03 — Legitimate medical purpose and corresponding responsibility
- UMPJE-CH09-U05 — Permitted paper, oral, fax and electronic order routes
- UMPJE-CH09-U06 — Authenticity, fraudulent orders, verification and documentation
- UMPJE-CH11-U01 — Schedule-specific permissible prescription formats
- UMPJE-CH11-U02 — Schedule II multiple prescriptions and earliest-fill conditions
- UMPJE-CH11-U03 — Schedule II facsimile exceptions for specific care settings
- UMPJE-CH11-U04 — Controlled e-prescribing authentication and paper/oral alternatives
- UMPJE-CH11-U08 — OUD treatment, methadone dispensing pathways and emergency exceptions
- UMPJE-CH11-U09 — Buprenorphine and current registration/training requirements
- UMPJE-CH11-U12 — Emergency oral Schedule II prerequisites and quantity limitation
- UMPJE-CH11-U13 — Emergency follow-up prescription, deadlines, notation and missing follow-up reporting
- UMPJE-CH12-U11 — Early fill, expired prescriptions, cancellations and documented authorization
- UMPJE-CH14-U07 — REMS certification, dispensing checks, records and product-specific evidence
- UMPJE-CH14-U08 — Compounded preparation label and BUD cross-reference to Chapters 5–6

#### E2 — People and administration (13)

- UMPJE-CH01-U01 — Professional scope: dispensing, prescribing, administration and clinical judgment
- UMPJE-CH01-U02 — Authority of pharmacists versus prescribers and other professionals
- UMPJE-CH01-U08 — Refusal, professional judgment, referral and continuity of care
- UMPJE-CH02-U01 — Pharmacist, intern, technician, trainee and support-staff roles
- UMPJE-CH02-U10 — Compounding and medication administration delegation conditions
- UMPJE-CH18-U05 — Patient screening, informed consent and emergency preparedness
- UMPJE-CH18-U06 — Vaccine information statement timing and covered vaccine scope
- UMPJE-CH18-U07 — Administration documentation and immunization registry reporting
- UMPJE-CH18-U08 — VAERS reportable events and mandatory versus voluntary reports
- UMPJE-CH18-U09 — MedWatch and product-specific mandatory versus voluntary reporting
- UMPJE-CH18-U10 — Postadministration monitoring, adverse reactions, referral and records
- UMPJE-CH26-U08 — Specialty permissions and professional qualification renewals
- UMPJE-CH26-U09 — Reporting contact changes, disciplinary history and other disclosures

#### E3 — Pharmacy operations (14)

- UMPJE-CH27-U02 — Community, institutional, nonresident and special facility classifications
- UMPJE-CH27-U06 — Opening, temporary closure, permanent closure and patient notice
- UMPJE-CH27-U07 — Transfer of prescription files, controlled inventory and record custody
- UMPJE-CH27-U09 — Nonresident pharmacy, outsourcing and shared-service permits
- UMPJE-CH28-U01 — Electronic pharmacy records, access control and data integrity
- UMPJE-CH28-U02 — Controlled e-prescribing system requirements, audit and authentication
- UMPJE-CH28-U03 — Fax, electronic transmission and transcription verification
- UMPJE-CH28-U09 — Downtime, backups, audit trails and record retrievability
- UMPJE-CH29-U05 — Temperature categories and product-specific storage conditions
- UMPJE-CH29-U06 — Cold chain monitoring, excursions and quarantine
- UMPJE-CH29-U07 — Refrigerator/freezer logs, calibration and appropriate storage equipment
- UMPJE-CH29-U08 — Expired, damaged, recalled and segregated stock management
- UMPJE-CH29-U09 — Receipt, transportation, delivery and protection from contamination
- UMPJE-CH29-U10 — Sanitation, pest control, premises and equipment maintenance

The order is editorial prioritization, not reported actual exam frequency. Completion of the 42 alone does not finish the book: already-partially-reviewed units still require the acceptance gate.

## G. Change control

This addendum does not amend original laws, approve a common rule, change a question key, alter the official-source permissions, or mark a chapter complete. No new source archives; no public site content changed in this planning commit. Store future decision/number extraction and readiness results in durable research files and link them to the actual student-facing changes. Update this standard only if a concrete deficiency warrants it. Preserve the current master plan as governing authority except for the exam-first work sequence and acceptance additions in this document.
