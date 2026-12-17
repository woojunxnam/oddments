# UMPJE · F20A + F21 CH28

## 2026-12-17 · F20A + F21 CH28 · Study Preview

[조제·약국 운영 교재와 검토 기록](traces.csv) · [누적 판정](../audits/2026-12-09-final/f20a-objective-adjudication.json) · [남은 목표](../resume-plan.json)

F20A 25개와 F21 CH28 8개를 독립 AI 검토했다. 9개 목표가 새로 PASS를 받았고 누적 198 PASS / 102 HOLD / 0 REVISE다. CH04·05·06·28에 신규 비채점 사례 47개와 기존 4개를 연결해 Submit 및 오답 복습을 지원하는 범위가 18개 장 206문항으로 늘었다. 정식 초안 272개는 미출시다. 다음은 F20B 13개와 아직 검토하지 않은 F21 12개다. USP 적용 판본과 전문이 필요한 항목은 계속 보류한다.

[Pages 배포와 검증](https://github.com/woojunxnam/oddments/actions/runs/50115745864) 성공. 공개 파일 45개가 cc9c061a과 일치했다. 실제 사이트에서 390px·1280px로 206문항을 제출하고 재시도·복습·이동을 확인했다. A06도 JavaScript 없이 점검했다.

### 범위와 판정

- 기준은 main 3ed2f9b2와 연구 브랜치 d54bb05c다. 300개 목표의 범위와 기존 PASS 189건을 유지했다. 새 PASS는 UMPJE-CH04-U10, UMPJE-CH28-U01, UMPJE-CH28-U03, UMPJE-CH28-U04, UMPJE-CH28-U05, UMPJE-CH28-U07, UMPJE-CH28-U08, UMPJE-CH28-U09, UMPJE-CH28-U10이다. 1,274개 주별 셀은 별도 원장으로 유지했다. 조건부 767, HOLD 163, PENDING 344다.
- [CH04·05](nonsterile.json), [CH06·A06](sterile.json), [CH28](technology.json)에 세 검토자의 원문 근거, 원래 보류 사유, 판단과 잔여 쟁점, 문항별 응답을 기록했다. 작성 대화를 공유하지 않은 AI 검토다. 사람 전문가의 법률 의견이나 정식 교재·문제 승인으로 집계하지 않는다. 기존 사례의 사전 노출 가능성은 각 검토 기록을 따른다.
- [신규 사례 연결표](traces.csv)는 원래 목표, 적용 범위, 본문 앵커, 핵심 조건과 발문을 연결한다. 51개 답과 검토자 응답을 모두 대조했다. 사례로 확인한 범위만 연습한다. 같은 목표의 다른 법적 요건이나 기술표가 검증됐다는 뜻은 아니다.

### 출제 판단과 반례

| 장 | 학습자가 구별할 결정 | 바꿔 보는 조건 | 신규 / 기존 |
|---|---|---|---|
| [04](../../site/umpje/chapter-04.html#decisions) | 연방 정의, 등록 예외와 주 시설 허가 | 제조사 지시 이탈, 재포장 목적, 환자 특정 | 8 / 0 |
| [05](../../site/umpje/chapter-05.html#decisions) | 자격과 기록, 라벨 및 품질 보고 | 사업장 지배권, 여러 환자, 단독 알레르기와 별도 오류 | 11 / 0 |
| [06](../../site/umpje/chapter-06.html#decisions) | 표시 지시에 따른 준비, 감독, 검사와 인도 | 투여 시작, 교육 이수일, 성분 확인과 완제품 검사 | 11 / 1 |
| [28](../../site/umpje/chapter-28.html#decisions) | 전자 기록과 전송, 중앙조제, 자동화와 정보 보호 | 최초 조제와 마지막 리필, 오선택, 경고 무시 승인, 복구 시점 | 17 / 3 |

검토 과정에서 §503A의 기타 성분 기준, Ohio 등록 테크니션의 감독과 신고 수신인, 자동조제기 평상시 표본 검토와 오류 시 전수 확인, Virginia 요양시설의 통상 접근과 응급 예외를 보완했다. 전국 공통 수치로 일반화하지 않는다. 신규 30개 설명과 47개 문항은 출제 빈도 추정이나 모의시험 문항이 아니다.

### 남은 검증

[USP 795](https://doi.usp.org/USPNF/USPNF_M99595_06_01.html)와 [USP 797](https://doi.usp.org/USPNF/USPNF_M99925_09_01.html) 공개 화면은 서두만 제공한다. CH05·06의 23개 목표는 권한 있는 현행 전문과 해당 시점에 적용되는 주별 판본, 시행 유예 및 예외를 대조한 뒤 독립 기술 검토가 필요하다. [A06](../../site/umpje/appendix-a06.html#decision-index) 상단 비교만 추가했다. 기존 연구 표의 BUD, 시설 수치, 시험 주기를 답으로 사용하지 않는다. 다른 주의 시설 허가와 위임 범위는 각 검토 파일의 residual을 따른다.

### 재현

저장소 루트에서 Python, Beautiful Soup, Playwright Chromium으로 실행한다. 본문 해시는 LF로 정규화한다. 연구 브랜치는 기존 서문 차이를 보존하며 공개 기준은 main이다.

```sh
python docs/umpje/validate_coverage.py
python docs/umpje/f18-review/audit.py
python docs/umpje/f18-review/check_f18a.py
python docs/umpje/f18-review/check_f18a.py --public <main-content-sha>
```
