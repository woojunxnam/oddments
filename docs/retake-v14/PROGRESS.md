# V14 진행 기록

마지막 갱신: 2026-12-28. 커밋, push, 배포는 하지 않았다. 기준 커밋은 `a5b8ca08`.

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
- [ ] C06.03 읽기 화면 재검토: 50문항 중 49 KEEP, 1 REVISE. `V11-APPLY-C0603-CDTM-SUPPLY`의 지문이 "both drugs"가 무엇인지 밝히지 않는다(답은 이전 검토와 같은 ACEG). 그래서 `check_v11_reader_scope.py`가 이 문항에서 멈춘다. 통과시키려고 판정이나 검사 기준을 바꾸지 않았다. 기존 문항 자료는 해시로 묶여 있으므로, 지문 수정은 사용자가 정한다. 첫 독자의 기록은 `final-check/reader-1-C06.03.json`에 있다

## 남은 일
- 독립 법률 승인은 없다. 새 노트와 문항은 모두 Study Preview다. 검토자는 모두 AI이며, 온라인 법령이 아니라 저장소 안의 원문과 대조했다.
- `SOURCE_QUESTIONS.md`의 불명확한 점을 공식 자료로 확인한다.
- 단원 페이지의 기존 단답 문항 2,825개, 사례 262개, 복습 카드 130개는 하나씩 판정하지 않았다. 접힌 칸에 그대로 있다.
- 기존 88개 HOLD는 그대로다.
- 커밋, push, 배포는 하지 않았다.

## 다음 세션
노트나 사례를 고치면 `python scripts/v14_study.py <unit>` 다음에 `python scripts/build_v11.py --write`를 실행한다.
C05.03이나 C06.03의 화면이 바뀌면 새 독자가 다시 읽어야 `check_v11_reader_scope.py`가 통과한다. 표를 손으로 고치지 않는다.
