# Independent F2 static QA

Date: 2026-12-09. Baseline: `c2191d1091def4bd6fa350176e749393bd47451c`. Result: **PASS** for the inspected candidate snapshots. Legal accuracy, mobile rendering and deployment are separate.

The QA tree was assembled from all **43 current UMPJE assets**, each matched to the exact baseline Git blob SHA retrieved from GitHub. Three shared CSS/JS files were fetched from that commit and also matched. Exact F1 files replaced historical working copies before the new candidate was applied; no stale pre-F1 baseline was used.

Final staged changes inspected: **Chapter 13, Chapter 24, Appendix A07 and index**. The checker was rerun after the index progress update. These are the four changed public files in the final candidate manifest.

| Check | Result |
|---|---|
| HTML pages | 40 |
| UMPJE internal page/fragment links | 1,648 checked; zero missing |
| Existing HTML IDs | 1,562 preserved; no duplicates or removals |
| Tables | 278; all have a horizontal-scroll wrapper |
| Local asset references, including shared assets | 190 checked against six existing asset files |
| MA comparison disclosures | 189 unchanged |
| Existing unscored recall sections | 146 unchanged |
| Out-of-scope URLs | 1,357 inventoried; not exhaustively fetched |
| Question-bank changes | No bank file is part of the candidate change set; the 272-bank content was not revalidated |

Only three new HTML IDs were added: `pdmp-outage-f2-13`, `mailback-boundaries-f2-24`, and `liner-boundaries-f2-24`. The original checker also confirmed English document language, viewport metadata and single main/H1 structure. This is not complete HTML conformance or accessibility certification.

The [machine-readable QA report](f2-static-qa.json) records the baseline Git blob SHAs, final candidate SHA256 values, exact changed-file set and preservation results. The original checker has a historical hard-coded parent field; the consolidated report supplies the verified c2191d1 baseline.

Actual small-viewport layout, interactive browser behavior, external-site availability, GitHub CI and publication are not established by this static QA.
