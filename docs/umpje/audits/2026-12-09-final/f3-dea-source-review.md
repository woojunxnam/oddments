# F3 independent DEA source review

Review date: December 9, 2026 (America/New_York). Reviewer: independent legal delta reviewer, separate from the author. Public parent: `0f1c4b1086fd3ba098f711d885bfca1b1a0875a7`; research parent supplied for the round: `3f567813a90ffd59f178e794e25b590b3125921e`.

## Decision on the current public text

| Frozen objective | Scope | Current-text recommendation | Reason |
|---|---|---|---|
| UMPJE-CH21-U03 — Separate registration requirements and location exceptions | FEDERAL | HOLD pending the specific additions below | The ordinary rule and prescribing-only office example are supported. The broader location-exception coverage and the EMS first-delivery notice clock remain incomplete. |
| UMPJE-CH21-U05 — DEA number structure and verification limitations | FEDERAL | PASS | Independent visual inspection now resolves the frozen visual-evidence gap; the existing edition-qualified teaching is supported. |

These are objective-level recommendations within the frozen federal scope. They do not approve a chapter, the whole study guide, state overlays, canonical release flags, or USP content. No public content, question, canonical record, or ledger was edited by this reviewer.

## Exact inputs and scope

The three public inputs were fetched from the exact public parent with the GitHub connector. Local byte counts and Git blob hashes were checked against the returned GitHub SHAs. The objective descriptions and original FEDERAL scope were read in the frozen `objective_dispositions.json`, `coverage-matrix.json`, and `v4-objective-triage.json`. A provisional state-overlay workflow is not treated as a change to the frozen federal objective.

| Public source | Git blob SHA | SHA-256 |
|---|---|---|
| site/umpje/chapter-21.html | `0a0c60c71c27da83cad68e823afa1a6272cbc0b0` | `7cff1717e6ec69beebb975f3a1974c6a9bbbbe8caf57267074537ae062757f0b` |
| site/umpje/appendix-a01.html | `aa51192bf885c21f36b8bdb647d01fdf365780cf` | `ba756d4918404d257de91f65a33a6e06693ffe90838cc2b92fd563c54af567bc` |
| site/umpje/appendix-a04.html | `5098169bf16197a5d9b4e47c871d4694ec4aed26` | `abcfad717f17863a290c4346aae2c8c0bb8c29c35fa04c12f95b265a67f781c1` |

Read locations: Ch21 `#UMPJE-R-0048`, its adjacent registration context and recall, `#v4-02c-05` including the institutional-practitioner and number-verification sections, and `#ems-registration-21`; registration-related material in A01 and A04. Existing unrelated state tables and questions were not re-adjudicated.

## U03 — precise correction scope

Add a compact location-exception explanation after the existing paragraph under “Separate registrations and exemptions” in Ch21 `#v4-02c-05`. Preserve the ordinary pharmacy rule and existing prescribing-office example. The following are the necessary distinctions from [21 CFR 1301.12](https://www.ecfr.gov/current/title-21/section-1301.12):

| Provision | Required teaching boundary |
|---|---|
| (b)(1), warehouse | Storage for a registrant can qualify. The exception fails for direct distribution to another registered location apart from the originating location, or to the carriers/warehousemen and their employees specified by the cited statutes. Do not treat every warehouse as exempt. |
| (b)(2), sales office | Agents may solicit, make, or supervise sales. No controlled stock except display or lawful samples, and no dispatch point for sales orders. |
| (b)(3), practitioner office | Retain the same-state registration, no stock, and no regular administration/other dispensing conditions. |
| (b)(4), freight forwarding | Documented written notice goes to the facility-area SAC and each relevant distributing-registration-area SAC; approval is required. The facility-area SAC's 30-day response clock begins at confirmed receipt. Silence is not approval. Link the enumerated notice contents. |
| (b)(5), EMS | Cross-reference the first-delivery clock below. |
| (c), veterinarian | A registered veterinarian may transport and dispense in ordinary veterinary practice at a nonprincipal site in a state where licensed. Do not import the prescribing-office same-state registration test. |

In Ch21 `#ems-registration-21`, retain the per-state option and qualifying hospital route, then state the missing operative conditions from [21 CFR 1301.20(b)](https://www.ecfr.gov/current/title-21/chapter-II/part-1301/subject-group-ECFR0f5a129834f0129/section-1301.20): the registered EMS agency may move controlled substances from its registered location to its unregistered location after designating the destination as a stationhouse and notifying DEA at least 30 days before the first delivery. Notification supplies the stationhouse name and physical address online through DEA. This qualifying delivery is not distribution. The trigger is first delivery, not the first administration or a registration renewal. This EMS advance-notice period must remain distinct from the freight-facility SAC response period.

The EMS final rule took effect March 9, 2026. Its April 1 correction changes the administration paragraphs' numbering to §1306.07(g)–(h); it does not remove the location-notice requirement. Sources: [91 FR 5216](https://www.federalregister.gov/documents/2026/02/05/2026-02288/registering-emergency-medical-services-agencies-under-the-protecting-patient-access-to-emergency), [91 FR 16167 correction](https://www.federalregister.gov/documents/2026/04/01/C1-2026-02288/registering-emergency-medical-services-agencies-under-the-protecting-patient-access-to-emergency).

Two related boundaries were checked to avoid introducing a false general exemption. Separate independent activities remain subject to the specified coincident-activity rules in [§1301.13(e)](https://www.ecfr.gov/current/title-21/section-1301.13). Under [§1301.27(b)–(c)](https://www.ecfr.gov/current/title-21/section-1301.27), a retail pharmacy operating automated dispensing systems at an LTCF needs a registration at each LTCF location; each operating pharmacy registers even at a shared LTCF. The additional-registration fee exemption is not exemption from registration. A concise source cross-reference is useful; this review does not reopen the separate LTCF objective or its state overlay.

A01 has no conflicting EMS deadline. Adding the EMS clock to its federal-number table would aid retention, but omission from a selective appendix is not itself an independent legal error. A04 makes no conflicting location or DEA-number claim in the inspected sections. No substantive A04 change is required for these two objectives.

### Additional statutory location exceptions — follow-up verification

The author's current-statute check identified two further relevant omissions. Independent follow-up confirms that both are operative parts of the frozen federal location objective, even though they are not separately enumerated in §1301.12. They must be included before U03 closes.

| Authority | Required additional boundary |
|---|---|
| [21 USC 822(e)(3)](https://uscode.house.gov/us/usc/t21/s822/) | The mobile-medication exception concerns registrants dispensing under §823(h) for maintenance/detoxification treatment and remains subject to applicable operating standards. It is not permission for an ordinary pharmacy or practitioner to dispense from any mobile site. |
| [21 USC 822(e)(4)(A)–(B)](https://uscode.house.gov/us/usc/t21/s822/) | A §823(g) research registrant may use one registration where all research sites are within the same city or county AND under the same institution, organization, or agency's control. Notify every research, storage, or administration site in the application or before the respective activity. This location paragraph has no 30-day notice period; do not borrow the different additional-researcher rule in §822(c)(4). |
| [21 CFR 1301.13(e)(4)](https://www.ecfr.gov/current/title-21/section-1301.13) | Mobile OTP operation requires written notice and explicit written approval from the local DEA office before operation, and stays within the registered OTP's state. Vehicle documentation and other operating conditions remain applicable. Components cannot exchange stock while deployed, act as collectors, serve as hospitals/LTCFs/EMS vehicles, or carry patients. |

The research-site amendment was enacted in [Pub. L. 119-26 §3(c), July 16, 2025](https://www.govinfo.gov/content/pkg/PLAW-119publ26/html/PLAW-119publ26.htm). Section 7(a) expressly applies the amendments from enactment regardless of implementing-rule finalization. The separate six-month rulemaking instruction in §5 does not postpone the statutory site exception.

The mobile-unit statute comes from [Pub. L. 117-328, division FF §1252(a), December 29, 2022](https://www.govinfo.gov/content/pkg/PLAW-117publ328/html/PLAW-117publ328.htm). Pub. L. 119-26 §4 corrects its reference to §823(h), effective as part of the earlier enactment. The mobile-component regulatory pathway already took effect [July 28, 2021, 86 FR 33861](https://www.federalregister.gov/documents/2021/06/28/2021-13519/registration-requirements-for-narcotic-treatment-programs-with-mobile-components). Thus neither the mobile exception nor the research-site exception is a future-2027 rule.

The LTCF separate-registration/fee distinction above was rechecked against the December 7, 2026 eCFR display. Its original final rule was effective [June 13, 2005, 70 FR 25462](https://www.federalregister.gov/documents/2005/05/13/05-9538/preventing-the-accumulation-of-surplus-controlled-substances-at-long-term-care-facilities). Include that concise distinction in the location discussion; it does not approve the separate LTCF objective.

Warehouse recipient clarification: [§822(c)(2)](https://uscode.house.gov/us/usc/t21/s822/) and [§957(b)(1)(B)](https://uscode.house.gov/us/usc/t21/s957/) name carriers/warehousemen, including their employees acting in ordinary business/employment. Ultimate users appear in different provisions. Do not turn §1301.12(b)(1)'s cited-recipient language into a direct-to-patient distribution permission.

**U03 closure condition:** independently inspect the final author's exact draft implementing the regulatory and statutory distinctions above and matching any A01 change. Supported individual baseline claims do not make the incomplete objective PASS before that check. This review does not extend to the separate research-personnel exemption, research-approval process, or treatment-program operating objectives.

## U05 — visual source check and limits

The official [2022 DEA Pharmacist's Manual](https://www.deadiversion.usdoj.gov/GDP/%28DEA-DC-046R1%29%28EO-DEA154R1%29_Pharmacist%27s_Manual_DEA.pdf) was downloaded directly, rendered locally with Poppler, and printed pages 43 and 44 were visually inspected. Page 43 supports the existing edition-qualified description: two letters and seven digits, A as a historical practitioner prefix, B/F for practitioners, M for mid-level practitioners, and a usual rather than universal surname initial. Page 44 covers institutional-code verification and contains the old X-waiver discussion. The study page already labels that discussion superseded and does not teach it as current authority. The manual's format description is not an exhaustive current prefix catalogue or proof of valid prescribing authority. No new identifier, prefix list, or checksum formula is required.

The [current DEA manuals index](https://www.deadiversion.usdoj.gov/pubs/manuals/manuals.html) still links the revised-2022 pharmacist manual and says the manuals are being updated. The [current registration page](https://www.deadiversion.usdoj.gov/drugreg/registration.html) lists its validation toolset as restricted to registrants. Tool availability was verified, not an individual registration. [§1301.22(c)(5)–(6)](https://www.ecfr.gov/current/title-21/section-1301.22) independently supports checking the institution's assigned suffix and current practitioner-code list. DEA's [MOUD FAQ](https://www.deadiversion.usdoj.gov/faq/buprenorphine-faq.html) confirms removal of the X-waiver requirement and identifier, validating the page's historical-source qualification.

The visual check used the actual local images; web screenshot calls had produced only text placeholders and were not counted as visual evidence. PDF SHA-256: `3d5aa51972f0c7dd6d844e2e834534c23e05d6df198f80c4f465f7bfacce4ed4` (1,117,093 bytes). Printed p43 render SHA-256: `b68eb8f3651c8d92ba2259fb30997cede5a2c5f21e4c71e6badcb814e94389ba`. Printed p44: `1ac30242b43dfaf6bc9d2524e844023d01debd85b38a4a9d6323c1f669131897`.

**U05 closure:** PASS for the exact existing text identified above; the independent evidence gap is resolved without a substantive public correction. A later changed draft still needs a delta check.

## Source currency and exclusions

The eCFR displays for §§1301.12, 1301.13, 1301.22, and 1301.27 were current through December 7, 2026. The separately retrieved §1301.20 display showed December 3, 2026; the EMS final rule and April correction were also independently checked. OLRC §§822 and 957 contained laws in effect through Public Law 119-154 (December 2, 2026). The future telemedicine rules already identified elsewhere in Ch21 were not promoted into current authority or audited here. No state-by-state registration route, practitioner authorization, actual registrant credential, question-bank content, or guide release approval is established by this report.

Source identifiers and machine-readable input evidence are recorded in `f3-dea-source-review.json`. The reviewer only writes review artifacts; author changes and subsequent exact-draft review remain separate.
