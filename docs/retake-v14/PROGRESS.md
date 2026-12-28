# V14 진행 기록

마지막 갱신: 2026-12-28. 첫 판은 배포되어 있다(`978ce0c1`, `4597bac1`, `a3ab67b6`). 두 번째 손질은 `e68ba67a`로 배포했다. 세 번째 손질의 배포 여부는 `git log`로 확인한다.

## 구조
- 쉬운 영어 노트: `notes/<unit>.json` (60개 단원, 740개 섹션). 원문은 `docs/retake-v11/units/`이며 수정하지 않는다.
- 새 사례: `cases/<unit>.json`. 한 규칙에 사실 하나가 다른 두 문항.
- 기존 문항 판정: `item-review/<unit>.json` (KEEP, REVISE와 새 문안, LEARN_ONLY, REPLACE). 원본 문항은 그대로 둔다.
- 기존 문항 1,034개 판정표: `item-review.csv` (엑셀에서 열 수 있음)
- 원문 대조와 고친 문항 풀이 기록: `final-check/<unit>.json` (기준은 `FINAL_CHECK.md`)
- 정답을 가리고 푼 기록과 지적: `case-check/<unit>.json`
- 법률상 불명확한 점: `SOURCE_QUESTIONS.md`. 여기서 해결하지 않는다.
- 작성 기준: `AUTHORING.md`, 검토 기준: `ITEM_REVIEW.md`
- 생성: `python scripts/build_v11.py --write`, 형식 검사: `python scripts/v14_study.py`
- 화면: `site/assets/study.mjs`(연습, 진도, 백업), `study-core.mjs`(출제 규칙), `study.css`, `unit.mjs`(가리고 외우기)
- 검사: `node scripts/test_study_core.mjs`, `python scripts/verify_study_flow.py`

## 상태
- [x] 독립 평가 (`EVALUATION.md`)
- [x] 노트 740개 섹션 작성, 작성자가 아닌 검토자가 740개 모두 원문과 대조, 지적 75건 반영
- [x] 새 사례 486개 작성. 1차로 484개를 다른 검토자가 정답 없이 풀었고, 문구를 고친 뒤 150개는 다시 풀었다
- [x] 기존 문항 1,034개 판정: KEEP 10, REVISE 385, LEARN_ONLY 377, REPLACE 262 (세 번째 손질 뒤)
- [x] 고쳐 쓴 354문항을 다른 검토자가 정답 없이 풀기
- [x] 홈, Learn, Practice, Review 화면
- [x] C05.03 읽기 화면 재검토: 14문항 모두 KEEP
- [x] C06.03 읽기 화면 재검토: 50문항 모두 KEEP. 앞서 `V11-APPLY-C0603-CDTM-SUPPLY`의 지문이 잘못됐다고 적은 것은 틀렸다. 검토자에게 옛 초안 지문을 준 것이 원인이고, 화면의 지문은 처음부터 약을 밝히고 있었다. 화면 지문을 그대로 준 뒤 새 독자가 전부 다시 읽었다. 이전 기록은 `final-check/reader-1-C06.03.json`, `reader-2-C06.03.json`, `reader-2-C05.03.json`에 있다

## 두 번째 손질 (2026-12-28, e68ba67a)
- 틀린 규칙 4건을 고쳤다: C04.01#earliest(30일의 시작일), C07.05#shared-work(원격 최종 확인), C08.01의 캡슐 예, C03.04#record(긴급 Schedule II 전화). 내용은 `SOURCE_QUESTIONS.md`에 있다.
- Side Notes 30쪽과 비교해 빠진 규칙 56개를 40개 섹션의 "Also know"에 넣었다. 노트 파일의 `more` 필드이며 항목마다 공식 링크가 있다. 고정 원문이 틀린 곳은 `correction` 필드로 표시한다.
- 새 사례 18개(모두 504개). 문항 약 160개를 고쳐 답의 치우침을 줄였다. Yes/No 답은 No 134, Yes 33에서 47 대 47이 되었다.
- 새로 쓰거나 고친 178문항을 작성자가 아닌 검토자 3명이 정답 없이 풀었고 모두 일치했다(`final-check/blind-solve-20261228.json`).

## 세 번째 손질 (2026-12-28)
- 새 주제 55개를 노트 파일의 `extra`에 넣었다. 조제 날짜와 청정실 숫자, 신고 의무, 연방 최신 변경(7-OH, 원격의료, 의료용 마리화나), 의사의 본인·가족 처방 등이다. 노트 740개에 더한 것이라 단원 페이지의 고정 원문은 그대로다.
- 사례는 모두 1,008개다. 연습에 나오는 기존 문항 899개를 출제자 기준으로 다시 검토했다. 정답 오류는 0개, 결함 50개는 모두 다시 썼다.
- HOLD 88개를 다시 찾아 `hold-review.json`에 적었고 홈 목록과 관련 노트의 "Checked again"에 보인다. 검토자 2명이 원문과 대조한 기록은 `final-check/source-check-round3-20261228.json`에 있다.
- 틀렸거나 부족했던 규칙을 고쳤다: 종이 처방전 보관(MA는 II, III-V, VI를 따로), 선박 재고, PREP Act의 독감·COVID 백신, 전화 처방 기록, 조제 장비의 매일 교정, 503B 업체 등. 전체 목록은 `git diff`에 있다.
- 새로 쓰거나 고친 문항을 모두 정답 없이 풀게 했다(`final-check/blind-solve-round3-20261228.json`). 어긋난 2건은 노트에 규칙이 빠진 것이 원인이어서 노트를 채웠다.
- C06.03의 첫 새 독자는 `V11-WHOLE-2`를 REVISE로 보았다(`final-check/reader-3-C06.03.json`). 법 원문 §36C가 문항과 같으므로 문항은 두고 노트에 그 문장을 넣은 뒤, 다른 새 독자가 전체를 다시 읽었다.

## 네 번째 손질 (2026-12-28)
- 노트 795개를 두 번 전수 대조했다. 1차 뒤 표본 100개에서 틀린 규칙 1개, 조건 누락 9개가 나와 나머지 696개를 다시 점검했다. 2차에서 틀린 규칙 1개, 조건 누락 99개를 찾아 고쳤다. 새 검토자의 새 표본 100개는 틀린 규칙 0개, 조건 누락 7개였고 이것도 고쳤다. 점수(2점 만점)는 법률 1.93, 쉬움 1.85, 시험 적합 1.82이다. 기록: `final-check/note-grading-round4-20261228.json`
- 새 주제 URAMP(C01.07)를 넣어 추가 주제는 56개, 영역 1 사례 188개를 더해 사례는 1,196개다. 예전 약사 재활 프로그램(24H) 사례는 URAMP로 바꿨다.
- 오래된 단답, 사례, 카드 2,302개를 모두 판정했다. 답이 틀린 2개, 옛 제도 2개, 불명확 31개, 지엽 75개는 `old-items.json`에 있고 화면에 고친 답이나 표시가 나온다. 원본은 그대로다.
- 이전 `blind-solve*` 기록은 푸는 쪽에 노트 요약을 함께 주었으므로 완전히 가린 풀이가 아니었다. 이번에는 문항만 주었다. 968개를 풀어 어긋난 3개는 원문 확인 결과 정답표가 맞았다. 별도로 노트와 문항을 비교해 정답이 틀린 V14-C0401-15, V14-C0806-04를 고쳤다. 기록: `final-check/blind-solve-round4-20261228.json`

### 이어서 할 일
1. `final-check/blind-solve-round4-20261228.json`의 `still_to_solve` 616개를 노트 없이 푼다.
2. `pending-notes.json`의 C05.03, C06.03 새 노트를 `notes/`에 넣고 빌드한 뒤, 새 독자가 두 화면을 읽는다. 그 전에는 공개된 이전 노트를 유지한다. 두 단원의 사례 문항은 이미 고쳤다.
3. 원문을 열지 못한 점(`not_checked`)을 확인한다: 247 CMR 14.00, 243 CMR 2.12, BORIM 15-05, 2026년 접수 체크리스트 등.

## 남은 일
- 독립 법률 승인은 없다. 새 노트와 문항은 모두 Study Preview다. 검토자는 모두 AI이며, 온라인 법령이 아니라 저장소 안의 원문과 대조했다.
- `SOURCE_QUESTIONS.md`의 불명확한 점을 공식 자료로 확인한다.
- 기존 88개 HOLD의 등록부와 상태는 그대로다. AI가 다시 찾은 답은 `hold-review.json`에 따로 있다(답 있음 23, 일부 61, 답 없음 4). 법률 승인이 아니다.
- 문항 수는 영역 4가 많지만, 섞어 풀기는 NABP 영역 비율로 뽑는다.
- USP 전문, 105 CMR 700의 최종 개정문, 상업용 문제집은 열지 못했다.

## 다음 세션
노트나 사례를 고치면 `python scripts/v14_study.py <unit>` 다음에 `python scripts/build_v11.py --write`를 실행한다.
C05.03이나 C06.03의 화면이 바뀌면 새 독자가 다시 읽어야 `check_v11_reader_scope.py`가 통과한다. 표를 손으로 고치지 않는다.
