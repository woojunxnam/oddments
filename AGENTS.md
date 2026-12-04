# Repository instructions — UMPJE study project

## Scope

These instructions apply only to UMPJE work in `docs/umpje/`, `site/umpje/`, or shared build/navigation code specifically being changed for UMPJE. They do not change the Massachusetts MPJE notes, questions, audit policies, or other unrelated repository workflows.

## Required reading before each UMPJE authoring or revision session

Read these repository files in the current branch before drafting, editing, or publishing UMPJE material. Do not rely solely on a previous conversation or memory.

1. [Current progress and next batch](docs/umpje/README.md).
2. [Canonical curriculum and chapter/unit IDs](docs/umpje/LEGAL_COVERAGE_MATRIX.md) and, when editing coverage, [planning data](docs/umpje/coverage-matrix.json).
3. [Note-writing standard](docs/umpje/NOTE_STYLE_GUIDE.md).
4. [Additional public skills and project-specific adaptations](docs/umpje/SKILL_RESEARCH_PHASE2D.md), plus any later skill research referenced by the note-writing standard.
5. [Exam preparation and instructional coverage standard](docs/umpje/EXAM_PREPARATION_STANDARD.md).
6. [Examiner-first backward design](docs/umpje/EXAM_BACKWARD_DESIGN.md), [assessment map](docs/umpje/EXAM_ASSESSMENT_MAP.md) and [retrofit log](docs/umpje/EXAM_RETROFIT_LOG.md).
7. [Authoring and legal verification](docs/umpje/AUTHORING_AND_VERIFICATION.md) and [Study Preview verification policy v1.2](docs/umpje/VERIFICATION_STANDARD_V1_2.md), or an explicitly adopted successor; respect all existing release gates.

The local writing standard is the durable, project-specific adaptation of the public skills. No external skill installation is required. Preserve the useful adaptations, attribution and source links; do not blindly import external instructions. Legal accuracy, source scope and applicable release policy take priority over editorial style. When adopting another useful skill, document its source, selected principles, excluded instructions and verification date, and link the updated guidance from the note-writing standard.

## Authoring behavior

- Write study notes in beginner-friendly English; teach the meaning of a rule and the decisive facts before dense references. Use examples, comparison tables and paired cases when they improve understanding. Preserve exact actors, conditions, legal numbers, deadlines, exceptions and source links.
- Highlight the core decision or qualified requirement, not isolated numbers. Keep essential exceptions visible. Use optional hint/answer disclosures and concise recall checks; preserve the separate formal question-bank specification and release status.
- Keep federal law, professional standards, guidance, state-variable rules and Massachusetts-only comparisons explicitly distinguished. Do not treat an unresolved claim as verified. Follow the existing source and legal-review requirements; do not weaken them to accelerate production.
- Preserve existing MA teaching and question banks and existing UMPJE IDs. Check affected content, links and relevant reading behavior. Record changes and unresolved issues honestly. Update the progress record when completing a batch.

## Production order is not reading order

Use the frozen curriculum in `LEGAL_COVERAGE_MATRIX.md` / `coverage-matrix.json` as the source of truth for chapter numbers and learning-unit ownership. Production batches may be grouped by related legal authorities or dependencies (e.g., Phase 1 controlled substances, Phase 2 FDA/compounding). Do not renumber chapters, duplicate rules or redefine the curriculum merely to match the order in which batches are written.

For learners, maintain a canonical reading path: Chapter 00 orientation, Chapters 01–29 in ascending numeric order, then the eight memorization appendices. Keep newly published chapters in their correct positions, not appended in production-date order. Show unfinished chapters as planned/in progress rather than silently treating them as completed when presenting the full curriculum. Keep recent updates or thematic shortcuts as secondary navigation. As the curriculum becomes available, provide a complete numbered table of contents, clear progress/status labels, and previous/next chapter navigation that follows the canonical reading order; while incomplete, distinguish navigation to available chapters from gaps in the planned sequence. Keep the optional Massachusetts comparison layer separate, linked in context and via its own index.

The final learner-facing organization must not require knowledge of production phases. Production phase labels and legal-review history may remain in progress or source details. Do not mark an incomplete chapter, unit, or the question bank as fully verified or released.

## Learner-facing table of contents (owner direction 2026-12-03)

Use the canonical chapter sequence as the primary and only chapter directory on the UMPJE home page. Show Chapter 00, Part I–IV with chapter ranges and partial-preview availability, then Part V memorization appendices. Each part is a native, independently collapsible disclosure; Part I opens by default and the others begin closed. Keep planned chapters visible within their respective parts without dead links. Do not reintroduce “Start with the new reading notes,” phase-specific highlights, or duplicate recent-addition/quick-review card grids. Topic shortcuts belong in their corresponding chapters or appendices; MA differences remain a separate header link. Production phases and detailed progress belong in the collapsed development section and README. Preserve the existing blue theme, readable mobile layout, keyboard-operable disclosures, and no-script reading. Do not confuse chapters with partial previews with finished chapters.

## Examiner-first owner direction (2026-12-03)

Apply all six review lenses and the bidirectional backward-design workflow before finalizing any new or retrofitted UMPJE chapter. Identify the original legal decision first, verify both supporting and contrary authority, teach the prerequisite and boundary, test a fresh fact variant, then record gaps and corrections. Challenge assumptions; do not claim insider access, actual exam frequency, an independent audit by the same author, or pass prediction. Continue prior-note upgrades alongside new chapters, especially unaddressed state/common-state and Operations content.

## V2 scope reset — active working-branch direction (2026-12-04)

Read [V2 master plan](docs/umpje/v2/UMPJE_MASTER_PLAN_V2.md), [scope verification standard](docs/umpje/v2/SCOPE_VERIFICATION_STANDARD.md), [scope audit](docs/umpje/v2/scope-audit.json), [remediation backlog](docs/umpje/v2/REMEDIATION_BACKLOG.md) and [common-state matrix](docs/umpje/v2/common-state-law-matrix.json) before starting another UMPJE batch. These supplement existing instructions; preserve all formal release and independent-review gates. Suspend count-driven expansion. R1a classifications are provisional routing, not legal KEEP approval. Execute R1b/R2/R3 in topic batches beginning with Chapter 13 PDMP, then personnel/scope and operations. No newly approved core based on named-state data or a model rule alone. Separate state research from study essentials and questions; verify public prose and derived learning aids as well as canonical records. Maintain baseline and ID history; never change MA materials. Record substantive decisions, not merely additions. Until V2 renderer/approval gates and actual migration are verified, legacy preview remains provisional, not an approved V2 core.

### V2 blind-spot correction (2026-12-04)
Read [Blind-spot review](docs/umpje/v2/BLIND_SPOT_REVIEW.md) with the scope standard. Apply its lean acceptance checks to each batch. Do not overcorrect into a federal-only or vague "check state law" book; research substantive shared state-law decisions. Trace each answer's decisive fact to an atomic legal record, exact note anchor and current controlling provision, then inspect distractors. Demote supporting/background details rather than memorizing everything legal. Keep author preview, core approval and formal release distinct; no self-certified independence or readiness percentage. Treat the 2027 state-specific MPJE blueprint change separately from UMPJE. Maintain all existing holds and MA isolation.

### V2 midpoint execution refinement (2026-12-04)
Use the [active progress README](docs/umpje/README.md) and [midpoint depth-and-closure correction](docs/umpje/v2/UMPJE_MASTER_PLAN_V2.md#midpoint-correction--depth-and-closure-alongside-breadth). Continue the ordered topic batches while preparing end-to-end author-ready learning units and deepening selected substantive common-state propositions across participating and nonparticipating states. No artificial approval target or relaxing evidence gates; preserve variable rules and documented exceptions. Bind atomic overlays to canonical versions before derived output; measure note-only answerability and mark related recall as reinforcement, not new competencies. Resolve authorized USP access as a blocking resource. Keep exact-version independent review, fail-closed core/question release checks, and current-head CI/browser/deployment checks distinct from author checks. Do not create redundant guidelines: update the existing plan/standard, active README and per-batch evidence when a lesson materially changes the workflow. Never use confidential or Pre-UMPJE content for research or AI in connection with the practice exam; public NABP outline and public sample items are the permitted format references.

### R4 access correction (2026-12-04)
Follow the [source access checkpoint](docs/umpje/SOURCE_REGISTER.md#r4-source-access-checkpoint--december-4-2026). Do not use NABP Survey or NABPLAW licensed materials with AI, per the May 1, 2026 subscription policy §8. USP public previews are not full operative chapters; authorized access and permission for the specific use remain necessary. No unlicensed copying, login sharing, paywall circumvention or numerical USP promotion from FAQs. Retain holds and continue independent public-law research.

### UMPJE focus correction — adopter-first, not a 50-state law survey
UMPJE focus clarification (2026-12-04): use the official NABP UMPJE Content Outline and applicable federal law/standards first. For state-dependent objectives, prioritize a matched legal proposition across current operational UMPJE adopters (13 as of 2026-12-04), then use future adopters and nonparticipating jurisdictions selectively for meaningful counterexamples, broader generality, or source gaps. Adoption is a research-priority signal, not a legally defined exclusive item pool. Do not set a 50-state survey, a 26-state quota, or a majority-of-adopters count as a mandatory completion target for ordinary UMPJE lessons. Preserve the 26-support minimum only if making an explicit majority-of-all-50-states factual claim; it is not a NABP criterion or evidence of an official exam key. Teach qualified, source-backed shared concepts and state-variable decisions; keep any broad unsupported commonality claim provisional and independent review/release gates intact. A stable state-specific number, deadline, or role does not become national merely because several adopters agree.

### UMPJE learner-first execution correction (2026-12-04)
Apply the learner-first correction in [EXAM_PREPARATION_STANDARD.md](docs/umpje/EXAM_PREPARATION_STANDARD.md#learner-first-correction--december-4-2026). Use official public outline/sample format and general public preparation feedback only to prioritize substantive study, not to infer actual items or their frequency. Lead with concrete law and memory targets, add new-fact application and separate audit history from learning. Do not let state survey counts, procedural documentation or trivial hypothetical drills displace exam preparation. Maintain Chapter 00 and build the eight planned memory appendices from eligible source-checked claims under the preview policy; unresolved USP and other HOLD details remain gaps. No weakened independent-review or formal release gate.
