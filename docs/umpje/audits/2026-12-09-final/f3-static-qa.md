# F3 static QA — PASS (final)

**Date:** December 9, 2026  
**Reviewer:** /root/pdmp_scope_review  
**Baseline:** deployed F2 commit `0f1c4b1086fd3ba098f711d885bfca1b1a0875a7`  
**Rerun:** `python reviews/run_f3_static_qa.py --final`

Index is included in the staged candidate. This report covers static source structure and preservation, not legal approval or deployment.

## Results

| Check | Result |
|---|---|
| Exact baseline assets verified by Git blob SHA and SHA-256 | 43 |
| Independently fetched F2 baseline pages also matched | 7 |
| Shared assets verified by Git blob SHA | 3 |
| HTML pages parsed | 40 |
| Internal page/fragment links checked | 1652 |
| Tables / without scroll wrapper | 279 / 0 |
| Local/shared asset references checked | 190 |
| Existing IDs / removed | 1565 / 0 |
| Existing MA disclosure blocks / changed | 189 / 0 |
| Existing unscored recall sections / changed | 146 / 0 |
| Changed candidate public files | 5 |
| Staged input files unchanged by this run | True |
| Errors | 0 |

The candidate is assembled only in `reviews/f3-qa-tree`. Existing staged pages are read, not edited. Baseline identity uses the F2 manifest's **candidate** Git blob SHAs, which are the deployed F2 files, rather than the older parent SHAs. All 40 pages are checked for duplicate IDs, English language, viewport metadata, one main region and one H1. All local UMPJE page and fragment destinations are checked; shared style/script assets must exist and match the baseline.

## Exact changed-file SHA-256 values

| Path | Candidate SHA-256 |
|---|---|
| `site/umpje/appendix-a01.html` | `e957da3056216687400b3bfec4679089f7ac1fb85388ad862e9e5a2a29ee8258` |
| `site/umpje/appendix-a07.html` | `84c67d6fb1c670fd4b00f339b040cd9c80c6cd0f8cc764331c7ea443058d0580` |
| `site/umpje/chapter-13.html` | `55ffa80cd53a453d627d71453763abbdf5568bdffa568319a02a657b629ed753` |
| `site/umpje/chapter-21.html` | `b59e3da3407b98993c81a7775cbbe5419166b67574ad8c7b87e50216c42a30c8` |
| `site/umpje/index.html` | `d97cb8f7cdaa5dfc56ce6031c64352b68be7a30501d70fbd4f398b03e8d531ac` |

The JSON report contains the full 43-file candidate manifest, Git blob SHAs and staged input hashes.

## Findings

No static errors found.

## Preserved scope and limits

All existing IDs, MA comparison disclosure blocks and recall sections are compared to deployed F2. No question-bank file belongs to the candidate change set; the 272-question bank is not revalidated. The check rejects other staged public changes outside Ch13, Ch21, A01, A07 and index. Official external sources and MA-page URLs (1364 distinct out-of-scope destinations) are inventoried, not fetched.

This is not complete HTML conformance, accessibility, actual mobile rendering, HTTP-link health or legal verification. It does not establish CI or deployment success. Rerun the checker after any staged content changes; final release checks must use these exact recorded hashes.
