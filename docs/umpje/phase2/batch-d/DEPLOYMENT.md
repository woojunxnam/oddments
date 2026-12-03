# Phase 2D deployment evidence

Updated December 3, 2026. Public deployment verification is pending for the Phase 2D content commit.

## Before deployment

The packet and website integration are ready. The new lesson, existing navigation, MA comparison layer and scoped mobile fix will be deployed together. The formal question bank remains unreleased.

A diagnostic Pages run at commit `afaca697560c7f49435af710e3911c24c1144474` deployed successfully and matched all 16 then-existing UMPJE assets. Its whole-site responsive check reproduced the existing MA drug-lab failure at 320 CSS pixels: document width 348; drug cards approximately 314.22 pixels inside a 252-pixel catalog. Run [47153859430](https://github.com/woojunxnam/oddments/actions/runs/47153859430) records that measured failure.

The mobile catalog used an automatic minimum track (`1fr`). The localized correction uses `minmax(0, 1fr)` and allows card contents to shrink and wrap. It does not clip overflow or relax the test threshold. The lab stylesheet URL is versioned with its content hash. Its legal text and question records are unchanged.

The existing responsive test now additionally requires UMPJE Chapters 04, 14 and 19 at 320 and 390 CSS pixels. It checks highlight appearance and state, keyboard operation of sources and recall disclosures, expanded-layout width and table containment. Runtime results will be recorded after the content deployment completes.
