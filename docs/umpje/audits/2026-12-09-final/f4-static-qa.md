# F4 static QA — PASS (final)

**Date:** December 9, 2026  
**Reviewer:** /root/pdmp_scope_review  
**Baseline:** deployed F3 commit `3d90371c87c18659da1a9a5fa6848012865cc392`  
**Rerun:** `python reviews/run_f4_static_qa.py --final`

Index is included in the staged candidate. This report covers static source structure and preservation, not legal approval or deployment.

## Results

| Check | Result |
|---|---|
| Exact baseline assets verified by Git blob SHA and SHA-256 | 43 |
| Independently fetched F3 baseline pages also matched | 6 |
| Shared assets verified by Git blob SHA | 3 |
| HTML pages parsed | 40 |
| Internal page/fragment links checked | 1659 |
| Tables / without scroll wrapper | 280 / 0 |
| Local/shared asset references checked | 190 |
| Existing IDs / removed | 1569 / 0 |
| Existing MA disclosure blocks / changed | 189 / 0 |
| Existing unscored recall sections / changed | 146 / 0 |
| Changed candidate public files | 4 |
| Staged input files unchanged by this run | True |
| Errors | 0 |

The candidate is assembled only in `reviews/f4-qa-tree`. Existing staged pages are read, not edited. Baseline identity uses the F3 manifest's **candidate** Git blob SHAs, which are the deployed F3 files, rather than the older parent SHAs. All 40 pages are checked for duplicate IDs, English language, viewport metadata, one main region and one H1. All local UMPJE page and fragment destinations are checked; shared style/script assets must exist and match the baseline.

## Exact changed-file SHA-256 values

| Path | Candidate SHA-256 |
|---|---|
| `site/umpje/appendix-a01.html` | `6406be281493b0050d317bf777f25bf166cc192b80c9db0564a95fd438c9828c` |
| `site/umpje/chapter-20.html` | `ded3c28456023ac9231945d00a2d451ff0a994461ca582bd80fccb8452687890` |
| `site/umpje/chapter-21.html` | `43062891e8839d808a76fb770e8dbaa1d0825f058606974708eb388dc4e100bc` |
| `site/umpje/index.html` | `b8618da5800ffe6cd24d85eb84ee496dfb4fd5fb3f26ffbcf84b479a2d3a7eb0` |

The JSON report contains the full 43-file candidate manifest, Git blob SHAs and staged input hashes.

## Findings

No static errors found.

## Branch-specific preservation

The main branch uses the complete deployed F3 baseline at `3d90371c87c18659da1a9a5fa6848012865cc392`. Its 43 assets and three shared assets were verified before overlaying the frozen four-page candidate. The four research pages were separately compared against immutable research commit `587a3507a67a0d3275c769ca302a8480ddfa317a` using Git blob SHAs retrieved from GitHub: **4 baseline files, 132 existing IDs, 7 MA blocks and 14 recall sections**. No old ID or protected block may be removed or changed. The research comparison is scoped to its changed pages, not a full research-tree link sweep.

Both staged branches match the author's supplied exact public SHA-256 freeze. The original objective register retains blob `34ceeec172c94df98fe8e570012cc0b7a5e6a360`. No staged change outside the four public pages and audit/administrative documentation boundary is permitted; canonical/source, bank and state-ledger changes remain outside that boundary. Administrative overlay reconciliation is a separate check.

## Preserved scope and limits

All existing IDs, MA comparison disclosure blocks and recall sections are compared to deployed F3. No question-bank file belongs to the candidate change set; the 272-question bank is not revalidated. The check rejects other staged public changes outside Ch20, Ch21, A01 and index. Official external sources and MA-page URLs (1365 distinct out-of-scope destinations) are inventoried, not fetched.

This is not complete HTML conformance, accessibility, actual mobile rendering, HTTP-link health or legal verification. It does not establish CI or deployment success. Rerun the checker after any staged content changes; final release checks must use these exact recorded hashes.
