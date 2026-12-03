# UMPJE Authoring and Legal Verification Standard

Version 1.0.0 | 2026-12-03 | English only

## 1. Scope and isolation

The matrix defines a curriculum and research backlog. It does not approve any answer, rule, question, or legal conclusion. Keep MA MPJE question banks, audit manifests, generated files, source policies, URLs and history unchanged. The existing [source-use policy](../SOURCE_USE_POLICY.md) and [release policy](../RELEASE_POLICY.md) remain in force. This project may not lower their verification requirements. Use a separate UMPJE ID namespace and planned site route `site/umpje/`; no draft chapter or unverified legal proposition is publishable. Existing federal records may be referenced after current-rule and scope checks; do not duplicate or reinterpret a MA-specific rule as national law.

## 2. Source categories and adjudication

| Category | Acceptance criteria |
|---|---|
| FEDERAL | Current operative statute/regulation and exact section, actor, circumstances, exceptions and effective date. |
| COMMON_STATE_PRINCIPLE | Enacted state-law evidence shows a shared general principle for explicitly identified jurisdictions. Avoid universal wording. For any claim covering most of the 50 states, demonstrate at least 26 current supporting states, record denominator, unknowns and counterexamples; check participating jurisdictions and scope separately. For an all-jurisdiction assertion, verify the whole relevant universe. A pilot sample or NABP model is insufficient. |
| STATE_VARIABLE | State rule differs or evidence is incomplete; explain the principle and variation without selecting a made-up national limit. Any exact numerical state-law question must identify the jurisdiction or explicit hypothetical governing rule. |
| PROFESSIONAL_STANDARD | Verify current edition, section and effective date; explain applicable federal or state adoption/enforcement and exceptions. Distinguish standard from universal statutory obligation. |
| MODEL_RULE | Nonbinding model language; not a correct answer to a question about enacted legal duties without enacted evidence. |
| AGENCY_GUIDANCE | Official guidance/interpretation with scope, date and binding-status distinction; cite controlling text separately. |
| HOLD | Inaccessible, conflicting, obsolete, pending, future-effective or uncertain rule; not eligible for memorization cards or scored practice. |

Mixed-scope objectives must be split into separately verified atomic claims. A study unit is not a law and may require multiple rule IDs. Resolve state/federal differences by applicability and preemption analysis, not an unqualified 'stricter law always wins' shortcut. Avoid MA Schedule VI, numeric technician ratios, MA CE, state immunization ages, and state-specific deadlines as UMPJE-wide rules.

## 3. Required legal record (future implementation contract)

Each atomic proposition must have a stable UMPJE rule ID; linked unit IDs and primary outline code; plain-English rule statement; authority category and jurisdiction; controlling section(s), public official URL(s), effective date and checked date; applicability (actor, setting, action, substance/formulation, exceptions); exact number/unit and trigger if applicable; separate guidance references; state evidence and counterexamples where applicable; permission status; lifecycle and semantic version/hash; independent audit reference and adjudication. For a date-sensitive law, store an as-of date, recheck trigger, and known expiration or compliance date. For a drug fact, verify exact ingredient, product, formulation and strength; link current schedule and other legal-consequence rule IDs. Do not populate a rule record with fabricated dates, citations or audit IDs.

Proposed lifecycle for future UMPJE content: PLANNED -> SOURCE_VERIFIED -> AUTOMATED_QA_PASS -> AUDIT_PENDING -> AUDITED -> ADJUDICATED -> RELEASED. HOLD / REVIEW_REQUIRED are non-release states. Implement independent legal and realism review and current-hash final adjudication before release, consistent with repository policy. A writer cannot certify their own content as an independent reviewer. Until dedicated schemas, validators and release gates are implemented, the UMPJE directory is documentation only.

## 4. Chapter delivery template

1. English overview and measurable learning objectives with unit IDs.
2. Beginner-friendly explanation and terminology, followed by complete verified rule breakdowns.
3. Required-element checklists; who can perform which task; qualifications; limits, dates and retention; applicable exceptions.
4. Federal versus state-variable comparison, with exact sources and conditions.
5. Original realistic examples and common confusions derived from verified rules.
6. High-yield summary and linked memorization cards from released rules only.
7. Original practice items; correct answer and distinct explanation of every choice; exact rule references.
8. Legal reference ledger: exact provision, URL, version, effective date, verification date and open issues.

Target clear short prose, readable mobile tables and internal navigation. No personal exam recollections or claims of access to actual questions. One canonical owner per rule; related chapters link rather than copy. Treat the numeric and exception conditions as part of the rule, never as detachable flashcard trivia. No verbatim reproduction of protected educational content.

## 5. Question specification and coverage

The blueprint has four domains weighted 30/30/20/20 among scored questions. Author three-option single-best-answer items with exactly one defensible answer. Choose a mix of approximately 70% direct knowledge, 25% short application and 5% integrated application as editorial preferences, not measured exam distribution. Each option needs independent legal reasoning and references as appropriate. Ensure clear jurisdiction, complete decisive facts, comparable distractors, no clueing or unsupported absolutes. Difficulty follows legal distinctions, not stem length. Use new item IDs (UMPJE-Q-*), no MA ID reuse. Chapter practice: 600 target; three nonoverlapping 120-item fixed mocks: 360 target; total 960 distinct planned items. Track duplicates by meaning and question family; reserve mock items from ordinary practice and each other. Each chapter unit needs an independently verified explanation, recall coverage where useful and at least one mapped question or documented rationale for alternative assessment. Do not inflate question counts by counting the same question across modes. Finalize exact mock timing using current official candidate materials before release.

## 6. Release gates and progress reporting

- Phase 0 baseline: all 31 terminal outline categories mapped; all 29 chapters have source leads, IDs and unit-level objectives; budgets reconcile. Planning validation is not a legal audit.
- Phase 1 onward: chapter packet includes source evidence per claim and separate state-law evidence; record missing authority or disagreement as HOLD. Block publishing any incomplete substantive claim.
- Verify legal accuracy, answer uniqueness, stale-rule invalidation, source permission, links, English-only presentation, accessible responsive layout, stable navigation and isolated progress storage before publishing.
- Report separate counts for mapped outline categories, drafted units, source-verified rules, independently audited rules, released study units, released questions, held items, and coverage gaps. Never present a planned count as a completed one.
- New or changed laws trigger dependency review, version changes, and fresh independent audit for affected outputs. Preserve historical versions and attempts; do not silently overwrite existing MA material.

## 7. Production order

A. Establish separate UMPJE rule/source schemas and fail-closed validator. Begin Chapter 00 and Chapters 9–13, 21–24 (federal prescription and controlled inventory backbone). B. Chapters 3–8, 14–17, 19 (product, compounding, privacy, dispensing). C. Chapters 1–2, 18, 20, 25–29 (state evidence, scope, operations). D. Generate appendices from verified rules, complete all chapter practice, then reserve and build mock Forms A–C. E. Independently review, run tests, deploy the English-only UMPJE section with a distinct navigation entry, and verify its public page. Dependencies may move individual chapters earlier; never omit an outline area.

## Batch-gate supplement (2026-12-03)

[Verification Standard v1.1](VERIFICATION_STANDARD_V1_1.md) governs per-batch source, legal and educational review, evidence and release controls. It supplements, not replaces, this policy.

## Study Preview exception (2026-12-03)

[Verification Standard v1.2](VERIFICATION_STANDARD_V1_2.md) authorizes a separately labeled UMPJE read-only study preview after material known issues are corrected or isolated. It supersedes the no-preview provision for UMPJE only, not final question release gates or Massachusetts governance.
