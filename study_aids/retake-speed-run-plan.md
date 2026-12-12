# Speed Run source-first pilot

Built December 12, 2026 from the Board MPJE review sheet dated November 5, 2026. Three independently authored 20-item learning sets (60 items): 247 CMR 9.01, 9.04, and c.94C §21. Primary-source text checked, including screenshots of 247 CMR 9 pages 49–52; no independent legal or psychometric certification. Explicit unresolved continuity-of-care comparison, USP full text, and exam-date effective-law review.

## Expansion contract

1. Inventory each operative subsection/lettered section of every official source; record effective date, scope, exact citation, source URL, cross-authority differences and disposition (required, related, excluded, reserved/repealed, HOLD). A source inventory does not count as coverage.
2. Break long sections into multiple sets of exactly 20 original questions. Combine short neighboring provisions transparently where necessary; never pad with paraphrases. Every applicable requirement maps to at least one question or explicit read-only/hold disposition.
3. Prefer direct recall of roles, documents, fields, clocks, limits and exceptions, with short cases. For each option check legal accuracy; immediate feedback cites the primary source. Unresolved combined-law interpretations stay unscored.
4. Record first full attempt separately from repetitions; incorrect/uncertain answers join a weak queue. Two 20/20 sure full runs separated by at least 48 hours are a delayed-recall target, not an official pass prediction. Do not mix with Mock A/B/C.
5. Verify catalog and links, run node scripts/test_speed_run.mjs and browser tests, then publish only as a labeled preview until independent legal review is complete.

## Pilot limitations

Only 9.00's subsection titles have been inventoried; other official reference families need a full census. No fixed total question claim before scope is inventoried. The 60 items are a separate learning bank, not additions to the Retake 720 or new readiness mocks. Short answer rationales summarize the decisive rule; option-specific explanations and broader cross-source review remain improvement targets. No mid-round resume or backup import in this pilot; export is available, and completed rounds persist in local storage. Browser/mobile validation is pending.


## Master development roadmap — December 12, 2026

Objective: Massachusetts MPJE retake, January 2027, using the Board's November 5, 2026 official review list and NABP pre-March 1, 2027 competency statements. Real exam: 120 selected-response questions, 150 minutes, adaptive delivery. Our practice is not adaptive or psychometrically calibrated. Official area weights 22% / 33% / 24% / 21%.

| Stage | Scope | Status |
|---|---|---|
| S1-A | 247 CMR 9.01–9.08 | Source-specific sets authored; residual requirement map open |
| S1-B | 9.09–9.14; kits, automation, return, transfer; exact-match SATA and exam mode | Authored; dedicated browser/Node CI PASS at 1855580; independent review open |
| S1-C | 9.15–9.19; prescriber authority, records, DUR, counseling, operations | Authored; dedicated Speed Run QA PASS #48979285453; independent review open |
| S1-D | 9.20–9.25; nonresident, security, cold chain, MOR, inspection, correction; S1 cross-check | Author-stage complete; full independent acceptance and site-wide QA open |
| S2-A | 247 CMR 2,3,4 | Author-stage 100 questions; residuals open |
| S2-B | 247 CMR 6 | Author-stage 100 questions; residuals open |
| S2-C | 247 CMR 8 | Author-stage 100 questions; residuals open |
| S3-A | 247 CMR 7,11,21 | Author-stage 120 questions; residuals open |
| S3-B | 247 CMR 10,14,15,20 | Author-stage 120 questions; residuals open |
| S3-C | 247 CMR 13,16 | Author-stage 100 questions; residuals open |
| S4 | MGL 13,112,94C and linked statutes | Pending |
| S5 | 105 CMR 700–722 and PMP | Pending |
| S6 | Board policies, DCP circulars, medical prescriber guidelines | Pending |
| S7 | CSA, DEA Parts 1300–1321, pharmacist manual crosswalk | Pending |
| S8 | FDCA, FDA, PPPA, PDMA, patient materials, REMS, recalls | Pending |
| S9 | USP, compounding and hazardous drugs | Full-text access HOLD |
| S10 | Cross-law mixed assessment, independent acceptance and deployment | Pending |

Each stage: inventory operative requirements and exceptions; map exact sources and dates; author 20-item rounds and option-specific rationales; map to NABP competency; distinguish state/federal overlap; validate every key and option; run static/unit/browser QA; mark unresolved sources HOLD; publish only author previews until independently approved.

## S1-A output

80 added SBA items (4 sets), 140 total in 7 sets. Eight of 25 regulation section titles link to sets; this is **section availability, not verified legal coverage**. All previous Speed Run questions and keys preserved. New questions have question-level source, competency and four rationales. S1-A target map and residuals: site/retake/speed-run/coverage-s1a.json. Source-specific policy/regulation differences remain flagged. Visual source check of Board 2024-01 p.3 failed; indexed text was available, but independent visual check remains pending. Future exam mode (no feedback until end, 25-minute target for 20 items), SATA, mid-round resume, backup import and mobile/browser QA remain pending. 

## S1-B output — December 12, 2026

Four sets (80 new items: 51 SBA, 29 SATA) integrated, giving eleven sets and 220 questions. Fourteen of 25 9.00 sections now have linked sets, not complete requirement coverage. Original seven sets and revision IDs unchanged. New exam mode gives 25 minutes for 20 reused questions, no immediate answer feedback, separate first/latest exam history, unanswered count at deadline or early submission. Learning mode retains its original weak queue and 48-hour recall target. Exact-match SATA (no partial credit). Source and requirement ledger: site/retake/speed-run/coverage-s1b.json. Published 9.09–9.14, federal 1306.08/.25, current scope policy, APS and ADD guidance cross-checked with limitations documented. Signed LTCF PDF includes exactly 50 beds in the lowest tier. APS regulatory consultation hours differ from older policy. Indexed ADD policy text accessible but direct retrieval failed; scope policy p.6 screenshot failed. Browser/mobile tests and deployment not confirmed. No new unseen exam claims; independent legal and item-level acceptance HOLD. Next S1-C: 9.15–9.19.

## S1-C output — December 12, 2026

Five new 20-item sets (100 questions: 63 SBA, 37 SATA) bring the catalog to 16 sets / 320 questions (254 SBA, 66 SATA). 19 of 25 regulatory section titles have sets; no claim of full legal coverage. All previous 220 questions and revision IDs remain unchanged. Source-specific comparisons: federal paper CIII–V red-C alternative vs MA 9.16; §21A refusal record/presumption and toll-free service; regulation 9.17 vs retail inspection item 152 wording; ordinary vs break pickup rules; resident/nonresident/institutional sterile exceptions. 9.19(1)–(24) all represented, with cross-authority and atomic gaps retained. Official PDF pages 9–14 and retail checklist pp.4/20 visually inspected; legislature and eCFR text checked. `coverage-s1c.json` records citations, competencies, mapped requirements and limitations. Prior dedicated Speed Run CI #48974799979 succeeded; whole-site refresh CI #48974799901 failed on base Retake global dock markup in special-settings-master.html. No claim that whole-site QA or new S1-C browser CI passed. The existing base PR must resolve that integration issue before release. Next S1-D.

## S1-D / S1 chapter wrap — December 12, 2026

Added 100 S1-D items and 20 earlier-gap review items. 22 sets / 440 total (340 SBA, 100 SATA), all 25 section titles linked; legacy 320 items and revisions unchanged. Primary PDF all 17 pages visually checked. Policy 2026-04 (Dec 3), Policy 2026-01, federal 1301.76/1304.11, Policy 2020-05, 247 CMR 20.05/20.07 and earlier gap provisions checked; Policy 2024-01 p.3 visual check recovered. Source-specific MOR clocks and continuity-of-care differences remain flagged, as do federal/state reporting overlap and USP full text. `coverage-s1-final.json` records section and paragraph inventory, direct and related question IDs, and remaining crosswalks. All sections have direct questions. Counts, grade, history, exact SATA, timers and malformed inputs tested in JS; new branch CI and whole-site release still require confirmation. This completes S1 author-stage coverage, not independent legal acceptance or public deployment. S2 next.

### Navigation follow-up

Added the existing site's common dock stylesheet and script once to all 26 changed Retake HTML pages from base PR #302, two additional generated pages, the Speed Run page and the Retake generator. No original notes or question history changed; base PR #302 remains separate. Also verified hold source IDs and updated the previously failed naloxone screenshot note. Dedicated and whole-site CI must confirm the correction.

## S2-A — December 12, 2026

Five 20-question sets, 100 new items (75 SBA, 25 SATA), 27 sets/540 cumulative (415 SBA, 125 SATA). All 14 section titles across 2.00/3.00/4.00 link to direct items. Original 440 items/revisions unchanged. Current published 3.00 (effective Jan 9, 2025), 2017 4.00 and revised Sep 4, 2025 CE policy used; 2024 draft not treated as law. Official text retrieved; several screenshots unavailable (see coverage-s2a.json). Source-specific immunization CE, specialty-site scope, CE documentation retention, and deficient-CE submission-channel discrepancies flagged. Raw mock correctness is not an official MPJE score. S2-B/C remain open. All 27 remaining Retake HTML pages found missing dock markers were corrected in b86572c; combined preview branch now includes full Retake navigation correction. Latest CI must verify site-wide release; do not represent as deployed. Previous dedicated S1-D QA #48981121652 passed at e7d55ac. Pure JS tests executed for all 540 items; new UI JS syntax parsed. No change to earlier question banks.

## S2-B — December 12, 2026

Five new 20-item sets (100 questions: 65 SBA, 35 SATA); 32 sets / 640 cumulative (480 SBA, 160 SATA). All 18 section titles in published 247 CMR 6.00 link to direct items. Prior 540 items and revisions preserved. All eleven official regulation PDF pages checked visually and in text; current 20.05/20.03 cross-check page verified. January 2026 application checklist indexed text retrieved but full PDF image access unavailable; distinguish 14-day ownership minimum from 45-day recommendation and checklist nonresident MCSR note from general 6.04 text. Nonresident PIC 14-calendar-day notice and 90-day change application are separate clocks; not authorization to operate without designated PIC. Printed 6.11(1) cross-reference, closure notice method, nonresident patient notice scope and federal transfer/disposal crosswalk remain flagged. Source ledger: site/retake/speed-run/coverage-s2b.json. Prior S2-A dedicated Speed Run QA and guided study QA passed; latest full site CI and actual public deployment still unverified. Pure JS regression assertions executed on the 640-item catalog. Next S2-C (8.00). Independent legal acceptance remains HOLD.

## S2-C — December 12, 2026

Five 20-item sets, 100 new items (68 SBA, 32 SATA); 37 sets / 740 cumulative (548 SBA, 192 SATA). All eight section titles in 247 CMR 8.00 linked to direct items; six of 15 CMR chapters now have sets. All previous 640 items and revision IDs preserved. All six regulation pages and four Policy 2026-02 pages checked in text and images; scope policy text and pages 5–6, intern hours guidance, and indexed Policy 2023-11 and vaccine policy introduction checked. Preserve distinct statutory/policy vaccine, expired out-of-state credential, and Schedule II ADD/transport paths. Policy 2026-02 supersedes 2024-03. Independent acceptance, complete nested coverage and full 105 CMR/PREP/ADD crosswalks remain open. S2 author-stage complete; S3 next. Structural JS assertions run before commit; remote CI and public deployment pending. `site/retake/speed-run/coverage-s2c.json`.

## S3-A — December 12, 2026

Six sets / 120 items (78 SBA, 42 SATA) added; 43 sets / 860 cumulative (626 SBA, 234 SATA). All 29 new section titles mapped; 9/15 chapters now linked. Previous 740 items and revision IDs preserved. All 17 regulation PDF pages and both loss policy pages visually inspected, including retries; §36A/B/C/E, c.94C §§7,12, current Board outsourcing application page, FDA registration and DSCSA records checked. Older statutory MCSR cycles, nonresident MCSR eligibility, printed cross-references and ambiguous incoming ownership application clock logged without unsupported interpretation. Full federal and statutory crosswalks and independent review remain open. Direct eCFR blocked this turn. `site/retake/speed-run/coverage-s3a.json`. Pure JS engine checks before commit; latest CI and public deployment pending. S3-B next.

## S3-B — December 12, 2026

Six sets / 120 items (81 SBA, 39 SATA), 49 sets / 980 cumulative (707 SBA, 273 SATA), all 19 new section titles linked, 13/15 chapters. All 860 earlier items and revisions preserved. Official 10/14/15/20 PDF text and all ten images reviewed; 2026-01 both images, 2026-03 p.2 and 2025-02 p.3 images checked; 2025-02 p.2, 2024-04, current reporting overview and disclosure form image access unavailable, official text read. Source-specific 10.03 vs 20.03 clocks, 20.02 vs 20.07 triggers, immediate defective SADE form, EM and certification clocks, outdated references, and CQI vs defective record scopes logged. Full USP/statutory/federal crosswalk and independent review HOLD. `site/retake/speed-run/coverage-s3b.json`. Incremental preview release on the existing route after targeted QA; broader release and public verification tracked separately. S3-C next.

S3-B release regression: initial catalog/scoring CI passed, mobile browser check failed on horizontal catalog overflow at 390px. Scoped wrapping/max-width corrections address long chapter/source text and buttons without hiding overflow; test now checks 320/390/768px and reports offending elements. Re-run required before release.

## S3-C — December 12, 2026

Five sets / 100 items (68 SBA, 32 SATA), 54 sets / 1,080 cumulative (775 SBA, 305 SATA), all 11 new section titles linked, 15/15 CMR chapters. All previous 980 questions and revision IDs preserved. All 11 physical pages of published 13/16 PDFs read visually and in text; duplicate 13.05 continuations, conflicting paragraph numbering, stale references and obsolete separate-business wording tracked. 243 CMR 2.12 relevant pages checked; 2019 advisory, current nuclear application and §24B½/¾ crosswalk distinguish PharmD grandfather, experience equivalence, 30-day extension and comorbidity scope; direct images for advisory/checklist unavailable. No new unsupported blanket exemptions or federal radiation authority. Full atomic requirement census, federal/state crosswalk and independent legal acceptance HOLD. `site/retake/speed-run/coverage-s3c.json`. Incremental release after targeted QA; S4 statutes next.

## Q1 — Note-first learning and question-quality gate

54 focused English study notes (268 rule bullets), 11 substantive question replacements, same 1,080 active items. See study_aids/retake-speed-run-quality-standard.md. Five purpose-only sections remain mapped as unscored context. 43 unaffected set revisions preserved; 11 revised sets retain earlier history under old revision keys. Full legal and item-level review remains open.

## Q2 — applied decisions and note enhancements
Six more bare-reference or paragraph-number questions replaced, including emergency CII quantity, faxed/deleted EPCS, setting-specific dispensing and facility/security exceptions. Total revised 17 of 1,080 in 14 sets; no new question padding. Original items and revisions preserved; existing 54 note packets retained and expanded to 276 cited rules, with direct links and source-map crosswalk disclosures. Exact source recheck of 105 CMR 721.010/.020(G)/.060(B), 247 CMR 9.04/9.19/9.21. All note-to-question anchors and engine validation executed; browser CI required. Author preview only.
