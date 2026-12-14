# V11-01 재현 및 판정

기준 1783cd02f40e5b09fa896965d34dc6f78809cd32. 저장소 루트에서 Python 3.12+와 beautifulsoup4로 `python scripts/audit_v11.py --write` 실행 후 인수 없이 다시 실행하면 두 CSV를 검증한다. 원장과 은행은 읽기 전용이다. inventory.csv는 편집용이며 사이트에서 다운로드하지 않는다.

- path와 recordId로 원본을 찾는다. HTML의 tag@N은 스크립트의 선택자에서 1부터 센 문서 순번이다. anchor는 가장 가까운 기존 ID이며 빈칸은 별도 앵커가 없다는 뜻이다. sha256은 정렬한 JSON 객체 또는 추출한 문자열의 지문이다. 정식 감사 해시로 대체할 수 없다.
- requirement의 첫 candidates 값은 원장 ownerUnit이다. 다른 행은 노트, 세션, 기존 추적, 세트의 검토 후보이다. searchLeads는 키워드 검색 결과다. HOLD_OWNER_REVIEW는 소유자를 추정할 증거가 부족함을 뜻한다. UNINSPECTED는 내용 판정 대기다. 모든 행은 V11 채점 대상에서 기본 제외한다. 기존 공개 상태는 원본이 결정한다. sourceStatus가 비어 있어도 승인을 뜻하지 않는다.
- match는 stem 또는 질문, 규칙, 표제의 공백과 대소문자를 정규화한 지문이다. matchCount가 2 이상이면 대조한다. 같은 주제나 같은 문구가 같은 법적 판단을 보장하지 않는다. 예로 MA10-R-001585/001631 및 001588/001632는 기관 투여 시점의 중복 후보로 유지한다. family는 원본 family_id이며 빈칸은 미판정이다. 시나리오별 의미 중복 검토가 남았다.
- Main parent는 form/position@bankSignature와 기존 5문제 세트다. A–H 960개와 mixed 720개 슬롯을 원본 ID로 연결한다. Random 10은 별도 은행이 아니다. expansion의 parent는 기존 note_evidence 단원이다. canonical의 19개 delivery hold 원본 및 verified-law 선택 기록을 보존한다. Retake는 진단 60, labeling 10, advanced 290, mock 360을 별도 보관한다. Speed Run은 기존 500개 추적의 ID/세트/버전/정답을 확인했다. 282개는 기존 노트로 답할 수 있다는 저자 판정이고 139개는 설명 누락, 79개는 불충분하다. 580개는 검토 대기다.
- gaps.csv에서 noSpeedTrace는 현 추적에 연결되지 않은 원장 행 수다. 다른 은행의 출제 여부나 신규 문제 수로 해석할 수 없다. 60개 단원 모두 sourceStatus, 교육, 평가, 독립 검토, 배포를 구분한다. 원장 2378개는 실제 법적 요건 총량이 아니다. 과거 progress의 2276은 역사 기록이며 최신 remaining-work-packages와 실제 원장을 적용한다.

## 경로와 이력 보존

site/index.html과 assets/study-hub.js는 기존 5개 해시와 legacy 쿼리를 유지한다. V10 curriculum.json을 읽어 정적 목차를 생성하고 site/learn/ 아래 정적 HTML로 단원 앵커를 구분한다. 새 노트와 매핑은 docs/retake-v11/units/에 둔다. scripts/build_retake.py의 원본 JSON과 build_retake_v10_preview.mjs 및 build_retake_v10_c02_c03.mjs의 초안은 그대로 둔다. site/notes의 생성 파일은 build_ultimate_notes.py, build_exam_study.py, build_refresh.py의 산출물이다. practice_expansion의 네 은행은 publish_practice.py 소관이다.

| Storage key | 원본 계약 및 경계 |
|---|---|
| oddments.mpje.retake.v1 | app.js schema 1 read/notes/attempts, questionId + revision + selected + confidence + at, validateState로 복원 |
| oddments.mpje.retake.study.v1 | study-engine.mjs ma-retake-study-path schema 1, sessions/ratings, card@revision, clean/merge, 뉴욕 날짜 |
| oddments.mpje.retake.v3practice.v1 | advanced-engine.mjs ma-retake-v3-practice schema 1 records, ID@fingerprint |
| oddments.mpje.retake.diagnostic.v1 | diagnostic-engine.mjs ma-retake-baseline schema 1 packet/answers, clean/merge |
| oddments.mpje.retake.mock-{a,b,c}.v1 | mock-engine.mjs ma-retake-mock schema 1, packet fingerprint, 시작/종료/답안 별도 |
| oddments.mpje.speed-run.v1 | speed-run.js schema 1 sets/exams, set@revision. mastery.js는 다른 원본을 읽는다 |
| oddments.mpje.{ultimate-notes,exam-study,refresh}.v1 | notes.js, study.js, refresh-core.js별 독립 이력 |
| mpje-side-notes-ch30-{v1,random10-v1,question-progress-v1,mock-review-markers-v1} | study.js, random-quiz.js, progress.js와 review tools. 저장/오답 표시 분리 |
| mpje-side-notes-ch30-{mock120,form-c-mock120,form-d-mock120,form-e-mock120,form-f-mock120,form-g-mock120,form-h-mock120,mixed-mock120}-v1 | mock-120*.js, form/서명과 bank-revisions.js, mock-version-history.js 보존 |
| mpje-drug-lab-v1, mpje.draft33.practice.v1 | drug-memorization/lab.js와 draft-practice/app.js, 후자는 MPJE_DRAFT33_PRACTICE_BACKUP_V1 |
| ma-mpje-study-v2, ma-mpje-progress-v1, ma-mpje-progress-v2, ma-mpje-sessions-v2 | storage.js DB와 기존/대체 저장소, MA_MPJE_STUDY_DATA 내보내기 |

이전이나 일괄 복원은 하지 않는다. 각 엔진의 검증과 백업을 유지한다. 저장소 거부와 잘못된 버전은 미확인 상태다. 표는 키 인벤토리이며 전체 백업 왕복 검증은 남아 있다.

## 후속 검토

P1은 MA 원문 및 C01/C03, P2는 연방 및 C02/C04/C06, P3은 기술·제품·개인정보와 C05/C07/C08/C09, P4는 항목 매핑과 탐색, P5–P7은 각 세 장씩의 교재, P8은 독립 검토와 시험일 확정 및 배포다. 모두 진행 중이거나 미완료다. 203개 연방 표제, 105 CMR 150/700, BORIM, MLID, USP 원문 및 22개 출처 순방향 대조는 기존 HOLD를 유지한다. 섹션별 의미 검토, 미배정 항목, 과거 버전 및 동적 문제의 완전한 추적은 남아 있다. 우선 C04.04에 한정해 원문 대조 및 호환성 검사를 진행한다.

## 2026-12-14 운영 규정 후속 배치

[operations-review.txt](operations-review.txt)의 세트·집중 노트 해시와 수동 대조 키를 사용해 [operations.csv](operations.csv)를 생성한다. 기존 500개와 겹치지 않는 4세트 80개다. 기존 노트 평가는 해당 세트의 집중 노트와 연결된 inspection-quality, facility-lifecycle, cold-chain-equipment-master 본문 범위다. A 46, P 16, M 18이다. 누적 580개이며 첫 배치의 역사 수치는 유지한다. V10과 이번 추적을 합친 distinct requirement 연결은 396개다. 본문 보강 후의 독립 재풀이 결과로 소급해서 해석하지 않는다.

[247 CMR 9.00](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download) 9.13(1)(b), 9.19, 9.22, 9.23, [247 CMR 20.00](https://www.mass.gov/doc/247-cmr-20-reporting/download) 20.02, 20.05의 2024-12-06 게시본과 [Policy 2020-05](https://www.mass.gov/doc/2020-05-refrigerated-and-frozen-medication-storage-pdf/download) 2020-10-23 개정본 I–XV를 2026-12-14 대조했다. 출처별 정답 키 일치와 실제 시험일 적용 여부는 별개다. 9.19(13)–(14)는 정확한 V10 ID가 없어 새 번호를 임의로 부여하지 않았다. 9.23 임시관리 기간과 정책 2022-02의 경계, 통지 기한 충돌, 근무 공백, 비거주·기관 예외, 제상 승인, 최신 CDC 및 USP는 HOLD를 유지한다. 냉동고 범위 출처는 기존 집중 노트의 III.A 대신 III.B를 적용한다.

28개는 HOLD, 52개는 AUDIT_PENDING이다. C07.02/03/04에는 후자 중 48개만 무점수 예제로 연결했다. 나머지 4개의 주 소유자는 C09.03(회수), C01.06(고용), C07.09(폐기물·등록), C07.07(중상 보고)이다. [C07.json](units/C07.json) items는 ma247-9- 접두어 뒤 세트 식별자와 원본 순번이다. 세트 버전 및 각 문항 지문이 다르면 생성을 중단한다. 원래 읽음 표시와 동일한 방식으로 각 단원·버전별 읽음 상태를 구분하며 고정 시험과 Speed Run 점수를 쓰지 않는다. 단원별 기존 recall 카드는 study-engine.mjs를 그대로 사용한다. 원본의 약한 오답지와 답 위치 패턴은 독립 검토 전 개선 과제다.

## 2026-12-14 기존 은행·원문 대조 확장

[legacy-candidates.json](legacy-candidates.json)은 Chapter 30 기본 58개 분류, 기존 study guide 43개 섹션과 직접 소유자 검토가 필요한 규칙 70개의 단원 후보를 보관한다. [item-candidates.csv](item-candidates.csv)는 C–H 720개, master-tables 기준 규칙 60개, guide 연결이 부족한 canonical 40개와 초안 28개를 본문 지문과 연결한다. C–H는 주제 및 인용 위치 중심으로 분류했다. 실제 정답과 모든 선택지 검증, 의미 중복 판정 및 최종 소유권은 미완료다.

- MA 원규칙 528개, 기존 학습 가이드 43개와 표·연습·회상 등 4879개 부분을 분리했다. 생성본 397문항의 모든 원본 필드와 allowlist ID 집합, 19개 제공 보류 해시가 일치한다. 439개 canonical 문항과 11개 Main 과거 스냅샷은 별도로 유지한다. MA-Q-0380은 제공 보류를 해제하지 않았다. 판단 맥락이 빠졌다는 검토 사유를 반영하여 C04.04에 실제 용기의 두 누락 필드를 찾는 별도 무점수 예제를 넣었다.
- Chapter 28의 1080개는 원본 270, supplemental 270, moderate 270, hard 270이다. 원본 HTML의 summary 행과 별개로 details 전체를 연결했다. 동적 ID가 없는 경우 slug/level/index는 위치 표시에만 쓴다. Speed Run 1080과 서로 다른 은행이다.
- original 33개 주제, 41개 session의 후보를 Learn에서 관련 자료로 제공한다. 60개 모두 하나 이상의 실제 경로가 있다는 의미이고 60개 교재가 완성되었다는 뜻은 아니다. Part D 및 MassHealth 관련 MA-DRAFT33-005/007/018/029/033은 현 TOC의 교육 범위와 법적 시점 결정을 기다린다.
- 재현 환경은 Python 3.14, beautifulsoup4 4.14.3, Playwright Chromium, Node 24다. scripts/verify_v11.py는 60개 단원의 연결 대상, 내부 앵커, C04 채점·예제의 HOLD 차단과 브라우저 동작을 점검한다.

### CQI and waiver review · 2026-12-14

Author comparison of ma247-14-a and ma247-15-a used the Board's [waiver regulation](https://www.mass.gov/doc/247-cmr-14-petition-for-waiver/download), [CQI regulation](https://www.mass.gov/doc/247-cmr-15-continuous-quality-improvement-program/download), [reporting regulation](https://www.mass.gov/doc/247-cmr-20-reporting/download), [definitions policy](https://www.mass.gov/doc/2025-02-definitions-pdf/download) and [Board instructions](https://www.mass.gov/lists/verifications-renovations-and-other-information). The last two waiver guidance decisions (18 and 19) remain HOLD pending precise authority mapping. Of these 40 items, legacy notes supported 24 fully, 8 partially and 8 insufficiently. The readers demonstrate reasoning without adding a scored revision. January applicability and independent review remain open.

### Pending evidence and C05.05 · 2026-12-14

[Pending items](pending.csv) preserves every question hash and revision outside the 620 complete author traces. The deterministic audit reports 361 common URL and numbered section leads, 62 URL-only leads and 37 without the same URL. The match ignores URL fragments. A section match cannot establish the controlling paragraph, exception, operative date, correct answer or owner. [Source snapshot](source-access.csv) records downloaded hashes and access separately for 38 source keys. Refresh with python scripts/v11_evidence.py (PyMuPDF, bs4, IANA time zone data). HTML can change on each request.

The [Massachusetts law library](https://www.mass.gov/regulations/243-CMR-200-licensing-and-the-practice-of-medicine) currently links the [54-page PDF](https://www.mass.gov/doc/243-cmr-2-licensing-and-the-practice-of-medicine-0/download) (Register 1545, April 11, 2025). Pages 45–46 support a scoped author check despite the earlier unavailable Board DOCX. Compare the consent handoff with [247 CMR 16.03(5)(d)](https://www.mass.gov/doc/247-cmr-16-collaborative-drug-therapy-management/download).

| Question | Proposed key | 243 CMR | Limitation |
|---|---|---|---|
| ma247-16-b-07 | ABD | 2.12(1) Referral | Financial distractor is implausible |
| ma247-16-c-17 | D | 2.12(3)(a)–(b) | Replace implausible distractors before scored use |
| ma247-16-c-18 | ABD | 2.12(3)(d) | Distinguish restricted registration from administrative changes |
| ma247-16-c-19 | A | 2.12(4)(e)4 | Key paraphrases meaning. Teach the actual required sentence |

These four worked examples have pinned hashes in units/C05.05.json. They stay in the pending queue until legacy note sufficiency, ledger mapping and full item review are resolved. No previous HOLD lifted.

### C05.05 expanded · 2026-12-14

Compared all choices and keys of ma247-16-a/b/c (60) against the [pharmacy rule, pp. 1–4](https://www.mass.gov/doc/247-cmr-16-collaborative-drug-therapy-management/download), [statute, §24B½(a)–(e)](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section24B%201~2), [physician rule, pp. 44–48](https://www.mass.gov/doc/243-cmr-2-licensing-and-the-practice-of-medicine-0/download), [equivalency advisory II–III](https://www.mass.gov/doc/educational-equivalency-for-collaborative-drug-therapy-management-cdtm-agreements/download) and [CE policy IV](https://www.mass.gov/doc/2021-04-continuing-education-ce-requirements-pdf/download). These are author comparisons only. A proposed key retained for a HOLD is historical evidence. The advisory and CE policy are guidance. The focused set notes alone supported 18 decisions, partially supported 29 and lacked 13. Four previously published examples now fall inside the 60. Two physician questions have direct sources but lack V10 rule IDs. Keep these gaps visible in operations.csv.

[Scoped findings](hold-review.json) bind the reviewed V10 hashes for 903 and 908. All three controlling texts agree on the approval paths, on-site supervision, community prescribing schedule boundary and prescription communication duties within the stated scopes. Preserve 363 historical holds. At author scope 361 remain. No formal or independent status change. Keep 900 pending training and MassHealth review, 906 pending the statute's singular extension versus regulatory repetition, and 907 pending dosage initiation/discontinuation versus modification. The grandfather clause is taught only as a comparison of the pharmacy rule. Advisory-only examples are withheld. The three additional unscored changes of fact test notifying multiple supervisors, a deficient nonrenewal letter and urgent transmission procedures. Retain distractor and independent review before any promotion.

### C04.01 and C04.02 · 2026-12-14

Reconciled dispensing.html, RT-DISP, RT-PATH and RT-DOC recall, the 9.04 trace (06,16,17,20) and the public authorities linked in [refills](units/C04.01.json) and [partial dispensing](units/C04.02.json). Four new unscored cases change time versus count, exhausted authorization, shortage timing and the shared-database fact. Preserve individual quantity and record duties, distinguish original from partial and separate state presentation from actual filling. Mixed pilot remains available for the existing C04.01 boundary check.

Verified [247 CMR 9.04](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download) pp. 3–4, [105 CMR 721.055](https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download) p. 4, [§18(d¾)](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section18), [§23](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section23) and 21 CFR §§1306.12, .13, .22, .23 (2026-12-10 XML hashes in scripts/verify_v11_sources.py). Scoped author findings for 1297 and 1530 are restricted to the specified pathways in hold-review.json. The [continuity policy](https://www.mass.gov/doc/2023-04-continuity-of-care-pdf/download) and regulation differ. No definitive continuity quantity, long-term care clock or insurance adjudication. No independent acceptance.

The common navigation regression in run 49353591140 affected the three V10 readers. Restored both assets in the V10 and V11 generators. Windows lacks fcntl required at collection by test_refresh.py. Ran its original AssetParser and test_all_static_html_pages_load_global_dock_once independently over all 160 HTML files. Full Linux refresh suite remains a CI check.

### C04.03 · 2026-12-14

Compared [247 CMR 9.14](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [Board Policy 2023-10 I–III](https://www.mass.gov/doc/2023-10-unfilled-prescriptions-pdf/download), [21 CFR 1306.08(e)–(i)](https://www.ecfr.gov/current/title-21/section-1306.08) and [1306.25](https://www.ecfr.gov/current/title-21/section-1306.25) with dispensing.html, RT-PATH-14–18, RT-DISP-05–08 and previously traced 9.13/14-a and 9.14-b. Original unfilled prescriptions and refill information follow distinct pathways. Findings 970 and 1041 apply to the exact scope recorded, including state authority, roles, original format and limits. Technician scope and online pharmacy eligibility excluded. 31 reused examples and two original cases. Prior traces not counted again.

Run 49370221044 deployed 9e2caac. Public responses matched all 13 tracked payloads. Initial browser check clicked Reveal before the card loaded. Waiting for question text confirmed all eight routes and mixed quiz. New generators disable the controls while loading. verify_v11.py reproduces the delay and checks recovery. The new Pages check compares the deployed commit and visits each reader.

### C04.08 · 2026-12-14

Checked [247 CMR 9.02, 9.04, 9.09 and 9.10](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [Board Policy 2022-07](https://www.mass.gov/doc/2022-07-automated-pharmacy-systems-pdf/download) and [Circular DHCQ 18-6-679](https://www.mass.gov/doc/controlled-substances-in-schedule-ii-v-approved-for-inclusion-in-long-term-care-facilities-emergency-kits/download). The 2024 regulation requires consultation throughout dispensing hours despite the 2023 policy's usual-hours language. Scoped finding 961 assumes no waiver. Keep the recipient reporting question pending federal and state checks. The last circular page visibly includes 50 beds in the lowest tier despite the missing equals stroke in extracted text. No present-day stock limit is released before 105 CMR 150 review.

The focused 9.09/10 notes support 6 items, partially support 5 and miss 9. Seven items remain held. Only 11 patient-facing APS items plus five previously traced delivery items are reused here. Two new cases cover unclaimed medication and late consultation.

### C04.05–06 and delivery additions · 2026-12-14

Compared original dispensing, packaging and product selection guides and their RT-PACK, RT-SAFE, RT-DOC and RT-SELECT cards with [247 CMR 9.05, .07 and .08](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [Policy 2023-01 revised January 9, 2025](https://www.mass.gov/doc/2023-01-compliance-packaging-and-reusable-dose-planners-pdf/download), [§12D](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section12D), [§12EE](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section12EE), [16 CFR 1700.14](https://www.ecfr.gov/current/title-16/section-1700.14) and [1700.15](https://www.ecfr.gov/current/title-16/section-1700.15). The §12EE paragraphs have direct statute citations, no matched V10 rule IDs and no scored use. Product-specific equivalence, detailed USP rules and child-resistant waiver scope remain open.

The 9.08(3)(b) scheduling exclusion is attributed to the regulation. Do not infer repeal from policy omission. RT-PACK-05 remains reference-only. Excluded the two related comparison questions. Reused 27 pack, 16 product selection and 3 mail examples at original revisions. Four new cases cover form and strength, earliest expiry, purchaser acceptance and manufacturer-unspecified orders.

### C07.05 · 2026-12-14

Compared 9.11/12 focused notes and RT-SYSTEM-07 with [247 CMR 9.04(1), 9.11 and 9.12](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [2019-02 HTML](https://www.mass.gov/policy-statement/automated-dispensing-device-use), [January 2025 PDF](https://www.mass.gov/doc/2019-02-automated-dispensing-device-use-pdf/download) and [2023-08](https://www.mass.gov/doc/2023-08-pharmacy-technician-stocking-of-automated-dispensing-devices-pdf/download). The controlling scope of finding 964 is preparation versus final validation. No facility override inferred.

Withdraw from V11 reuse ma247-9-11-12-07 (old unconditional approval premise conflicts with item 2 of revised policy) and -14 (option D omits the applicability condition in item 12). Original banks and history remain untouched. Legacy focused note sufficiency for 20 items was 1 answerable, 9 partial and 10 missing. Nine held and ten reused. New cases on recall scope and offsite records are unscored.

### C07.01, C07.09 and C08.07 · 2026-12-14

Checked [247 CMR 6.09](https://www.mass.gov/doc/247-cmr-6-licensure-of-pharmacies/download), [9.20 and 9.24–25](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [Chapter 20](https://www.mass.gov/doc/247-cmr-20-reporting/download) and the [December 3 policy](https://www.mass.gov/doc/2026-04-non-resident-pharmacy-inspection-requirements/download), including visual inspection of the column boundaries on pages 2–3 and text through page 4. Findings 823 and 926 concern only a nonresident PIC. Keep the resident MOR clock conflict open. Finding 1021 separates the triggering event and actor for each pharmacy type.

Compared [§39D(e)](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section39D), [Policy 2024-04](https://www.mass.gov/doc/2024-04-defective-drug-preparations-pdf/download) and [October reporting overview](https://www.mass.gov/doc/reporting-requirement-overview-pdf/download) for 929, 1062, 1336 and 1069. These four IDs overlap. Do not count them as four distinct filing obligations. Also consulted the current [loss policy](https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download), [environmental policy](https://www.mass.gov/doc/2026-03-action-level-environmental-monitoring-results/download), [PMP guidance](https://www.mass.gov/info-details/pharmacy-reporting-and-data-submission), [definitions](https://www.mass.gov/doc/2025-02-definitions-pdf/download) and [disclosure form](https://www.mass.gov/doc/mandatory-disclosure-form-1/download) for the remaining author comparisons. Agency clocks, exceptions and outstanding USP overlaps remain excluded from scored use.

Of 60 focused note decisions, 21 answerable, 11 partial, 28 missing. Ten held. 36 unscored examples integrated, plus six free-standing original cases. See operations.csv for item details.

### C06.01 · 2026-12-14

Compared [247 CMR 11.01–13](https://www.mass.gov/doc/247-cmr-11-registration-under-the-controlled-substances-act-mgl-c94c/download), [c.94C §12](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section12), RT-REG and RT-V9-MCSR. The focused notes supported 19 decisions fully and 7 partially. Fourteen were missing. Seven held, including wholesale and change issues. The §11.13 procedure in (3)(a)–(c) supports 696 for the necessity hearing only. See operations.csv for direct paragraph references where V10 links the broader ground only. Two unscored cases distinguish sites and the perishable exception.

### C08.08 · 2026-12-14
Compared both Chapter 21 packets with [247 CMR 21](https://www.mass.gov/doc/247-cmr-21-registration-of-outsourcing-facilities/download), [§36E](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section36E), [application](https://www.mass.gov/how-to/apply-for-an-outsourcing-registration) and [FDA list notes](https://www.fda.gov/drugs/human-drug-compounding/registered-outsourcing-facilities). Legacy notes alone cover 18 decisions, partially cover eight and miss 14. Excluded six holds and two cross-section items. The nonresident MCSR discrepancy and incoming owner timing remain unresolved. Reused 32 examples and added two unscored cases on inspection reporting and transfer timing. No independent or exam-date clearance.

### C08.05 · 2026-12-14
Checked [247 CMR 13](https://www.mass.gov/doc/247-cmr-13-registration-requirements-and-minimal-professional-standards-for-nuclear-pharmacies/download) against both Chapter 13 sets and RT-NUC-01 through 07. Focused notes alone answer 13, partially answer five and miss 22. Kept equipment, bulk, ambiguous duplicate numbering and four unmapped items out of 29 reused examples. Added two original cases. Fixed duplicate order anchor found by static QA and reran browser tests. No USP, independent or exam-date clearance.

### Speed Run reconciliation · 2026-12-14
The remaining 180 focused-note comparisons (2-b, 6-a through 6-e, 7-a/b, 9-s1-review) add 65 answerable, 32 partial and 83 missing. These are note sufficiency and key traces, not a new legal opinion. All Chapter 7 questions stay held pending authority reconciliation. An empty pending.csv retains its header.

Across all 54 packets, 513 answers can be derived from reviewed legacy notes (including eight combined), 209 are partial and 358 lack needed detail. Of 580 V11 operations comparisons, 204 have a mapping or legal hold and 376 await audit. The original 500 retain their V10 dispositions. A mapped ID alone does not authorize reuse. Distinct IDs linked to items (696) are not a measure of textbook completeness.

### C05.01 / C05.02 · 2026-12-14
Checked [§21A](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section21A) with [247 CMR 9.16–9.18](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download). Paired 43 V10 scoped examples with profile, DUR and counseling sections. Omitted checklist comparison and cross-topic assessment. Four unscored drafts. Clinical program addenda and inspections remain open. Corrected the RT-CARE-09 revision in the new map before validation.

The unscored workshop reads existing Learn articles on demand. Flags use oddments.mpje.learn.flag.<articleId>@<readerRevision> on this device only, outside scored histories and backups. Shuffling samples available units without replacement within each pass. The round stops at the available item count. No inference of question mastery or mock readiness.

### C06.03 / C09.05 · 2026-12-14
Revisited Chapter 7 after the initial all-HOLD pass. Scoped ordinary Massachusetts prior license and site count only against c.112 §§35–36C, 247 CMR 2 and 7, 21 USC §§353(e) and 360eee-4, DCP 23-04-117 and FDA reporting guidance. §35 is repealed. Linked 7-a-20 to §36B's business license wording only. Remaining Chapter 7 cases held, including MCSR and technical requirements. Now 200 V11 item holds and 380 pending audit, 697 distinct linked IDs. For C09.05 verified c.94C §§21B, 27, 27A and Board syringe advisory. Four reused and five authored examples across the pair. See unit sources and hold-review.json for exact links. No independent clearance.

### C01.01–07 · 2026-12-14
Read [c.13 §22](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter13/Section22) and §23, 247 CMR 3, 4, 8 and 10, policies 2021-04 and 2026-02 for the selected passages. Source URLs are in each unit. Separate statutory seats, licensure and CE clocks, internship credit, technician qualification, staffing and interim hearings. The shared trainee section in the earlier draft remains linked from three units. Ordinary staffing findings apply only to the matching three- and four-person combinations. The vaccination exception and intern eligibility conflict remain open. Fourteen original unscored cases and no new scored items.

### C02 / C03 · 2026-12-14
Four classification units and five prescribing units. Each includes links to the earlier draft and separately scoped primary authorities. Reviewed the 2026-12-10 eCFR XML for listed federal examples. HTML requests can encounter Federal Register access checks. The logbook finding is limited to §1314.30(a) and 21 USC §830(e). Retail quantity, §1314.45 privacy, state exceptions and drug-specific exemptions remain outside the assessment. The §1314.45 endpoint returned HTTP 429. Compare MGL c.94C §20(c), 105 CMR 721.060(B)(4) and .070(B), 21 CFR 1306.11(d)(4) before using any follow-up interval. Older §20 paragraph letters are stale. No single deadline is taught. No scored promotion.

Twelve new prompts use RT-V11 IDs with content- and citation-specific revisions and the existing Retake study rating and backup contract. Existing card data are untouched. Browser checks include a new-card rating, reload and due selection.

### Complete the C06 preview sequence with six federal and state lessons · 2026-12-14
Used the Dec 10 eCFR versions of §§1305.12–13, 1304.11, 1301.75–76 and 1317.30, .40 and .75. Added exact XML digests. Matched §1305.12(e) against the amendment effective March 20 (changes (d)). Remaining state duties are explicitly separate. Checked MGL c.94C §24A and corrected the C03.05 locator to include subsection (c). All eight C06 previews remain partial.

### Teach institutional oversight and specialty inspection decisions · 2026-12-14
Checked MGL c.112 §§39D and 39F–J, 21 USC §353a, Board policies 2026-03 and 2026-04. Inspected the initial and renewal columns on pp. 2–3 visually. C08.04 tests only the state nonresident inspection scope (770–773). The January 2026 FAQ disclaims authoritative interpretation. All four underlying hazardous drug technical holds remain. C08.02–04 are Massachusetts orientation only. No technical USP signoff.

### Introduce vaccination, prescribing, overdose, drug quality, tracing, recall and privacy previews · 2026-12-14
C05.03/.04/.06 and C09.01–04. Checked policy 2023-02 III–IV, c.94C §§19B,19F, 21 USC §§351,352,360eee and eCFR 7.3/164.522 linked in the lessons. No inference on repeat interval, age scope, DSCSA exemptions or state override. 60 partial previews, 14 new unscored cases. Local Chromium, build, audit, hub and 33 eCFR section comparisons passed. Public 8477b58 confirmed 25 payloads plus six assets and Chromium routes.

### Existing units and coverage evidence · 2026-12-14
C04.07 and the five grouped C07 units now have twelve additional original cases. Compared the case decisions against the Massachusetts Board texts for 247 CMR 9.01(7), 9.13, 9.19(2),(5),(21),(22), 9.23, 14.01(2),(5), and 15.03(2)–(3). Manager transition clocks remain excluded. The other two early readers have original cases in their own files. Browser QA covers 538 worked examples plus the three C04.04 drafts, separate from the existing eight scored items.

Run `py -X utf8 scripts/audit_v11.py` at the root to verify the CSV exports. Use `--write` to regenerate after author edits. The new files describe only explicit references.
- [Lesson sections](lesson-map.csv) includes citation, exact anchor, content fingerprint, recall IDs and eight mapping gaps.
- [Original drafts](original-cases.csv) binds each draft to its note and source-ledger hashes. All are excluded from scoring and mock assembly. Two rely on scoped findings only, with the scope in the row.
- [Rule matrix](rule-matrix.csv) distinguishes missing note links from missing Speed Run and new case links. Speed Run references include held questions. Check all other banks and question families before declaring a true assessment gap. A link never certifies answerability or coverage. The master census remains unchanged.

### Distinguish vaccination reporting, data objections and adverse event review · 2026-12-14
Inspected the live [Policy 2023-02](https://www.mass.gov/doc/2023-02-vaccine-administration-pdf/download) PDF images pp.1,4,5 and extracted text. All show 9/4/25 revision. File SHA-256 d83dcc991cadf45b4d4c844d1e3bf6b483842bb5178114f4ccfd8213de862333. Matched [§24M](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter111/Section24m), [105 CMR 222](https://www.mass.gov/doc/105-cmr-222-massachusetts-immunization-information-system/download), [CDC instructions](https://www.cdc.gov/vaccines/hcp/vis/about/required-use-instructions.pdf) and [VAERS table](https://vaers.hhs.gov/resources/VAERS_Table_of_Reportable_Events_Following_Vaccination.pdf). Scoped author findings cover 1445,1446,1458,1460,1463,1464,1466. No resolution of cross-path age, travel, USP, product or 700.004 matters. Eight new recall prompts and four unscored cases. The counts for scoped original cases in the earlier snapshot are historical.

### Check both published practice entries and remove ambiguous draft shortcut label · 2026-12-14
Exam-study CI 49375049939 assumed one global link. The raw-site integration workflow explicitly requires two. Both home and archive on the public 8477b58 site showed one visible link per tab, loaded MA-RW-0001 with PUBLISHED_PRACTICE, and showed no gate. The publication suite now exercises both paths, while local raw-site draft checks remain unchanged. V11 browser, hub and rebuild passed. Windows CRLF checkout fails archived SHA as expected. Full Linux edition regression must pass separately. DCP 26-08-125 (Aug 25, 2026) supersedes 25-04-124. Its lack-of-visit statement concerns issuance with refills. Reconcile subsequent prescribing and the current 700.004 text before resolving 1213 or 1228. See [DPH](https://www.mass.gov/doc/pharmacist-prescribing-of-certain-medications/download).

### Revise eight near-neighbor cases and preserve unscored draft history · 2026-12-14
[Draft comparisons](draft-neighbors.csv) identify the nearest stem per collection by Jaccard similarity of lowercased alphanumeric token sets, retaining the first tie in inventory order. Compared each of 127 drafts against 6,672 earlier records and its 126 peers. The 0.40 review threshold was exploratory. Reviewed 11 initial pairs. Changed eight related prompts to require application, contrast, missing evidence or chronology. [Prior drafts](case-history.json) keep full old versions and neighbor hashes. Kept the carrier contrast (different contracting party) and refill-data omission (different transfer decision). No conclusion of semantic independence. No new item count from revision. Local rebuild, anchor checks and Chromium passed.

### Federal transition dates · 2026-12-14
Run `py -X utf8 scripts/verify_v11_transition.py` to compare [published text](https://www.govinfo.gov/content/pkg/FR-2026-12-02/html/2026-24421.htm) to the [DEA timetable](https://www.deadiversion.usdoj.gov/telemedicine.html). Both list Jan 1, 2028 for the chart storage, pharmacy reporting and prescription format provisions and Jan 1, 2032 for registrant reporting. Scoped findings 1441–44 concern compliance dates only. The published transition and application cutoffs in §§1307.42–43 point to August 15, 2027 while DEA's table shows 2028. Keep 1433–40 out of date-dependent teaching and scoring. Check intervening corrections, effective regulations, state law and the actual exam date. No release eligibility changes.

### Reader delivery audit · 2026-12-14
[Delivery](delivery.csv) joins source IDs and revisions to actual generated anchors, including all 1,080 Speed Run items, 720 Retake questions, 600 original recall cards, 127 unscored cases and 58 added prompts. The checker reads rendered HTML and rejects missing or duplicate draft placements, mismatched revisions, unbound anchors, reference-only legacy cards and held V11 operations in the reader. Original note dispositions describe older materials only. Of 418 reused examples, 113 had missing detail and 91 partial detail in the original notes. Their current anchors need a new blind answerability check. The other 662 Speed Run questions remain outside the integrated reader. No existing collection is removed.
