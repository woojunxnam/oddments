# F6 independent draft review — Iowa, Kansas, Montana, Nebraska, Virginia

Review date: **2026-12-10**. Reviewer role: independent check of the root-authored draft against official sources. Scope: the five new query rows and the Iowa/Kansas revised access rows inside `#v4-pdmp-reporting-13`, plus their detailed cells in the F6 delta. This does not independently approve counts, the whole chapter, the full objectives, or release.

## Final result: bounded ACCEPT after verified corrections

Both findings below are **resolved** in the revised draft. The reviewer reread all seven scoped HTML rows and all seven detailed JSON cells after the root's changes. Iowa now makes agent registration conditional on delegation. Virginia now preserves initiation of a new opioid course and the expectation at the outset; its JSON detail was tightened consistently. No remaining defect was found in the scoped claims. Montana, Nebraska, and Virginia remain researched HOLD; this acceptance is of accurate wording and evidence boundaries, not closure of their legal questions.

| File | SHA-256 at final recheck |
|---|---|
| `/workspace/scratch/3ccfa2689001/work/main/site/umpje/chapter-13.html` | `6cebdb2c8d23f74bca1693552187dff935b5dac59ca5280a7de4b3b6d0033ccd` |
| `/workspace/scratch/3ccfa2689001/work/main/docs/umpje/audits/2026-12-09-final/f6-state-evidence-delta.json` | `fdf60bfa18cc2e950df14581cebd24ac6ded785cd020f7b5e1ea309c3dc00a71` |

Scoped-content fingerprints permit later verification if unrelated parts of these shared files change:

- Seven selected raw HTML `<tr>...</tr>` strings, in document order, joined by newline, UTF-8: `603da5a3019f14eee2856b971a35b289dc0dab4e1bad2675a90ac287a4b01cd0`.
- Seven detailed delta objects (including `current_cell`, in document order), serialized with Python `json.dumps(..., ensure_ascii=False, sort_keys=True, separators=(',', ':'))`, UTF-8: `0d634ae156022dd29b392d00075ce17bc5c24823ede0758acdb65719bdd48347`.

No aggregate count, whole-objective, complete legal-route, or release approval is implied. The initial review and the two resolved findings are retained below for traceability.

## Exact draft reviewed

| File | SHA-256 at initial inspection |
|---|---|
| `/workspace/scratch/3ccfa2689001/work/main/site/umpje/chapter-13.html` | `ef093e9c8460ccddaf61553a6404a36bc96b4f126f4138b44c75d9e980687440` |
| `/workspace/scratch/3ccfa2689001/work/main/docs/umpje/audits/2026-12-09-final/f6-state-evidence-delta.json` | `44b5369be904ac38e18162461249fc26d73b419f4df340b8d1ff8a0d43dd5e38` |

The HTML was parsed to isolate the exact state rows and read together with the surrounding instruction paragraphs. The JSON was parsed successfully and the IA/KS access and IA/KS/MT/NE/VA query cells were inspected. The reviewer did not modify either input file or any remote file.

## Initial result: two narrow wording revisions required

The underlying IA/KS bounded conclusions and MT/NE/VA researched-HOLD boundaries are supported. Two sentences should be corrected before accepting this exact draft because their wording can change a beginner's understanding of the trigger or access route.

### F6-5ST-01 — Iowa access wording inadvertently makes an agent sound mandatory

Location: access table, IA row, bounded-finding column.

Draft wording: “Care-purpose certification and a registered agent are required under Iowa Code §124.553(1)(a).”

Problem: a pharmacist may request information personally. Agent registration is required **if access is delegated**; the pharmacist is not required to use an agent. The next sentence correctly describes the number and qualifications of delegates, but it does not remove the first sentence's ambiguity.

Required replacement:

> The requester must certify a patient-care purpose. If access is delegated, the agent must register under Iowa Code §124.553(1)(a).

Keep the following 30-delegate sentence. It is supported, including its application to pharmacists, by the definition chain below. The corresponding JSON cell already says “registered agent route” and does not expressly make delegation compulsory; no status change is needed.

Official authority: [Iowa Code 124.553(1)(a)(1)](https://www.legis.iowa.gov/docs/code/2026/124.553.pdf).

### F6-5ST-02 — Virginia summary omits initiation of a new course

Location: query/outage table, VA row, bounded-finding column.

Draft wording includes “an opioid course expected to exceed seven consecutive days.”

Problem: the current subsection (B) trigger attaches **at initiation of a new course of treatment** that includes opioids anticipated at the outset to last more than seven consecutive days. Merely describing a course duration can be read as an every-refill or every-visit trigger. The row is correctly HOLD for the wider pharmacist question, but the verified prescriber fact should still preserve its trigger.

Required replacement for that portion:

> when initiating a new course of opioid treatment expected at the outset to exceed seven consecutive days

Keep the separate addiction-therapy reference, current-version boundary, and distinction between (C)(5) and (C)(6). The detailed JSON is not affirmatively wrong, but adding “initiating a new course” to its `source_checked_detail` would improve the evidence trail.

Official authority: [Va. Code 54.1-2522.1(B), version effective until July 1, 2027](https://law.lis.virginia.gov/vacode/title54.1/chapter25.2/section54.1-2522.1/).

## Focused conclusions

| Draft component | Initial review result | Reason |
|---|---|---|
| IA access | **REVISE F6-5ST-01**, otherwise supported | Delegation is optional; delegated access requires registration. The 30-person ceiling and credential/care limitations are supported. |
| KS access | **Bounded ACCEPT** | Registered pharmacy technicians and interns remain in the statutory list. HB 2068 removes the former Board-rule catch-all effective April 30, 2026. |
| IA query | **Bounded ACCEPT** | The row says section-specific and preserves other possible duties. The requested transmission extension is correctly treated as reporting. |
| KS query | **Bounded ACCEPT** | The Act-only no-duty statement matches 65-1688. The citation correctly omits nonexistent subsection letters. |
| MT query | **Bounded ACCEPT of researched-HOLD wording** | Prescriber/agent trigger, Board-reported technical failure, and separate reporting-extension boundary are supported. No full pharmacy conclusion is asserted. |
| NE query | **Bounded ACCEPT of researched-HOLD wording** | Reporting/access and the agency's Medicaid prescribing summary are separated; the missing 2026 rule text is openly identified. |
| VA query | **REVISE F6-5ST-02**, otherwise supported researched-HOLD wording | Current/future version distinction and prescriber-only outage attachment are accurate; preserve the new-course trigger. |
| Seven detailed JSON cells in scope | **Bounded ACCEPT of factual metadata** | Narrow limits and false `core_approval` are retained. IA definition-chain citations and VA new-course wording can be added as evidence refinements. No promotion is awarded here. |

## Iowa practitioner definition: pharmacist inclusion verified

The definition chain supports use of the 30-delegate provision in a pharmacist access row:

1. **481 IAC 556.1** incorporates the definitions in chapter 550.
2. **481 IAC 550.1** expressly incorporates Iowa Code **124.101 and 155A.3**.
3. **Iowa Code 155A.3(39)** expressly lists **pharmacist** within “practitioner.” Section **124.101(27)(a)** also includes a person permitted to dispense controlled substances in professional practice.
4. **481 IAC 556.3(3)** permits an adequate number, no more than 30, of credentialed health professionals directly involved in the patient's care; the practitioner is responsible for their PMP access.

Thus this is not a transfer of a prescriber-only rule to a pharmacist. The cap is not a statement that every employee qualifies. Recommend adding the definition chain to the audit source list so later reviewers can reproduce the conclusion.

Sources:

- [481 IAC 556.1 and 556.3(3)](https://www.legis.iowa.gov/docs/iac/chapter/481.556.pdf)
- [481 IAC 550.1](https://www.legis.iowa.gov/docs/iac/chapter/481.550.pdf)
- [Iowa Code 155A.3(39), 2026](https://www.legis.iowa.gov/docs/code/2026/155A.3.pdf)
- [Iowa Code 124.101(27), 2026](https://www.legis.iowa.gov/docs/code/2026/124.101.pdf)

The chapter 556 delay note states that the July 16, 2025 date was delayed and the delay lifted August 11, 2025. The draft does not claim the original date was uninterrupted. The former 657 chapter is appropriately excluded as current shortcut authority.

## Kansas citation, enactment, and scope checks

**65-1688 is unlettered in the current official HTML.** Its no-duty paragraph supports the bounded PMP Act statement, but the correct pinpoint is `K.S.A. 65-1688`, or “second paragraph,” not invented `(a)`/`(b)`. Both exact root-authored files inspected here use the correct unlettered citation. The reviewer's earlier research memo used `(a)–(b)` as an erroneous label; do not carry that label into publication.

The Secretary of State's actual HB 2068 publication retains healthcare delegates in amended 65-1682(c)(1), including technicians and interns, and strikes former (c)(3). Section 8 links effectiveness to Register publication; the publication is April 30, 2026. The delayed July 2027 compounding provision is a different section. The current statute definition HTML must therefore be read with the enacted amendment, as the draft states.

Sources:

- [K.S.A. 65-1688](https://www.kslegislature.gov/b2025_26/laws/065_000_0000_chapter/065_016_0000_article/065_016_0088_section/065_016_0088_k/)
- [K.S.A. 65-1685(c)(1),(9),(12)](https://www.kslegislature.gov/b2025_26/laws/065_000_0000_chapter/065_016_0000_article/065_016_0085_section/065_016_0085_k/)
- [April 30, 2026 Register, HB 2068 §§5,8](https://www.sos.ks.gov/publications/register/Volume-45/Issues/Issue-18/04-30-26-54116.html)

The later reconciliation act, [2026 Chapter 155, HB 2029](https://www.kssos.org/publications/sessionlaws/2026/Chapter-155-HB-2029.html), is identified in the session-law chain. Its listed HB 2068 reconciliation concerns **40-3402**, the liability-insurance section; the draft does not rely on those insurance provisions. The retained healthcare-agent example is bounded and does not claim a full portal-access audit.

## Montana, Nebraska, Virginia source boundaries

**Montana:** [MCA 37-7-1515](https://mca.legmt.gov/bills/mca/title_0370/chapter_0070/part_0150/section_0150/0370-0070-0150-0150.html) identifies the prescriber/agent trigger and conditions its technological-failure exception on Board reporting. [MCA 37-7-1503(2)(a)(ii)](https://mca.legmt.gov/bills/mca/title_0370/chapter_0070/part_0150/section_0030/0370-0070-0150-0030.html) separately authorizes Board-granted submission extensions. The draft preserves both actor and action boundaries.

**Nebraska:** [71-2454](https://www.nebraskalegislature.gov/laws/statutes.php?statute=71-2454) supports the reporting/access distinction. [DHHS Pharmacy Services](https://dhhs.ne.gov/Pages/Medicaid-Provider-Pharmacy-Services.aspx) identifies providers prescribing Class II medication to Medicaid patients. [DHHS Title 471 index](https://dhhs.ne.gov/Pages/Title-471.aspx) lists chapter 18 as amended July 19, 2026. The exact draft openly preserves the unresolved current-rule question; it does not substitute old text or assert a universal no-duty rule.

**Virginia:** The live [54.1-2522.1](https://law.lis.virginia.gov/vacode/title54.1/chapter25.2/section54.1-2522.1/) includes current and future versions. The draft correctly chooses the version effective until July 1, 2027 and distinguishes system unavailability in (C)(5) from prescriber emergency/disaster with documentation in (C)(6). Both attach to (B). F6-5ST-02 is the only required correction in this row.

## Acceptance boundary

The two wording changes were verified in the files identified by the final hashes above. This reviewer accepts the **seven scoped rows and their bounded source metadata**. Such acceptance does not establish all special-setting/payer duties, close MT/NE/VA HOLD cells, change whole-objective adjudication, validate aggregate counts, or approve the rest of the website. Later changes affecting the reviewed rows or cells require rechecking; unrelated changes can be distinguished using the scoped-content fingerprints.
