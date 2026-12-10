# F6 independent draft review — WV/RI exception scope and shared presentation

Review date: December 10, 2026 (America/New_York).

**Disposition: ACCEPT within the bounded scope below. No material legal or count defect found in the reviewed WV/RI delta.** The initially identified stale index link, cumulative-review wording, and inherited A07 evidence pointer have been corrected and reread. This does not approve all content in the hashed pages, convert any objective to PASS, or release the guide.

## Reviewed scope

Compared the exact working draft with `base/main` to distinguish the new changes from F2/F5. Reviewed the WV/RI changes in Chapter 13's `v4-pdmp-reporting-13` section, its generic HOLD explanation, the 14-jurisdiction query table and counts, A07's cross-reference, the index status paragraph, and WV/RI entries in `f6-state-evidence-delta.json`. Recounted the underlying research V4 ledger independently of its metadata.

Other states' legal conclusions are outside this review; their rows are included only in structural/count reconciliation. This reviewer did not edit the pages or ledger.

## Exact file hashes

SHA-256; relative to `/workspace/scratch/3ccfa2689001/`:

| Exact reviewed file | SHA-256 |
|---|---|
| `work/main/site/umpje/chapter-13.html` | `6cebdb2c8d23f74bca1693552187dff935b5dac59ca5280a7de4b3b6d0033ccd` |
| `work/main/site/umpje/appendix-a07.html` | `8b9fe6b0582d7bf0bf5cd24b583cede9a7f2ce53ee8a7b2cb5f51ba343ab1f96` |
| `work/main/site/umpje/index.html` | `4ef30bc6266618f4f256dd5ca3248598c7047b4544d7ee338327405e1d3668ea` |
| `work/main/docs/umpje/audits/2026-12-09-final/f6-state-evidence-delta.json` | `fdf60bfa18cc2e950df14581cebd24ac6ded785cd020f7b5e1ea309c3dc00a71` |
| `work/research/docs/umpje/v2/adopter-coverage-v4.json` | `c2d580ab30393cc25a74cac92931c868cbd21889c229812209c888bf639f35eb` |

Comparison input hashes:

| Baseline file | SHA-256 |
|---|---|
| `base/main/site/umpje/chapter-13.html` | `fbaa29cd74cb98cf573cff3e83fe010481ffb70829b5624245cc45334283389d` |
| `base/main/site/umpje/appendix-a07.html` | `5840c6235b8fc98f5c01fd6e120abd2e950d1cc2892fd36222fe970f4ed98f3b` |
| `base/main/site/umpje/index.html` | `b8618da5800ffe6cd24d85eb84ee496dfb4fd5fb3f26ffbcf84b479a2d3a7eb0` |

Later changes require a new hash/record or a specifically bounded follow-up; this acceptance is not a claim about unreviewed later bytes.

## Legal findings

### WV — accepted new delta

The draft accurately adds that §60A-9-7(h)'s connectivity defense names **(d) or (f)**, not **(g)**. It does not rewrite that unusual cross-reference or promise a blanket pharmacy outage exemption. Both the current Code and the signed 2016 enrolled bill agree. The original initial/annual requirement remains unchanged and is not presented as new F6 verification credit.

The draft preserves the distinction between the active pharmacy rule, other professional boards' rules, and reporting relief. It correctly retains HOLD and does not infer a supply cap or automatic refusal.

- [Current §60A-9-7](https://code.wvlegislature.gov/60A-9-7/), (d)–(h).
- [Signed 2016 SB454](https://code.wvlegislature.gov/signed_bills/2016/2016-RS-SB454-SUB2%20ENR_signed.pdf), PDF pages 46–47, corroborates the exact cross-reference.
- [Active 15 CSR 8](https://apps.sos.wv.gov/adlaw/csr/readfile.aspx?DocId=55196&Format=PDF), effective April 14, 2022, §8.1.a–b; no pharmacist query-outage procedure in §8.

### RI — accepted new delta

The draft accurately adds that §21-28-3.20(d)'s SUD/opioid-dependence exclusion names **(a) and (c)**, not PDMP subsection **(b)**. It preserves the 2026 removal of the prescribing modifier and the unresolved full pharmacy application/outage boundary. It does not turn the SUD exception into a query waiver or the opioid trigger into an all-controlled-drug rule.

- [Current §21-28-3.20](https://webserver.rilegislature.gov/Statutes/TITLE21/21-28/21-III/21-28-3.20.htm), (b)–(d), history records June 23, 2026.
- [2026 Pub. Laws ch.313](https://webserver.rilegislature.gov/PublicLaws/law26/law26313.htm), §§2,4, matches the consolidated text and effective date.

The unchanged RI reporting row still distinguishes the enacted one-business-day wording from the agency 24-hour instruction and the zero-report clock. No unsupported resolution of that HOLD was introduced.

### Main delta JSON — accepted

WV and RI are both `HOLD` before and after, with `core_approval: false`. Their `current_cell` objects exactly equal the respective `CS-PDMP-003` objects in the working V4 ledger. The F6 descriptions accurately identify the two new exception-scope findings; the earlier F2 independent records remain historical references rather than new objective approval.

## Counts and navigation

Direct count of status values in the working ledger:

| Population | Conditional | HOLD | PENDING | Total |
|---|---:|---:|---:|---:|
| Reporting, CS-PDMP-001 | 13 | 1 | 0 | 14 |
| Access, CS-PDMP-002 | 14 | 0 | 0 | 14 |
| Query/outage, CS-PDMP-003 | 6 | 8 | 0 | 14 |
| All PDMP cells | 33 | 9 | 0 | 42 |
| Entire V4 ledger | 701 | 210 | 363 | 1,274 |

The baseline directly recounts as 698/206/370 overall and 30/5/7 for PDMP. Thus the change is +3 conditional, +4 HOLD, −7 PENDING; the increase in HOLD is classification of previously pending research, not seven new legal errors or objective regressions.

The query table contains exactly 14 distinct jurisdictions. A07's `chapter-13.html#pdmp-query-comparison` destination exists once. Its six-conditional/eight-HOLD wording agrees with the query table and ledger. The index preserves 76 bounded PASS / 224 HOLD / 0 REVISE and clearly separates those objective units from the 1,274 state evidence cells.

The generic explanation is appropriate: HOLD does not prove a query mandate, require automatic refusal during an outage, or require each state to create an outage exception. It avoids borrowing another state's or professional role's rule.

## Stale or potentially misleading presentation reviewed

1. **Index latest-review pointer — resolved:** the current paragraph now points to `f6-pdmp-followup.md`. F4 remains the objective-overlay record, and is no longer labeled the latest PDMP correction record.
2. **Cumulative-versus-new review wording — resolved:** the current index explicitly says the ledger is cumulative and this follow-up does not claim a fresh recheck of every cell. This accurately describes the 42-cell population without implying 42 new current-source checks.
3. **Pending linked artifact:** the Chapter 13 F6 link and JSON `review_record` point to `f6-pdmp-followup.md`, which was not yet present in `work/main` when these hashes were recorded. This is expected during assembly; confirm that the final publication includes it. No broken deployed link is asserted.
4. **Inherited A07 evidence pointer — resolved:** A07-06's `CS-PDMP-001` link now points to authoritative `adopter-coverage-v4.json`, consistent with the updated findings/counts. The principal Chapter 13 anchor remains correct.

The dated earlier E5/December 4 study notes are historical labels, not representations of newly performed F6 verification. A07's former ambiguous statement that Colorado was “not operational” was correctly changed to distinguish scheduled UMPJE adoption from already operative PDMP law.

## Limits

No complete objective or common-state approval. No claim that every exemption has been exhaustively identified. No public deployment or mobile-visual check performed by this reviewer. Other agents' state-law review and the parent editor's final consistency/publication checks remain separate.

## Final A07 navigation-only follow-up

On December 10, 2026, verified the final A07-06 `CS-PDMP-001` target as:

`https://github.com/woojunxnam/oddments/blob/umpje-v2-scope-reset/docs/umpje/v2/adopter-coverage-v4.json`

Both `work/main/site/umpje/appendix-a07.html` and `work/research/site/umpje/appendix-a07.html` now have the identical SHA-256 **`8b9fe6b0582d7bf0bf5cd24b583cede9a7f2ce53ee8a7b2cb5f51ba343ab1f96`**. This supersedes the earlier A07 hash `6b2d7510554c628c74fd7fc95d4015d0e7ac4fcae36a37eb24dfb869a9d8fd4f`. **ACCEPT this link repair; no broad legal rereview was performed or needed for the navigation change.**

The index and main delta JSON still match their hashes in the table. At this follow-up the Chapter 13 hash was observed as `d28fc63b687f5ac8dfd57c5121acbe8fadfdda9d5c0389189ddf36bbb3bb1192`, different from the earlier reviewed chapter hash. The parent editor was notified. This navigation-only addendum does not assert unchanged Chapter 13 bytes or extend approval to any other agent's intervening changes.
