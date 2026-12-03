# MPJE post-exam editorial feedback and unified study hub proposal — 2026-12-03

Status: owner-provided qualitative feedback recorded; future editorial direction. Site redesign is a proposal, not an implemented migration. This document does not authorize changes to historical forms, legal content, release status, or audit evidence.

## 1. Qualitative exam experience (recorded December 3, 2026)

One Massachusetts MPJE candidate reported that the real exam felt more straightforward and less wordy than many of our practice questions. Often the difficulty was knowing a specific legal requirement, rather than interpreting a long scenario or combining multiple rules. Form H felt comparatively closer in style. This is a single subjective observation, not a representative sample or a measured exam distribution.

Broad study categories identified: prescription and container labeling; required prescription elements; training and renewal intervals; which personnel may administer immunizations; qualifications, certificates, and training requirements. These are general public-law study topics only. No actual exam items, recalled choices, protected wording, answer keys, or exam content reconstruction are recorded or requested.

## 2. Future question-authoring direction

- Prefer direct, concise English stems with only legally material context. Use one clear decisive legal distinction wherever possible.
- Make items difficult through precision, breadth, nearby legal requirements, and plausible distractors, rather than verbosity or unnecessary multi-rule chains. Include short applied cases and genuinely necessary exceptions.
- Systematically cover WHO (role/authority), WHAT (required actions or documents), MUST INCLUDE (required fields), WHEN (trigger/deadline), HOW LONG (retention/validity), HOW OFTEN (renewal/training), MUST NOT (prohibitions), and EXCEPTION (scope/conditions).
- Prioritize completeness of legally testable requirements: labels by context, prescription elements by schedule/form, personnel scope, immunization eligibility and qualifications, training/competency/renewal, reporting and records, registrations, inventory, compounding, federal versus Massachusetts distinctions. Do not assume that the broad topics are proven exam frequencies.
- Use Form H as an internal editorial reference; do not copy its items or treat it as a validated real-exam replica. Independently author new SBA/SATA items from current official law. Keep distractor specificity and plausibility comparable; no hints or gratuitous qualifiers. Keep essential legal conditions even when the stem becomes longer.
- Proposed starting mix for future practice: 70% direct legal knowledge, 25% short applied, 5% integrated. This is an adjustable editorial experiment, not an NABP item distribution or a revision of frozen A–H contracts. Try a small pilot and evaluate coverage, ambiguity, and learner usefulness before adopting a new form specification.
- As a nonbinding editorial target, aim for many direct stems within about 25 words, when legally complete. Separate recall precision from reasoning complexity; the existing schema's difficulty/reasoning-step requirements remain unchanged unless separately reviewed and migrated.
- Map every item to a verified legal proposition or documented source with jurisdiction, controlling section, official URL, effective/verification dates, and option-by-option rationale. Preserve holds, source restrictions, independent audit and release gates. Do not release new or revised material merely because it resembles the reported style.
- Keep historical questions and attempts intact. New revisions require appropriate versioning, hash checks and legal re-audit. Retain valid older complex items as advanced application practice instead of deleting them.
- Use applicable exam-date blueprint versions. Current repository guards distinguish pre-March 1, 2027 and later contexts; independently confirm the applicable official blueprint before any future exam-aligned release.

## 3. Repository inventory observed on main (2026-12-03)

This is a file/route inspection, not a fresh corpus census or live browser test.

| Existing component | Repository location | Integration role |
| --- | --- | --- |
| Main study/quiz site | site/index.html, site/app.js, site/storage.js | Existing canonical quiz workflow and history |
| Korean Ultimate Notes, study mode, refresh, glossary | site/notes/; notes/guide.json; revision overlays | Original Korean explanations and study tools |
| English Side Notes | site/mpje-side-notes/ | Topic chapters 1–27 and linked Korean guides; chapter quizzes |
| Cumulative practice | site/mpje-side-notes/cumulative-practice/ | Chapter 28 and linked question collections |
| Drug Memorization Lab | site/mpje-side-notes/drug-memorization/ | Chapter 29, drug practice |
| Exam simulation | site/mpje-side-notes/exam-simulation-30/ | Chapter 30: 48 short sets, Random 10, A–H manifests, mixes, wrong/saved review, topic catalog and inventory |
| Expanded practice | site/practice-expansion/ | Representative/revised practice and legacy variants; review distinctions |
| Verified-law collections | site/verified-law/ | Existing approved collections and delivery holds |
| Draft practice | site/draft-practice/ | Explicitly segregated draft material |
| Canonical registries | data/rules/, data/drugs/, data/questions/, data/audits/, data/study_guide/ | Preserve existing source-of-truth, dependencies and release boundaries |

The site already contains a chapter-30 topic catalog, topic inventory, several question-bank formats and progress implementations. Do not infer a combined unique total from advertised counts. A mix is a reference to existing questions, not new questions; translations, variants and superseded questions are not necessarily independent legal propositions.

## 4. Proposed unified learning hub (for owner review)

Use a single front door at the current root site, with task-oriented navigation. Implement an isolated hub prototype first, then promote it to the root after acceptance. Preserve current URLs and engines throughout.

- Home: Continue studying, today’s review, recent mock, weak topics, bookmarks, study coverage.
- Learn: one topic tree with English as primary, Korean toggle/link, high-yield rules, precise required-element checklists, timelines, exceptions, official sources, and matching practice.
- Practice: all eligible banks searchable by topic, rule, question type, style, jurisdiction, verification status and answered/missed/unseen/saved state. Default to concise direct-recall and quality-gated items. Optional advanced cases and clearly marked legacy/draft areas; holds never silently enter the default pool.
- Memorize: required-elements tables, time/quantity/renewal cards, personnel authority and immunization matrices, brand/generic/schedule cards, spaced review.
- Mock Exams: preserve A–H manifests, mixes and existing exam histories; separate future-form construction. Keep fixed form versions and prevent new practice from accidentally spoiling reserved unseen mock items.
- Review: one wrong-answer/bookmark/review queue, linked back to the exact legal rule and topic. Distinguish prior exposure from independent readiness; no unsupported pass prediction.

Example topic: Prescription Labeling -> high-yield required fields by context -> English explanation / Korean original -> linked legally verified rules and official sources -> concise SBA/SATA -> mistakes and spaced review. A question may be found through more than one topic but retains one source identity and one attempt history.

## 5. Integration design

Build a versioned, generated discovery index, not a new competing legal source of truth. Reuse existing chapter IDs, note-unit IDs, canonical rule IDs, chapter-30 topic keys and existing linkage evidence. Crosswalk when identifiers differ; mark unknown/ambiguous links for review instead of inventing legal relationships.

Suggested normalized catalog (proposal, not yet schema):
- Topic: stable topic ID, parent, labels EN/KO, chapter and note-unit refs, official blueprint mapping/version, linked rule IDs.
- Rule/proposition: references to canonical record where available, jurisdiction, rule kind (authority/required field/clock/prohibition/exception), source/effective date/verified date/status; link to existing evidence instead of copying it. Unmapped claims are review candidates, not verified rules.
- Question: namespaced source bank + stable original item ID, version/hash, topic/rule refs, source route, question family, format, style, existing difficulty, original audit/publication state, eligibility flag derived from source policy. Preserve separate revision relationships and avoid deduplicating merely by similar text.
- Collections/forms: manifest of question references, version, blueprint and exposure rules; do not copy items to create a collection.
- Attempts/progress: attempt ID, question reference/version, selected answers, outcome, timestamp, session/mode and first-seen status; notes/cards/bookmarks linked via stable IDs. Migrate additively with backup, idempotency, source namespace and reconciliation report.

Use existing static GitHub Pages + current JS/Python build patterns. Do not introduce a backend or framework rewrite for the initial hub. Generated indexes should be reproducible and validated; do not hand-edit protected generated artifacts. Keep storage on device initially; offer explicit export/import and avoid publishing personal study history. Different existing localStorage/IndexedDB implementations need an inventory and safe adapters before unification.

## 6. Migration phases and acceptance

1. Inventory only: enumerate all source banks and routes, exact IDs/versions, publication states, dependencies, counts, overlap, history keys and storage schemas. Produce catalog and migration report. No question edits.
2. Hub/navigation: one consistent mobile-first menu, topic browser and links to old pages; no removal or redirect until tested. Prototype from a small topic set: labeling, prescription requirements, personnel/immunization, and training/renewal.
3. Study-topic pilot: integrate legal checklist, EN/KO references, linked questions and memory cards. Verify official sources and preserve quality labels; expand by coverage gaps rather than arbitrary new question count.
4. Unified practice/review: adapters, namespaced IDs, default eligibility, filtering, backup/restore, migration dry runs and historical history reconciliation; preserve per-form histories and reserved mocks.
5. Expand all topics, review coverage per distinct legal proposition and source status, and run a concise-question pilot from verified sources; new forms are separately approved.
6. Release only after deterministic build/CI, old-link checks, mobile/desktop browser testing, no held/draft leakage, count reconciliation, question-ID and answer integrity checks, old history round-trip, and mock manifest parity. Verify public deployment and document rollback.

Success is measured by navigability, unique legal-proposition coverage, verified-source coverage, accessible review of weak points, and preserved data/history, not sheer question count. No full-corpus legal audit, live deployment, or implementation has been performed as part of recording this proposal.

## Related documents

- [Question Authoring Standard](QUESTION_AUTHORING_STANDARD.md)
- [Form H realism gates](MPJE_FORM_H_REALISM_GATES_2026-11-25.md)
- [Architecture](ARCHITECTURE.md)
- [Source Use Policy](SOURCE_USE_POLICY.md)
- [Release Policy](RELEASE_POLICY.md)
- [Practice Publication Policy](PRACTICE_PUBLICATION_POLICY.md)
