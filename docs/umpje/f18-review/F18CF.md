# F18C–F · 리필부터 실제 교부까지

2026-12-17 · Study Preview · [현재 누적 판정](../audits/2026-12-09-final/f18-objective-adjudication.json) · [근거 변경분](../audits/2026-12-09-final/f18-state-evidence-delta.json)

공개 기준은 main 4e9cc9ab, 연구 기준은 aeff1b47이다. 이전 F18A·B의 11건은 보류를 유지했다. 새로 검토한 목표 18건 중 15건을 PASS로 전환했다. F16에서 확정된 162건과 300개 원래 ID·범위를 보존했다. 최종 교재의 정식 승인은 HOLD다.

| 범위 | 검토 결과 | 수업 | 신규 | 기존 | 연습 |
|---|---|---:|---:|---:|---|
| [CH12](f18cd-independent.json) | U09·11 PASS, U03·10 HOLD | 3 | 11 | 8 | [19개](https://woojunxnam.github.io/oddments/umpje/chapter-12.html#practice-set) |
| [CH14](f18cd-independent.json) | U01·09·10 PASS | 3 | 9 | 3 | [12개](https://woojunxnam.github.io/oddments/umpje/chapter-14.html#practice-set) |
| [CH16](f18e-independent.json) | U02·03·04·08·09 PASS, U07 HOLD | 5 | 14 | 1 | [15개](https://woojunxnam.github.io/oddments/umpje/chapter-16.html#practice-set) |
| [CH17](f18f-independent.json) | U05–09 PASS | 5 | 12 | 3 | [15개](https://woojunxnam.github.io/oddments/umpje/chapter-17.html#practice-set) |

## 수업과 검토의 연결

- 출제 관점에서 [목표별 판단과 반례](f18-design.csv)를 먼저 확인했다. 실무에서는 같은 환자가 기존 처방으로 추가 공급을 받을 수 있는지, 처방과 라벨과 기록의 정보가 일치하는지, 전달 전 어떤 분쟁을 해결해야 하는지, 실제 교부한 제품을 어떻게 추적할지를 묻는다.
- 법률 검토에서 [Ohio §4729.281(A)(3)](https://codes.ohio.gov/ohio-revised-code/section-4729.281)의 두 임상 조건을 모두 요구하도록 교정했다. [기관 투약 예외](https://www.ecfr.gov/current/title-21/section-1306.24)의 보관, 기록, 조제시스템 요건과 [NC .2504(e)](https://www.oah.nc.gov/pharmacy-final-revised-rule/open#page=4)의 녹화 상담 제한도 명시했다. CS-SUB-004의 과거 Ohio 5일·(E) 표기는 [§4729.38(F)](https://codes.ohio.gov/ohio-revised-code/section-4729.38)의 조제 후 5영업일, 동일 처방의 직전 동일 제품 리필 예외와 통신 방법으로 정정했다.
- 초심자를 위해 일수와 수량 계산, 기산 사건, 가격 비교 주체를 같은 상황에서 바꿔 설명했다. 수험자 관점에서 새 사례 46개의 답과 근거를 작성 대화 없이 별도 AI 검토자가 확인했고 수정 후 다시 대조했다. 기존 사례의 편집 검토를 새 블라인드 평가로 세지 않는다. 임상 전문가의 외부 인증이나 실제 수험생 성과 측정은 포함하지 않는다.
- 편집 및 사용성 검토에서 기존 ID와 힌트를 살리고 세 보기별 해설과 본문 복귀를 연결했다. 정답·선택을 버전 간 이관하지 않는다. 공개 학습 연습은 CH09·11까지 95개다. 이 중 F18에서 작성한 사례는 72개이며, 26개 패킷의 정식 초안 272개는 별도다. 판정 변경으로 HOLD와 연결된 초안은 119개다. 정식 은행 승인 수는 0개다.

## 남은 세 쟁점

| ID | 확인할 자료와 결정 |
|---|---|
| CH12-U03 | [Florida §893.04(1)(g)](https://www.flsenate.gov/Laws/Statutes/2026/893.04)에서 최초 조제를 5회에 포함하는지 직접 해석한 현행 공식 자료가 필요하다. |
| CH12-U10 | [Rhode Island 법률](https://webserver.rilegislature.gov/Statutes/TITLE5/5-19.1/5-19.1-24.htm)과 [규칙](https://rules.sos.ri.gov/regulations/part/216-40-15-1)의 연락 불가 시 공급 기간을 공식 해석이나 정비된 현행 조문으로 대조해야 한다. |
| CH16-U07 | Montana와 West Virginia에서 남아 있던 리필을 다른 약국으로 이전할 때 새 처방 상담 의무가 발생하는지를 확인해야 한다. 새로 발행한 처방과 구분한다. |

[주별 원장](https://github.com/woojunxnam/oddments/blob/umpje-v2-scope-reset/docs/umpje/v2/adopter-coverage-v4.json)에는 [Colorado 참여](https://nabp.pharmacy/programs/examinations/mpje/uniform-mpje/participating-states/)를 반영했다. 기존 Ohio 근거 한 건을 정정하고 조건부 근거 4건을 보완했다. 조건부 763, HOLD 165, PENDING 346은 원래 학습 목표의 177 PASS / 123 HOLD와 다른 집계다. 이 판정은 명시한 범위의 법적 판단을 대상으로 한다. 모든 주의 모든 경로, 공통 주법 또는 전체 장의 완성을 뜻하지 않는다.

## 재현과 다음 작업

저장소 루트에서 실행한다. F18A·B 당시 수치는 해당 시점 커밋의 스크립트에서 재현한다. 원래 F18 목표 29개가 포함된 이력과 잔여 실행 계획의 14개를 나누어 확인한다.

```text
python docs/umpje/validate_coverage.py
python docs/umpje/f18-review/audit.py
python -c "from pathlib import Path;from scripts.check_study_hub import check_umpje;check_umpje(Path('site'))"
python docs/umpje/f18-review/check_f18a.py
python docs/umpje/f18-review/check_f18a.py --public <main-content-sha>
```

공개판 HTML 40개의 내부 링크 1,831개, 본장 강조 표시 216개, 구조상 미확인 목표 링크 0건이다. 실제 브라우저 검사는 390px와 1280px의 키보드, 제출·재시도, 해설, 본문 왕복, 이전 기록 격리와 필터를 포함한다. 저장 차단과 무스크립트 동작도 별도로 검사한다. 연구판의 이전 V2 추가 예제는 원래 위치에 보존하고 공개 사례로 계산하지 않는다. 다음 F19는 통제약물, 재고, PDMP, 반품 및 회수 등 20건이다.

## 2026-12-17 공개판 검증

[Pages 실행](https://github.com/woojunxnam/oddments/actions/runs/50086741856)이 성공했다. [배포 기록](../audits/2026-12-09-final/f18-publication.json)에 공개판 b28c44f1, 연구판 0af60f1a와 당시 별도 CI 상태를 기록했다. [공개 파일 45개의 SHA-256](f18cf-public.json)을 배포 커밋과 대조했다. 6개 장의 95문항을 실제 공개 주소에서 390px와 1280px로 각각 제출하고 오답·불확실 표시, 본문 복귀, 재시도와 필터를 확인했다.

첫 브라우저 검사에서 다음 장 제목의 표시를 너무 일찍 확인했다. CH17에서 CH18로 이동할 때 주소와 제목이 바뀌는 시점이 다른 것을 확인하고, 정확한 주소와 본문 로드, 비어 있지 않은 제목 표시를 기다리도록 검사를 수정했다. 로컬과 공개판에서 전체 검사를 다시 통과했다. 이 결과는 비채점 연습의 동작과 배포에 한정한다.
