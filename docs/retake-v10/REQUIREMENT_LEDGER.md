# Atomic legal requirement ledger — V10 contract

Status at adoption: planning only. No requirement is made legally verified simply by mapping a section heading. A2 starts the actual census. Keep the inventory and the teaching ledger distinct.

## Census records
Every Board reference-family entry B01–B22 in curriculum.json expands into actual current document IDs, exact version/edition, authoritative URL, checked date, effective date/status, scope, section/subsection identifiers, and all applicable tables/footnotes/definitions. Every encountered unit receives one disposition: `PENDING_READ`, `MATERIAL_REQUIREMENTS_TO_EXTRACT`, `CONTEXT_ONLY`, `RESERVED_REPEALED_SUPERSEDED`, `OUT_OF_SCOPE_WITH_REASON`, `HOLD_UNAVAILABLE_OR_CONFLICT`. Historical or superseded versions are kept as evidence, never assumed operative. Uninspected sources stay visibly pending; a broad website link does not count as read. For excluded or context-only material record justification and source. For explicit Board exclusion use exact reason. For broad FDCA/USP/agency portals classify sections via a documented census, not an arbitrary subset. Add linked documents outside the list as supplementary; do not silently count them as a separate listed family.

## Atomic rule rows (one distinct operative proposition per ID; split when a condition changes the answer)

| Field | Required |
|---|---|
| requirementId | Stable ID e.g. MA10-R-000001, never re-use a retired ID. |
| censusIds, sourceAuthority | Document/section/paragraph or subparagraph IDs; statute, regulation, enforceable policy, guidance, professional standard distinguished; jurisdiction and scope. |
| sourceURL, exactCitation, edition, checkedDate, operativeFrom/To | Primary official source, exact location, effective date/period and exam-date applicability; unknown dates explicitly documented. Supporting/contrary authorities, source conflict reason. |
| ruleText | Original complete plain-English explanation of the operative proposition; preserve exact legal qualifiers, no unlicensed wholesale reproduction. |
| actor, setting, trigger, action, conditions, exceptions | Explicit actor and factual applicability, including MUST/MAY/MUST_NOT, prerequisites, exclusions and alternate path. Don't treat "none" as established if unchecked. |
| numbersAndUnits, requiredFields, forms, recipient, retention | Structured values and trigger/clock, exactly scoped; use not applicable with reason rather than guessed values. Cross-reference related rule IDs. |
| ownerUnit, relatedUnits | Exactly one stable curriculum unit owns prose; other units link. |
| noteAnchor, noteRevision, teachingStatus | Exact location and current content hash/version; taught vs planned/partial. |
| assessmentIds, testedDecision, noteOnlyAnswerability | Question/exercise IDs, exact decision actually tested, fresh-case trace and result; or documented context-only/hold/unscored disposition. A link alone does not establish coverage. |
| legalStatus, independentReview, conflictStatus, evidence | Source check, counterevidence, reviewer identity/instance/version and result, not fictional independent review; open issue and required resolution. |
| publicationStatus, publishedRevision, liveEvidence | Separate draft/preview/formal release and actual public verification. |

Suggested orthogonal status fields: census = PENDING/READ/EXCLUDED/HOLD; legal = DRAFT/SOURCE_CHECKED/INDEPENDENT_KEEP/REVISE/HOLD; teaching = MISSING/PARTIAL/EXPLAINED; assessment = MISSING/MAPPED/NOTE_ONLY_TEST_PASS/CONTEXT_ONLY/HOLD; release = NOT_PUBLISHED/AUTHOR_PREVIEW/PUBLISHED_VERIFIED/FORMALLY_RELEASED (formal bank gates separate). Never conflate them. Record exact scope and revisions. Stable row IDs and old revisions preserve legal evidence. For merged propositions cite every authority, preserve differing source-specific formulations and resolve controlling scope before scoring.

## Required audits
Forward trace: listed source → document → every applicable clause → complete note anchor, or explicit reason/disposition. Backward trace: every visible material claim/question/answer/distractor → actual rule IDs → current authoritative text. Independent current-version legal and realism review according to existing governance, plus editorial disposition; same-author checks are limited evidence. Validate whole legal family conflicts, not just cited one favorable source. A fresh fact variant must be solvable from the notes alone without opening the statute or relying on prior exam knowledge. Full scope and effective-date check before final acceptance.

The user asked for source-equivalent study notes: do not hide a material exception in an appendix or require learners to consult raw law for missing conditions. Teach the complete applicable rule in understandable original prose, then condense for recall. An unverified detail is not silently skipped or made a flashcard; mark the gap. Full current authorized USP access is a separate gate.

## Initial state
`curriculum.json` contains 22 mapped reference entries, 124 preexisting 247 CMR section-title records, four 105 CMR index titles and existing legacy asset mapping. There is no new verified atomic row yet. A2 creates and populates machine-readable per-source census files and atomic rows incrementally under this directory (or a documented canonical data location). Track census-denominator completeness; do not publish an invented 100%. A2 first proves the schema with one bounded source batch, then expands. Preserve prior S1–S3/Q2 coverage ledgers and all unresolved flags, and cite them as leads rather than independent acceptance.

## First census example

[census/ma13.json](census/ma13.json) is the first source-specific pilot, not an accepted complete legal unit. Maintain and extend its IDs rather than recreating a parallel ledger. Its 38 rows include scope and numeric qualifiers; distinguish source-text read, legal review, teaching and publication. See progress.json for status.
