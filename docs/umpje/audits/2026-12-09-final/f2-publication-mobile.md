# F2 publication and mobile capture archive

**Reviewed:** December 9, 2026  
**Reviewer:** `/root/pdmp_scope_review`  
**F2 commit:** `0f1c4b1086fd3ba098f711d885bfca1b1a0875a7`  
**Run:** [GitHub Pages run 48361840380](https://github.com/woojunxnam/oddments/actions/runs/48361840380)

**F2 deployment and UMPJE public-asset verification succeeded. The overall workflow was still running at the recorded check.**

## Publication evidence

The GitHub run and full job response were read independently at **17:50:59 UTC (12:50:59 p.m. Eastern)**. The run's head SHA matches the F2 commit above.

| Step | Started, December 9 UTC | Completed, December 9 UTC | Result |
|---|---|---|---|
| 10 — Deploy to GitHub Pages | 17:34:59 | **17:35:05** | SUCCESS |
| 11 — Verify published UMPJE Study Preview pages | 17:35:05 | **17:35:11** | SUCCESS |

The deployed source contains **43 UMPJE assets: 40 HTML files, 2 CSS files and 1 JavaScript file**. The workflow's UMPJE step compares each built asset's SHA-256 with its public HTTP response. Its observed SUCCESS supplies the publication result; the asset count is corroborated by the exact F2 source inventory and manifest. Running-job logs were not downloaded.

At the observation time, run `48361840380` and job `148511132186` remained **in progress**, with no conclusion. Step 25, “Verify published Form G assets and isolated exam behavior,” was running, having started at 17:48:51 UTC. No failed step was observed. **This archive does not claim whole-pipeline PASS.**

## Four saved mobile captures

The existing `f2-mobile-captures.json` was compared with the actual saved files. All four PNGs decode successfully, have the recorded **390 × 844 pixel** dimensions, match the requested viewport and match their recorded SHA-256. Each image was visually inspected and shows its intended page heading and navigation; none is blank or shows an obviously wrong page.

| Saved viewport capture | Actual pixels | Bytes | Verified SHA-256 |
|---|---:|---:|---|
| [index.html](f2-mobile/index.png) | 390 × 844 | 164,511 | `36631d47af4957f280d0a2260eb9ae6a25f62c11da1bfbcc4e5abaea1c74b5dd` |
| [chapter-13.html](f2-mobile/chapter-13.png) | 390 × 844 | 76,372 | `73890a796c4001d9b6c9ef2d52082204d305ecea6f888967ce1caad51b4ba43b` |
| [chapter-24.html](f2-mobile/chapter-24.png) | 390 × 844 | 72,589 | `907ce97c747d8106f8f09706b726bd074e7420f8dd62e790299e63b5792836ec` |
| [appendix-a07.html](f2-mobile/appendix-a07.png) | 390 × 844 | 74,004 | `bcba728866c4f01fe0e668f75be465fc60cce069d8360316b6cb3fb66fee7f36` |

The metadata records HTTP 200 for each page, a mobile request and a cache-busting parameter matching an F2 commit prefix. Its source page paths match the intended captures. The recorded revision markers are present in the exact F2 HTML source. Marker detection is metadata/source evidence: these initial viewport screenshots do not necessarily show the marker itself.

The visible headings, notice cards and navigation fit within the captured width. A small fixed navigation control is visible at bottom-right. No interaction or scrolling was performed in this archival review.

## Evidence limits and storage

These are four initial viewport captures, not a complete mobile, accessibility or full-page/table audit. Their metadata provides no exact creation timestamp; file modification times were not treated as capture times. This report archives F2 publication only. F3 publication requires its separate run and checks.

The companion JSON contains sanitized observations and canonical public URLs. Signed screenshot delivery URLs and URL queries are omitted. Preserve the relative `f2-mobile/` subdirectory when copying this report and the four PNGs into the audit archive. No public page, workflow, or saved screenshot was modified by this review.

