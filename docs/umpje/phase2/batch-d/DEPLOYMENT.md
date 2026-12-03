# Phase 2D deployment evidence

Updated December 3, 2026. **Phase 2D is publicly deployed. Its content and targeted desktop/mobile reading checks passed. The whole-site workflow failed later at the unchanged legacy page's 768px overflow check.**

## Public result

Content commit: [`4a3a5cdbc2b72cd212f3e18fccbe84be22e9c05f`](https://github.com/woojunxnam/oddments/commit/4a3a5cdbc2b72cd212f3e18fccbe84be22e9c05f). Pages run: [47156985605](https://github.com/woojunxnam/oddments/actions/runs/47156985605), deploy job `144433624206`.

Public lesson: [Chapter 04 — 503A and 503B compounding](https://woojunxnam.github.io/oddments/umpje/chapter-04.html). [Chapter index](https://woojunxnam.github.io/oddments/umpje/index.html) shows 13 chapters, 144 preview rules and 107/300 partially drafted units.

| Check | Observed result |
| --- | --- |
| Pages deployment step | SUCCESS |
| Published UMPJE files versus the deployed commit | 17/17 exact byte matches |
| Chapter 04 desktop layout | 1363px viewport; 1348px document; no page overflow |
| Desktop highlights | Blue → transparent → same blue; pressed state changes correctly |
| Desktop disclosures | Source, MA0026, first recall hint and full reasoning visibly open |
| Chapters 04, 14 and 19 at 320px and 390px | All six `UMPJE_READING_QA` records PASS |
| Narrow-width interaction | Highlight appearance/state and keyboard opening/closing of source and recall controls pass; Chapter04 checks both hint and reasoning |
| Narrow-width tables | All present tables stay inside their horizontal scroll regions |
| Drug-lab layout after the measured fix | 320, 390, 768 and 1440px capture assertions completed; execution advanced to later pages |
| Existing public practice payload, refresh assets, draft33 browser behavior and study-hub checks | PASS in this Pages run |
| Whole workflow | FAIL at `legacy.html`, 768px viewport / 932px document |

The six UMPJE records are copied into [QA.json](QA.json). Workflow artifacts retain the narrow-view screenshots and the later legacy overflow diagnostic. The drug-lab result follows from the helper completing all four unchanged assertions before reaching the later legacy check; the helper does not skip failing widths.

The legacy failure concerns an unchanged page and stylesheets. Its sections extend to approximately 932px within a 768px viewport. This additional layout issue remains open; no clipping workaround or weakened test was used. Later Chapter30/FormC–H browser steps were skipped after that failure. The separate QA, online-practice-release and refresh/navigation workflows were still running when this evidence was recorded; this document does not claim that all repository CI passed.

Mobile checks use Chromium and three representative UMPJE chapters. They are not a full accessibility certification, every-device test, or print verification. Formal UMPJE question release remains false. The completed preview review and source hashes are recorded separately in [REVIEW.md](REVIEW.md).

## Before deployment

The new lesson, chapter navigation, MA comparison layer and scoped mobile fix were deployed together. The formal question bank remains unreleased.

A diagnostic Pages run at commit `afaca697560c7f49435af710e3911c24c1144474` deployed successfully and matched all 16 then-existing UMPJE assets. Its whole-site responsive check reproduced the existing MA drug-lab failure at 320 CSS pixels: document width 348; drug cards approximately 314.22 pixels inside a 252-pixel catalog. Run [47153859430](https://github.com/woojunxnam/oddments/actions/runs/47153859430) records that measured failure.

The mobile catalog used an automatic minimum track (`1fr`). The localized correction uses `minmax(0, 1fr)` and allows card contents to shrink and wrap. It does not clip overflow or relax the test threshold. The lab stylesheet URL is versioned with its content hash. Its legal text and question records are unchanged.

The existing responsive test additionally requires UMPJE Chapters 04, 14 and 19 at 320 and 390 CSS pixels. It checks highlight appearance and state, keyboard operation of sources and recall disclosures, expanded-layout width and table containment. Those targeted runtime checks passed in the content deployment above.
