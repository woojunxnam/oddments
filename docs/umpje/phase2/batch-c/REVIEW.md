# Phase 2C and reading revision — integration review

Reviewed December 3, 2026 against repository baseline `c1f0ef56cab7f3ada42ac16d6acd291fe2a2e78b`.

**Disposition: suitable for the provisional Study Preview under v1.2. Formal question release remains pending.** This record describes the work actually checked; it is not a certification of the full curriculum.

## Content and source review

The Phase 2C author checked the 11 official sources recorded in `phase2c.json`. A separate integration reviewer compared the website lesson with all 12 new rule records and the full Markdown lesson. The root editor also read the operative federal provisions and FDA guidance and checked the separate Massachusetts counseling provision. No material qualifier was lost in the website integration.

The review specifically retained these distinctions:

- The ordinary Medication Guide distribution rule covers new prescriptions and refills, with its applicable scope and exceptions.
- Patient-requested electronic delivery is distinguished from automatic omission of the paper guide.
- A qualifying prescriber direction to withhold a guide does not override the patient's request for information at dispensing.
- FDA's professional-administration policy is labeled enforcement discretion. It is not presented as a repeal of the regulation or a universal inpatient exemption.
- The institutional PPI timing applies to both oral contraceptives and prescription estrogens under their respective provisions.
- Possible REMS safe-use elements are product-specific requirements, not a single checklist for every REMS medicine.
- Clozapine REMS removal is separated from continuing clinical safety recommendations.
- MA0025 separates the offer to counsel from who may perform counseling and retains the inpatient qualification.

Official authorities checked include [21 CFR Part 208](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-208), [21 CFR 310.501](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-310/subpart-E/section-310.501), [21 CFR 310.515](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-310/subpart-E/section-310.515), [21 USC 355-1](https://uscode.house.gov/us/usc/t21/s355-1/), [FDA patient-labeling resources](https://www.fda.gov/drugs/fdas-labeling-resources-human-prescription-drugs/patient-labeling-resources), [FDA Medication Guide distribution guidance](https://www.fda.gov/media/79776/download), [FDA's clozapine communication](https://www.fda.gov/drugs/drug-safety-communications/fda-removes-risk-evaluation-and-mitigation-strategy-rems-program-antipsychotic-drug-clozapine), and [247 CMR 9.18](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download).

The independent Chapter 19 reviewer compared the four rewritten explanations with their baseline versions and official authorities, including [21 CFR 7.3](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-7/subpart-A/section-7.3), [21 CFR 7.49](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-7/subpart-C/section-7.49), [21 USC 360eee-1](https://uscode.house.gov/us/usc/119-136/t21/s360eee-1/), and the [FDA August 6, 2026 exemption notice](https://www.fda.gov/media/194424/download). No material correction was identified. The rewrite preserves recall-class distinctions, the meaning of stock recovery, conditional downstream notification, and the difference between commercial returns and patient returns.

These are separate AI review sessions. The Chapter 14 integration review does not replace a future formal legal audit of its entire canonical packet or independent release approval of the six draft questions. Canonical release flags remain false.

## Editorial scope

All 12 chapter pages now have a short reading introduction, a compact route into the material, selective highlights, a highlight toggle, collapsible source details, and an unscored recall prompt. Chapter 14 adds two more recall prompts alongside its new patient-information lesson.

Chapter 19's four existing explanations were rewritten around practical decisions and comparison tables. Chapter 14 adds new teaching on Medication Guides, PPI and REMS; its seven existing labeling-rule paragraphs remain substantively unchanged. The other existing legal paragraphs received presentation changes rather than a full prose rewrite. The [note-writing standard](../../NOTE_STYLE_GUIDE.md) records the public skill sources and the editorial principles adopted from them.

The two highlight colors distinguish a core rule from a condition or caution. Critical exceptions stay in the visible teaching text. The source disclosures reduce repetition without deleting source links or rule metadata. No anecdotes claim personal pharmacy experience. Practice prompts reveal their reasoning on request and do not record scores or learner data.

## Preservation and validation

[QA.json](QA.json) records the recomputed six-packet counts, 22 targeted Python checks, preservation checks, and content hashes. A separate mechanical review found no broken local paths or fragments, duplicate chapter IDs, missing `aria-labelledby` targets, or malformed disclosure summaries.

- All 116 original source paragraphs and metadata blocks are preserved.
- Of the 116 original teaching bodies, 112 remain unchanged after formatting normalization. The four intentional changes are the Chapter 19 rewrite.
- All 24 existing MA annotations are unchanged in HTML and JSON; MA0025 is additive.
- The original drug-schedule table is preserved.
- The prior seven withheld rules remain withheld.
- JavaScript syntax and whitespace checks passed. The Phase 0 planning validator passed independently of legal-content review.

The website now has 128 rule anchors rather than 128 separate cards: related rules may share an explanation. Counts are based on stable rule IDs. There are 14 unscored recall sections, 48 selected highlights and 25 separate MA comparisons.

The Pages verification step now includes the new JavaScript asset in its byte-for-byte public comparison. A narrow CSS correction allows the existing MA drug-lab toolbar controls to shrink within a 320-pixel layout; no MA legal text or question-bank records were changed. Runtime and deployment results are recorded separately in [DEPLOYMENT.md](DEPLOYMENT.md).

## Deployment follow-up — cached reading assets

During the public Chapter 14 browser check, the current HTML and highlight script loaded, but the browser reused an older stylesheet with 58 CSS rules and no `.no-highlights` rule. The button changed its `aria-pressed` state while the first highlighted passage retained its yellow background.

All 14 UMPJE HTML pages now reference `preview.css?v=2540a49f74e0`; the 12 chapter scripts reference `preview.js?v=a6e7a434eaad`. Each version is the first 12 characters of that asset's SHA-256. Recompute the reference suffixes when these assets change. The Chapter 14 and Chapter 19 page hashes in `QA.json` were refreshed; no legal content changed. Local asset and page links resolve correctly after their query strings are parsed. The public recheck confirmed that the versioned stylesheet loads and the highlight control works; the result is recorded below.

## Public verification result

The versioned build at `8aa8d7f1d3c505f6eeb3f076f51d33495ad08663` was deployed successfully. All 16 UMPJE HTML/CSS/JavaScript assets matched the build. In the public browser, the correct versioned stylesheet loaded; highlights turned transparent and returned to blue; source, recall-answer and MA disclosures worked. Chapters 14 and 19 and the updated chapter index were inspected. Full results and the remaining MA drug-lab 320px workflow failure are in [DEPLOYMENT.md](DEPLOYMENT.md).
