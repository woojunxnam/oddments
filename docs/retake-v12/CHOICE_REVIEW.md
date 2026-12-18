# MA V12 문항 검토

`python scripts/screen_ma_choices.py`가 현재 배치의 choice-screen.csv를 재생성한다. 기존 1,374개 ID의 보기별 단어 수와 절대어 패턴을 V11에서 변경 전 중복 행을 제외한 결과와 대조한다. 정답이 단독 최장인 단일정답 문항은 기존 437/925, 전용 3/30이다. 주제와 표본 수가 달라 실제 난이도나 변별력의 향상 폭을 보여 주지 않는다. 최장 보기가 오답인 방향의 편향도 확인할 필요가 있다.

| 기존 영역 | 단독 최장 정답 / 단일정답 | 차순위보다 5단어 이상 긴 정답 |
|---|---:|---:|
| C04 | 60/154 | 17 |
| C07 | 93/169 | 29 |
| C06 | 67/152 | 15 |

## 우선 수정 후보

각 영역에서 단어 수 차이가 가장 큰 두 건을 직접 읽었다. 아래는 문항 설계 수정안이다. 현행 키와 기존 응시 기록을 바꾸지 않았다. 새 리비전에서 각 오답이 실제로 틀리는지와 사례의 적용 범위를 독립적으로 확인해야 한다.

| ID | 관찰 | 수정안 |
|---|---|---|
| ma247-9-14-b-14 | 오답 셋이 모두 Only로 시작하고 정답만 긴 목록이다. | 공통 기록 필드를 발문에 주고 최초 조제 약국 및 직전 양도 약국의 포함 여부를 교차한다. C는 수령 약국으로 고정한다. |
| ma247-9-04-20 | 정답에만 조문 번호와 긴 조건절이 붙는다. | 근거와 시설 유형을 발문으로 옮긴다. 신원 확인과 최종 검증 두 축에 같은 문장 구조를 쓴다. |
| ma247-20-a-14 | 정답에만 후속 조치가 여러 개 나오며 FDA 서식이 쉬운 제거 단서다. | 사건 원인이 확정된 시점을 명시한다. 손실 신고와 CQI를 각각 판단하게 하고 중대사건 판단은 후속 변형으로 분리한다. |
| ma247-10-b-18 | 불편하다는 이유와 CE 수료는 종료 권한을 아는지 구별하기 어렵다. | Board, President, 약국이 각각 어떤 시점에 행동했는지 동일 길이의 사례로 비교한다. |
| ma247-11-b-13 | 수치형 오답과 절대어가 겹친다. | 심리, 사법심사, 법원 조치, Board 철회의 순서가 다른 연표를 구성하고 특정 시점의 상태만 묻는다. |
| V11-APPLY-C0601-DEA-PROTOCOL | 정답만 수신처, 전송 방식 및 필요 항목을 모두 포함한다. | 프로젝트와 수량 변경 범위를 고정하고 한 번에는 수신처 또는 제출 방식 하나만 바꾼다. 제출 정보는 별도 복수선택으로 검증한다. |

## 편집 시안

아래 두 세트는 형식 검토용이다. 독립 법률 검증 전까지 채점, Daily mix, 공개 교재에서 제외한다.

**ma247-9-04-20** · Keep the facility and the cited paragraph in the stem. Which pair describes the status of the retail identification check and final dispensing validation under the cited provisions?

- Identification applies. Final validation applies.
- Identification applies. Final validation is exempt.
- Identification is exempt. Final validation applies.
- Identification is exempt. Final validation is exempt.

**ma247-20-a-14** · The investigation establishes a dispensing error. Consider only the policy's loss-report pathway and the separate CQI review. Which two actions fit this classification?

- Submit the loss report and perform CQI review.
- Submit the loss report and omit CQI review.
- Omit the loss report and perform CQI review.
- Omit the loss report and omit CQI review.

단계별 검토에서 별도 중대사건 신고가 면제되는 것으로 오독되지 않도록 발문과 해설을 함께 확인한다.

## 247 및 105 CMR 배치 후속 대조

choice-screen.csv에서 chapter는 원본 1,374개, revision은 그중 8개의 인터랙티브 개정판이다. 정답 단독 최장 8/8에서 1/8로 감소했다. 개정판을 독립 문항 수에 중복 합산하지 않는다. 누적 round는 74문항이고 단일정답 49개 중 4개가 단독 최장이다. 보기 길이만으로 난이도 향상이나 실제 시험과의 상관을 결론내리지 않는다.

## 154문항 배치

새로 고친 원 ID 10개는 단일정답이 단독 최장인 기존 사례에서 선별했다. 이 신호는 수정 전 10/10에서 0/10으로 줄었다. 전체 개정은 18개로 원문 보존 상태다. 전용 문제는 단일정답 100개 중 9개가 단독 최장이다. 방해 보기 중 업무 범위가 지나치게 달라 쉽게 지울 수 있는 예시와 같은 주제 내 단서 공유가 남는다. 첫 시도에서 어떤 오답이 선택되는지 검증하기 전 실전 난이도나 점수 상관을 추정하지 않는다.
