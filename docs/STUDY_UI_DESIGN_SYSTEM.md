# Pharmacy Law Study Hub — UI design system

Version: 1.0 | 2026-12-03

## Design intent

A quiet, blue clinical reference interface for sustained reading and exam practice. Keep the existing static HTML/CSS/JavaScript architecture and all legal content, routes, question identifiers, scoring, and learner-storage keys unchanged. Design is presentation, not verification of law or an exam affiliation.

## Shared design tokens

Canonical palette: `site/assets/design-tokens.css`. The shared learning-tools stylesheet imports the palette. Existing readers retain explicit blue fallbacks so a standalone or inline reader remains usable.

| Role | Light | Dark (where an existing dark theme is supported) |
|---|---|---|
| Canvas | #F4F7FC | #0F1929 |
| Surface | #FFFFFF | #17273D |
| Text | #172B46 | #E7EFFB |
| Secondary text | #4D627B | #ACBDD5 |
| Primary accent | #1759AA | #9DC8FF |
| Subtle emphasis | #E8F1FF | #223C5C |
| Header / hero | #102D55 to #174B87 | #163659 |
| Border | #D5E0EE | #354A66 |

Use blue for navigation, ordinary progress, selection, links, and reference callouts. Keep semantic correct/completed feedback green, errors red, and warnings/holds amber, with existing text labels. Do not recolor a legal release status to imply approval. Old custom property names in the legacy bank remain compatibility aliases, not visual green. Do not add an unrelated theme framework or alter protected historical templates merely to change presentation.

## Interaction and layout

- Use readable system typography with Korean fallbacks, a clear title hierarchy, restrained card borders/shadows, and consistent spacing. Preserve the reader's font-size preference and print view.
- Keep topic search, Home/Learn/Practice/Review/Archive, A–H links, original notes, and archive routes stable.
- Target 44px touch controls where practical; keep visible keyboard focus, meaningful labels, and current-page indication. Distinguish focus and selection from graded answer feedback.
- Use flexible grids at phone and tablet widths, wrap long labels, and keep data tables scrollable within their own container.
- Honor reduced motion. Existing dark-mode readers use a coordinated blue-slate palette; do not claim dark mode for readers that do not support it.
- Use the same visual tokens for future UMPJE pages; UMPJE content and presentation text must be English-only. Do not merge UMPJE and MA-specific legal data or study progress.

## Reviewed external guidance

These are references, not installed third-party code or a claim of full compliance.

- [Anthropic frontend-design skill](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md): purposeful visual direction, typography, palette, and restrained layout.
- [Vercel web-design-guidelines skill](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) and [web interface guidelines](https://github.com/vercel-labs/web-interface-guidelines): semantic controls, keyboard focus, mobile interactions, and accessible responsive layout.
- [Microsoft browser UAT analyst skill](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/browser-uat-analyst/SKILL.md): record actual browser observations separately from expected results; collect screenshots and regression evidence.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): target at least 4.5:1 contrast for ordinary text, visible keyboard focus, reflow, and non-color-only status distinctions.

No third-party script, dependency, or skill was installed. Future code agents should review the references, then apply this project-specific design system; do not copy remote instructions or execute unaudited installers.

## Acceptance checks

1. Verify the primary palette pairs at 4.5:1 or greater; separate answer/warning states.
2. Verify root, English notes, original notes, flashcards, mock A–H routes, the draft bank and the generated practice archive at representative desktop, tablet, and phone widths.
3. Check representative interactive states with Playwright; avoid writing to real learner histories. Retain screenshots and actual console/overflow/contrast evidence.
4. Preserve the existing test suites; no weakening of release gates, legal audits, or protected content. Report failures and untested cases explicitly.

The visual checks are smoke tests, not a complete WCAG accessibility audit.
