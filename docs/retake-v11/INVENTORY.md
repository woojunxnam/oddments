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
