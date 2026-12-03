# Phase 2D: additional public skills for better study notes

Research date: 2026-12-03. Scope: instructional design, question quality, guided reasoning, and accessible reading. This extends the sources in [NOTE_STYLE_GUIDE.md](NOTE_STYLE_GUIDE.md).

## Recommendation

Use the five references below to improve specific authoring decisions. They add observable learning goals, stronger explanations of wrong answers, questions that change one relevant fact, and checks that the page remains readable and operable. They do not require installing another skill collection or replacing the existing site.

This report records source review and recommended adaptations. It does not certify legal accuracy, establish exam readiness, or claim that these skills have demonstrated improved UMPJE outcomes. No external repository was cloned and no external installer or script was run.

## The five selected references

### 1. Scibly: learning-objectives

[Exact SKILL.md](https://github.com/scibly-dev/skills/blob/main/skills/learning-objectives/SKILL.md)

The file connects a learning objective to an observable action, its conditions, and a criterion for success. It also separates a prerequisite from the later task that uses it.

**Use:** before drafting a section, state what the learner should be able to identify, distinguish, or decide. For the compounding chapter, an authoring objective could be: given a short scenario, identify which stated 503A or 503B condition controls the answer and explain the decisive fact. That objective still needs the separately verified legal rule.

**Adapt:** retain direct recall when the target is a legal requirement, deadline, or definition. The skill's workplace-training preference for application does not displace this project's direct-knowledge emphasis. Do not create an arbitrary mastery percentage or put the instructional-design terminology into the study page.

### 2. Scibly: assessment-design

[Exact SKILL.md](https://github.com/scibly-dev/skills/blob/main/skills/assessment-design/SKILL.md)

This file examines whether a question tests its intended concept, whether alternatives are plausible, whether wording reveals the key, and whether each option receives useful feedback.

**Use:** write the answer and governing rule first. Give each distractor a specific, demonstrable error: wrong actor, wrong setting, missed condition, or an exception applied too broadly. Explain the error and the fact that resolves it. Keep alternatives comparable in length and precision.

**Adapt:** retain the UMPJE three-option SBA specification for formal drafts. Do not import the skill's four-option default or dismiss exact legal numbers as trivia. An incorrect option need not represent a documented frequent mistake; label it as a hypothetical misunderstanding unless there is evidence of frequency. Preview recall remains unscored and separate from the formal bank.

### 3. Anthropic: socratic-drill

[Exact SKILL.md](https://github.com/anthropics/claude-for-legal/blob/main/law-student/skills/socratic-drill/SKILL.md)

The legal-study workflow asks for an answer and reasoning, then changes the facts or narrows the question to expose the particular point of confusion.

**Use selectively:** after a worked example, change one relevant fact and ask whether the conclusion changes. A short answer reveal should name that fact, give the reasoning, and link the applicable rule. The purpose is to test the boundary of the explanation the reader just studied.

**Do not import:** its adversarial tone, assumptions about law-school exams, or refusal to explain a foundational rule after repeated difficulty. These are beginner-friendly pharmacy notes. Give a complete explanation when the learner opens the answer. An uploaded note is also not controlling authority when it conflicts with a current official legal source.

### 4. Scibly: content-editing

[Exact SKILL.md](https://github.com/scibly-dev/skills/blob/main/skills/content-editing/SKILL.md)

The editing workflow checks audience fit, unsupported details, missing background, relevance, and organization. It specifically considers excessive heading fragmentation on small screens.

**Use:** inspect the actual paragraph that is difficult to read. Name the missing explanation or unnecessary wording, then revise it. Define new pharmacy terms where first needed. Keep a full explanation beside the legal decision, and combine tiny sections that interrupt one continuous idea.

**Adapt:** its fixed sentence-length limits and punctuation rules are suggestions, not evidence of human authorship. Some legal conditions need a longer sentence. Avoid automatically inserting a repetitive “why this matters” paragraph. Unverified substantive claims belong in the project's review/HOLD process; an inline verification flag does not make them suitable for the public teaching body.

### 5. Microsoft: building-accessible-ui

[Exact SKILL.md](https://github.com/microsoft/a11y-llm-eval/blob/main/config/skills/building-accessible-ui/SKILL.md)

The checklist covers semantics, control names and states, keyboard access, focus, readable contrast, narrow-screen reflow, and honest reporting of verification limits.

**Use:** keep the existing native answer/source disclosures, visible keyboard focus, explicit labels for highlights, and table headers. At narrow widths, paragraphs should wrap without sideways page scrolling; a genuinely wide table can scroll inside its own container. Check the actual expanded answer and source states.

**Adapt:** retain working native `<details>` and `<summary>` elements instead of rebuilding them as custom scripted widgets. Limit testing to changed behavior and concrete remaining risks. Do not import a new mandatory test framework or describe a small automated check as full accessibility certification.

Relevant supporting files were also read: [disclosure widget](https://github.com/microsoft/a11y-llm-eval/blob/main/config/skills/building-accessible-ui/components/disclosure-widget.md), [reflow](https://github.com/microsoft/a11y-llm-eval/blob/main/config/skills/building-accessible-ui/references/reflow.md), and [contrast/forced colors](https://github.com/microsoft/a11y-llm-eval/blob/main/config/skills/building-accessible-ui/references/contrast-forced-colors.md).

## A small authoring workflow for Phase 2D

1. **Choose the decision.** Each section should answer one understandable pharmacy question. Keep its jurisdiction and setting explicit.
2. **Teach the rule in context.** Start with a short example or explanation, then state the verified rule with its conditions and exception. A comparison table is useful when the alternatives share the same dimensions.
3. **Explain a boundary.** If changing one fact changes the answer, show which fact and why. Do not manufacture an exception to make the example interesting.
4. **Check recall.** Use the existing one-to-three unscored prompts per chapter. At least one can ask the reader to explain a distinction. Answers remain available on demand.
5. **Edit and inspect.** Remove repeated conclusions, define unfamiliar terms, and check that highlighting does not detach a number from its trigger. Verify source links and the relevant mobile/keyboard interaction.

This workflow does not replace [Verification Standard v1.2](VERIFICATION_STANDARD_V1_2.md), the [authoring and verification standard](AUTHORING_AND_VERIFICATION.md), or the existing release gates. Unsupported national state-law claims, unresolved exceptions, and formal draft questions remain outside the public preview. A style improvement does not change review status.

## Source quality and choices not adopted

Public availability and a recognizable repository owner are useful provenance, not a guarantee that every instruction fits this project. The recommendations above select a few methods from the files and preserve the user's existing constraints.

The [addyosmani accessibility skill](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md) was also inspected. Its inspected contrast table used 18 **pixels** and 14 **pixels bold** for the large-text threshold. [W3C's contrast explanation](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) uses 18 **points** or 14 **points bold**, approximately 24 and 18.67 CSS pixels. That concrete discrepancy is why numerical accessibility requirements should come from W3C rather than an unchecked copied checklist.

The [W3C reflow explanation](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) describes the 320-CSS-pixel width criterion and exceptions for content that needs two-dimensional layout. These are useful checks for comparison tables and mobile reading; passing them alone is not a complete accessibility review.

The selected skills are authoring aids. They do not establish a validated difficulty scale, predict examination results, or demonstrate that a particular heading style, color palette, or number of questions improves learning. This research does not make those claims.

## License and maintenance record

All three selected repositories were public, on `main`, and not archived when checked. Dates below are the latest commits returned for the exact skill file paths, not claims about the age of the whole project or its future maintenance.

| Skill file | Last path commit observed | Repository license |
| --- | --- | --- |
| Scibly learning-objectives | [2026-06-14 · 9fd23c4](https://github.com/scibly-dev/skills/commit/9fd23c479ba4dce5cca66b2d3af3f131605410c0) | [MIT](https://github.com/scibly-dev/skills/blob/main/LICENSE) |
| Scibly assessment-design | [2026-07-21 · 797ba58](https://github.com/scibly-dev/skills/commit/797ba587e64a72090933bcfacc17122226329629) | [MIT](https://github.com/scibly-dev/skills/blob/main/LICENSE) |
| Anthropic socratic-drill | [2026-05-11 · d541734](https://github.com/anthropics/claude-for-legal/commit/d541734b08e67aae330a362b256d1eb6808a08f5) | [Apache-2.0](https://github.com/anthropics/claude-for-legal/blob/main/LICENSE) |
| Scibly content-editing | [2026-07-21 · 797ba58](https://github.com/scibly-dev/skills/commit/797ba587e64a72090933bcfacc17122226329629) | [MIT](https://github.com/scibly-dev/skills/blob/main/LICENSE) |
| Microsoft building-accessible-ui | [2026-04-30 · 1c49cd7](https://github.com/microsoft/a11y-llm-eval/commit/1c49cd7601f5e345556d76a80583a5ceca788efb) | [MIT](https://github.com/microsoft/a11y-llm-eval/blob/main/LICENSE) |

The license files were read. This document uses original summaries and links; it does not vendor the skills or copy their implementation examples. Recheck applicable licenses and notices if any source files are later redistributed.
