# F19 · 통제약물과 제품 회수

2026-12-17 기준 [누적 판정](../audits/2026-12-09-final/f19-objective-adjudication.json)과 [다음 작업](../resume-plan.json)을 기록했다. 시작 시점은 main d5d8edda, 연구 브랜치 11cf41c6이다. [NABP](https://nabp.pharmacy/programs/examinations/mpje/uniform-mpje/participating-states/)의 Colorado 12월 16일 참여로 14개 주를 기준으로 삼았다. 주별 비교표의 과거 날짜는 유지했다.

| 연습 | 결정할 내용 | 신규 | 기존 | PASS | HOLD |
|---|---|---:|---:|---:|---:|
| [CH03](https://woojunxnam.github.io/oddments/umpje/chapter-03.html#practice-set) | 유효기간과 품질 이상에 따른 격리 | 2 | 0 | 1 | 0 |
| [CH10](https://woojunxnam.github.io/oddments/umpje/chapter-10.html#practice-set) | 주별 분류와 처방을 지참한 소매 구매 | 7 | 0 | 2 | 0 |
| [CH13](https://woojunxnam.github.io/oddments/umpje/chapter-13.html#practice-set) | PDMP 보고·조회·주간 공유 | 7 | 3 | 0 | 3 |
| [CH19](https://woojunxnam.github.io/oddments/umpje/chapter-19.html#practice-set) | 로트 대조, 재입고, 기부, 회수와 폐기 | 15 | 0 | 6 | 1 |
| [CH21](https://woojunxnam.github.io/oddments/umpje/chapter-21.html#practice-set) | 개인과 시설의 등록 예외 | 3 | 2 | 0 | 1 |
| [CH22](https://woojunxnam.github.io/oddments/umpje/chapter-22.html#practice-set) | 실사, 수불 대조와 보존 기간 | 7 | 2 | 1 | 2 |
| [CH23](https://woojunxnam.github.io/oddments/umpje/chapter-23.html#practice-set) | 주문 상대의 권한과 의심 주문 보고 | 4 | 0 | 1 | 0 |
| [CH24](https://woojunxnam.github.io/oddments/umpje/chapter-24.html#practice-set) | 파손·분실·도난의 기록과 보고 | 6 | 2 | 1 | 1 |

## 검토와 교정

[출제 기준](https://nabp.pharmacy/wp-content/uploads/Uniform-MPJE-Content-Outline.pdf)에 맞춰 먼저 판단할 사실과 반례를 정했다. [문항별 근거 연결](traces.csv)에 원래 목표, 본문 위치, 핵심 조건, 실제 질문과 검토 파일을 대응시켰다. 약국 업무 순서와 초심자 관점에서 재고 수량을 직접 계산하고, 같은 겉포장이라도 환자가 수령했는지, 회수 대상인지 구별하는 사례를 넣었다. 문제 아래 각 선택지의 이유와 본문 복귀를 제공한다.

- [CH03·19](returns.json)에서는 환자 수령 전후와 회수 시 로트 미확인을 구별했다. 기부약 검사 주체와 처분 예외를 보완하고 규칙적으로 반복되던 정답 위치를 바꾼 뒤 다시 대조했다.
- [CH10·13](pdmp.json)에서는 주법상 처방 의무가 있는 경우와 제품 자체가 처방 전용인 경우를 구분했다. PDMP의 개별 조제 보고 시한과 연속 전송 간격도 따로 묻는다.
- [CH21–24](operations.json)에서는 사업장 등록과 종업원 예외, 재고 변경 전후 기록, 원격약국의 별도 실사 요건, 설명 가능한 파손과 미확인 차이를 대조했다. 의심 주문에 한정된 출하 전 검토와 별도의 당국 보고도 구분했다.

작성 대화를 공유하지 않은 AI 검토자 3명이 근거와 정답을 대조했다. 새 51건 중 CH03·10·13·19의 첫 문항은 사전 점검에서 정답이 노출돼 맹검으로 세지 않았다. 기존 9건은 편집 검토다. 실수험자 검증, 외부 전문가 인증 또는 정식 출시 승인은 없다. 원래 26개 패킷의 272개 초안은 그대로다.

## 미결 항목

[원래 범위와 후속 근거](../closure-worklist-v2.json)에서 CH13-U08·09·10의 참여 주별 범위, CH19-U07의 Maryland 기부 요건, CH21-U08의 시설 등록, CH22-U06·12의 책임자 변경과 기록 보존, CH24-U05의 주별 신고를 계속 추적한다. 주별 원장에는 [근거 변경 5건](../audits/2026-12-09-final/f19-state-evidence-delta.json)을 남겼다. 조건부 767, HOLD 163, PENDING 344는 300개 목표의 법률 판정과 별도로 집계한다.

## 재현

저장소 루트에서 실행한다. 기존 F18 검사도 함께 실행한다. 연구판 전용 예제는 공개 수치에서 제외한다.

```text
python docs/umpje/validate_coverage.py
python docs/umpje/f18-review/audit.py
python -c "from pathlib import Path;from scripts.check_study_hub import check_umpje;check_umpje(Path('site'))"
python docs/umpje/f18-review/check_f18a.py
python docs/umpje/f18-review/check_f18a.py --public <main-content-sha>
```

## 2026-12-17 공개 확인

[Pages 실행](https://github.com/woojunxnam/oddments/actions/runs/50099518814) 성공. [배포 기록](../audits/2026-12-09-final/f19-publication.json)에는 공개판 b2c53952, 연구판 59397036, 별도 CI의 관찰 시점 상태를 보존했다. [45개 공개 파일의 SHA-256](public.json)이 배포 커밋과 일치했다. 로컬과 공개판의 390px·1280px에서 14개 장의 155문항을 각각 제출하고 해설·오답·확신 부족 복습·본문 왕복·재시도를 확인했다. 저장 차단 및 JavaScript 비활성 상태도 별도로 확인했다.

40개 HTML의 내부 참조 1,935개, 300개 학습 목표의 연결 오류 0개, 기존 정식 초안 중 HOLD 연결 113개를 확인했다. 연구판에만 있던 CH13 추가 예제 5개는 보존하고 집계에서 제외했다. 이 검사는 정식 문제 출시나 교재 전체에 대한 승인과 별개다.

외부 링크는 별도로 점검했다. 미국 하원의 404 경로 4종을 같은 조문의 현행 경로로 교체하고 HTTP 200을 확인했다. 신규 본문 URL 87종 가운데 Ohio의 일시적 요청 제한은 간격을 두고 재검사해 25종 모두 열렸다. eCFR 27종, FDA 2종, NC 2종은 자동 접근 차단 또는 시간 초과가 있어 직접 HTTP 검사를 통과했다고 기록하지 않았다. 조문 검토는 별도의 공식 원문과 검토 기록에 근거했다.

다음 F20A의 기술 기준에는 적용 시점의 승인된 USP 원문이 필요하다. [USP 안내](https://pages.usp.org/rs/711-SXF-172/images/USP22_USP_HQS_Compounding_Compendium_FAQ_V4_4_8_2025_2.pdf)와 [기존 자료 확인 기록](../v2/batches/v4-1-f2-01-usp-reconciliation.md)은 수치 검증을 대체하지 않는다. 원문 접근이 필요한 부분은 분리하고 확인 가능한 규정과 F21·F22 작업을 이어간다.
