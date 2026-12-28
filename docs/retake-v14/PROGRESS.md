# V14 진행 기록

마지막 갱신: 2026-12-28. 첫 판은 배포되어 있다(`978ce0c1`, `4597bac1`, `a3ab67b6`). 아래 "두 번째 손질"은 아직 커밋도 배포도 하지 않았다.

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
- [x] 기존 문항 1,034개 판정: KEEP 41, REVISE 354, LEARN_ONLY 377, REPLACE 262
- [x] 고쳐 쓴 354문항을 다른 검토자가 정답 없이 풀기
- [x] 홈, Learn, Practice, Review 화면
- [x] C05.03 읽기 화면 재검토: 14문항 모두 KEEP
- [x] C06.03 읽기 화면 재검토: 50문항 모두 KEEP. 앞서 `V11-APPLY-C0603-CDTM-SUPPLY`의 지문이 잘못됐다고 적은 것은 틀렸다. 검토자에게 옛 초안 지문을 준 것이 원인이고, 화면의 지문은 처음부터 약을 밝히고 있었다. 화면 지문을 그대로 준 뒤 새 독자가 전부 다시 읽었다. 이전 기록은 `final-check/reader-1-C06.03.json`, `reader-2-C06.03.json`, `reader-2-C05.03.json`에 있다

## 두 번째 손질 (2026-12-28, 배포 전)
- 틀린 규칙 4건을 고쳤다: C04.01#earliest(30일의 시작일), C07.05#shared-work(원격 최종 확인), C08.01의 캡슐 예, C03.04#record(긴급 Schedule II 전화). 내용은 `SOURCE_QUESTIONS.md`에 있다.
- Side Notes 30쪽과 비교해 빠진 규칙 56개를 40개 섹션의 "Also know"에 넣었다. 노트 파일의 `more` 필드이며 항목마다 공식 링크가 있다. 고정 원문이 틀린 곳은 `correction` 필드로 표시한다.
- 새 사례 18개(모두 504개). 문항 약 160개를 고쳐 답의 치우침을 줄였다. Yes/No 답은 No 134, Yes 33에서 47 대 47이 되었다.
- 새로 쓰거나 고친 178문항을 작성자가 아닌 검토자 3명이 정답 없이 풀었고 모두 일치했다(`final-check/blind-solve-20261228.json`).

## 남은 일
- 독립 법률 승인은 없다. 새 노트와 문항은 모두 Study Preview다. 검토자는 모두 AI이며, 온라인 법령이 아니라 저장소 안의 원문과 대조했다.
- `SOURCE_QUESTIONS.md`의 불명확한 점을 공식 자료로 확인한다.
- 단원 페이지의 기존 단답 문항 2,825개, 사례 262개, 복습 카드 130개는 하나씩 판정하지 않았다. 접힌 칸에 그대로 있다.
- 기존 88개 HOLD는 그대로다.
- 연습 문항의 비율이 실제 시험의 영역 비율과 다르다(영역 4가 많고 영역 1, 2가 적다).

## 다음 세션
노트나 사례를 고치면 `python scripts/v14_study.py <unit>` 다음에 `python scripts/build_v11.py --write`를 실행한다.
C05.03이나 C06.03의 화면이 바뀌면 새 독자가 다시 읽어야 `check_v11_reader_scope.py`가 통과한다. 표를 손으로 고치지 않는다.
