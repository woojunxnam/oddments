# MA Learn 범위 감사 · 2026-12-23

기준 커밋은 4f72c2a6d934e2b95cd9766e4864e92d03e9e9fc이다. 이 결과는 Study Preview다. 독립 검토 대상은 아래의 제한된 비교 문안 88건이다. 전 교재 승인, 시험일 법률 확인, 합격 예측은 포함하지 않는다. 공개 시험 개요로 실제 모든 출제 상황을 열거할 수 없다.

## 시험 기준

- [NABP 시험 준비](https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/)와 [2027년 3월 1일 전 22개 역량](https://nabp.pharmacy/programs/examinations/mpje/competency-statements/)의 세부 요구를 45개 학습 질문으로 나눴다. 날짜를 확정하지 않아 [3월 1일부터 적용되는 MPJE 개요](https://nabp.pharmacy/wp-content/uploads/MPJE-Content-Outline.pdf)의 가장 세부적인 번호 35개도 대조했다. 45는 자체 분류다. 새 개요의 예시까지 각각 시험 범위가 완결됐다는 뜻은 아니다. UMPJE는 별개다.
- [MA Board 자료 목록 2026-11-05 개정판](https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download)을 기존 분류 B01–B22와 대조했다. Board 정책과 DCP 회람도 검토 대상이다. 제외된 801 CMR 1–3은 필수 항목으로 넣지 않았다. Board 링크의 연도보다 현행 공포본과 실제 시행일을 확인해야 한다.
- [exam-map.csv](exam-map.csv)는 개요에서 해당 예시로 이어지는 경로다. [board-map.csv](board-map.csv)는 자료별 대표 위치와 남은 검토다. priorInventory는 이전 시점 기록이다. supplement와 related 경로는 원래 규정 ID와 별개다.

## 전수 구조 검사

- [sections.csv](sections.csv)는 60개 단원 740개 소단락의 제목 질문, 해시, 기존 규정 ID, 문제 ID와 추가 연결이다. 모든 소단락의 짧은 설명과 상세 원문을 빌드 결과에서 읽었다. 개별 문장과 오답 선택지까지 법적 정확성을 새로 인증한 것은 아니다.
- 기존 규정 ID가 있는 소단락은 733개다. 다른 7개에는 [supplement.psv](supplement.psv)로 근거를 연결했다. 연결된 직접 문항은 737개 소단락에 있다. C05.03/supervision, C06.03/wh-apply, C06.03/wh-loss는 직접 문항이 없다. 보류 중인 적용 판단을 채점에 넣지 않았다.
- [requirements.csv](requirements.csv)는 기존 2,378건 전부를 대조한다. 양방향 ID가 일치한 것은 2,055건이다. MA10-R-001303은 기존 규정표에서만 C04.02/facility로 지정했다. 해당 위치는 자격 판단을 다루며 C07.09/fill-ledger에는 전산 기록 설명이 있다. 연방 21 CFR 1306.13(c)–(d)의 수량과 기록, 조기 중단, 60일 기준을 새 사례 10에 연결했다. MA 유효기간을 늘리는 것으로 해석하지 않는다.
- 기존 직접 연결이 없는 322건은 보류 82건과 제한된 문안만 심사를 통과한 240건이다. 모두 관련 읽을 위치를 지정했다. relatedOnly는 후보 위치다. 내용 누락이나 법률 검토 완료를 의미하지 않는다. questionIdsAtTargets는 같은 소단락에 연결된 문제다. 그 문제가 모든 규정을 평가한다고 가정하지 않는다.
- [기존 미검토 목록](../retake-v10/census/source-gap-index-p1k.json)에는 당시 연방 표제 498개 중 PENDING_READ 203개와 충돌 또는 접근 문제 12개가 있다. 이후의 개별 보완을 소급해 재분류하지 않았다. 이 숫자를 현행 누락 주제 수나 시험 비율로 해석하지 않는다.

## 보류 및 새 근거

[hold-audit.csv](hold-audit.csv)는 기존 88건의 해시, 공공 원문, 이전 반대 근거, 이번 제한적 판단과 추가로 필요한 증거를 보존한다. 33개 단원에 걸친 88건 가운데 기존 직접 연결은 6건이며 위치는 4곳이다. [decisions.psv](decisions.psv)는 같은 쟁점을 묶어 68개 읽기 질문으로 정리했다. 주된 장애는 CONFLICT 23, STANDARD 22, TEXT 19, SCOPE 17, DATE 7이다. 하나의 항목에 여러 사유가 겹칠 수 있다.

[access.csv](access.csv)는 기존 규정이 가리킨 URL 43개에서 2026-12-23에 얻은 공개 텍스트의 길이와 SHA-256이다. URL의 쿼리와 fragment를 보존했다. 별도의 법령 43개라는 의미가 아니다. HTML은 BeautifulSoup으로 공백을 정리했고 PDF는 PyMuPDF 페이지별 공백 정리 후 P번호를 붙여 줄바꿈으로 합쳤다. 재시도 시 접근 제한이 발생한 eCFR 등은 같은 날 앞서 수신한 텍스트를 사용했다. 재현 검사는 웹을 새로 조회하지 않는다. 저작권이 있는 원문은 포함하지 않는다.

1. B08의 [의사위원회 자료실](https://www.mass.gov/lists/physician-regulations-policies-and-guidelines)에서 2023-06-15 개정 Policy 15-05 DOCX 본문을 확보했다. §§2–3을 [243 CMR 2.07(19)](https://www.mass.gov/doc/243-cmr-2-licensing-and-the-practice-of-medicine-0/download)와 대조했다. 친족의 거주 조건 등은 규정 문구를 따랐다. 나머지 절과 부록은 별도 검토가 필요하다.
2. [105 CMR 150](https://www.mass.gov/doc/105-cmr-150-standards-for-long-term-care-facilities/download) 현재 PDF 29쪽 이미지의 전환일은 추출 텍스트와 일치한다. 31쪽 교대 재고 대안에는 여전히 170.003(E)가 인쇄돼 있다. 2350의 과거 이미지 불일치는 현재 파일에서 해소했으나 위임 범위와 지침은 열려 있다. 2356은 다른 문단의 번호로 임의 교정하지 않았다.
3. [91 FR 77660](https://www.govinfo.gov/content/pkg/FR-2026-12-02/pdf/2026-24421.pdf) 첫 면의 표를 육안으로 확인했다. 2027년 시행, 기존 임시 경로의 종료 예정일, 2028년과 2032년의 별도 준수일을 구분했다. 등록 발급 여부는 추정하지 않았다.
4. [247 CMR 13](https://www.mass.gov/doc/247-cmr-13-registration-requirements-and-minimal-professional-standards-for-nuclear-pharmacies/download) 4쪽과 [Board 신고 안내](https://www.mass.gov/doc/reporting-requirement-overview-pdf/download) 4쪽을 육안으로 비교 검토했다. 원자력 약국 공급 참조번호와 인증 실패 기산점은 미확정이다. [PMP 지침](https://www.mass.gov/info-details/pharmacy-reporting-and-data-submission)과 [법률 §24A](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section24A)를 구분했다. 주말의 자동 연장은 인정하지 않았다.
5. 현행 USP 전체 판본은 제공되지 않았다. FAQ나 공개 서문을 정식 기준표로 대체하지 않았다. 새 사례의 개별 출처와 적용 제한은 [cases.html](cases.html)에 있다. 긴급사용, 위험 약물 노출, 폐기, 민사 과실과 전산 보안은 개별 상황별 추가 검토가 필요하다.

## 재현

저장소 루트에서 다음을 실행한다. 변경 생성 시 build_v11.py와 ma_learn_scope.py에 먼저 --write를 붙인다. 브라우저 검사는 Playwright Chromium을 사용한다.

```text
python scripts/build_v11.py
python scripts/ma_learn_scope.py
python scripts/audit_v11.py
python scripts/check_v11_adjudication.py
python scripts/check_v11_reader_scope.py
python scripts/check_study_hub.py --site site
python scripts/verify_learn_reading.py
python scripts/verify_ma_learn_scope.py
python scripts/verify_ma_learn_scope.py --public
```

기존 승인 상태는 V11 원장에 남아 있다. 새 문안에 관한 독립 검토와 편집 판정은 아래 파일에 보존했다. 시험일 효력과 원래 적용 쟁점은 추가 확인이 필요하다. 기존 평가 및 모의시험 제외 상태를 유지했다.

## 정책 목록 재대조

2026-12-23 [Board 정책 목록](https://www.mass.gov/lists/pharmacy-practice-resources)과 [DCP 목록](https://www.mass.gov/lists/laws-regulations-policies-and-guidelines)을 함께 대조했다. 기존 Board 색인에 별도 번호가 없던 5건 중 2026-03은 이미 C08.03과 C08.07에 인용되어 있다. 2023-07은 C04.04에서 향료 관련 일부만 인용됐다. 기존 규정표의 URL과 인용문에서 직접 찾지 못한 4건은 다음과 같이 보충했다.

- 사례 11은 [2020-02](https://www.mass.gov/doc/2020-02-compounding-copies-of-commercially-available-drugs-pdf/download)의 시판약 복제 판단이다.
- 사례 12와 13은 [2023-07](https://www.mass.gov/doc/2023-07-non-sterile-compounding-pdf/download) §§I–VII의 재구성, 향료, 기록, 시설과 특수 면허를 대조한다.
- 사례 14는 [2024-02](https://www.mass.gov/doc/2024-02-implantable-infusion-pumps-pdf/download)의 이식형 펌프 주입 기간 전체를 다룬다.
- 사례 15는 [2025-01](https://www.mass.gov/doc/2025-01-rapid-microbial-methods-rapid-sterility-testing-pdf/download) §§I–III의 시험법 검증과 제형별 적합성을 구분한다. 초안 인용과 Board 입장을 분리했다.

[MA 요양시설 면제 신청 안내](https://www.mass.gov/how-to/request-a-drug-administration-waiver)를 2350에 추가했다. 개별 승인 및 해당 약물 지침은 여전히 별도 확인이 필요하다.

## 공개 색인과 원문 위치 확인

[authority-index.csv](authority-index.csv)는 기존 매핑과 공개 목록을 별도로 대조한 표다. 2026-12-23에 확보한 [eCFR 21 CFR Chapter II](https://www.ecfr.gov/current/title-21/chapter-II)의 2026-12-21 표시본에서 묶인 번호를 개별 번호로 풀었다. 기존 498개 가운데 본문 위치 466개, 예약 번호 21개, 향후 개정 링크만 있는 임시 항목 11개였다. §1311.08은 인용 표준의 전체 원문을 검증해야 하는 별도 문제다. 본문 위치 확인이 각 조항의 법률 심사나 학습 완료를 보장하지 않는다.

- [247 CMR](https://www.mass.gov/law-library/247-cmr) 15개 PDF에서 장 번호를 포함하여 표기 형식으로 138개 번호를 추출했다. [105 CMR](https://www.mass.gov/law-library/105-cmr) 700, 720, 721, 722 원문에서 기존 55개 번호를 찾았다. 번호만 검출되는 경우와 범위 인용의 누락 가능성이 있다.
- [c.13](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter13), [c.112](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112), [c.94C](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C)의 지정 구간 목차에서 107개를 대조했다. 폐지 표기 5개 외에는 모두 법률 URL 후보가 있었다. 본문 개정 이력 전체를 검증한 것은 아니다.
- Board 및 DCP 목록에서 번호가 보이는 정책과 회람 49개를 비교했다. 무번호 문서와 계절별 명령은 이 집계에서 제외했다. DCP 22-07-113은 2022년 자료제출 안내서 5.0 관련 공지다. 현재 [DPH 제출 안내](https://www.mass.gov/info-details/pharmacy-reporting-and-data-submission)의 버전을 먼저 확인한다. 19-12-108은 [전자처방 안내](https://www.mass.gov/lists/eprescribing)에서 최신 예외를 재확인한다.
- candidateRules는 기존 색인이나 인용 후보, relatedTargets는 그 규정에서 연결된 수업이다. citationCandidates는 조문 번호가 인용란에 보이는 후보로만 사용한다. 다른 조항과 함께 표기한 번호나 줄여 쓴 번호가 있을 수 있다. evidenceHash는 연방 텍스트 블록, 주정부 PDF의 정규화된 텍스트 전체 또는 색인 항목 텍스트의 SHA-256이다.

저장된 결과는 python scripts/ma_authority_index.py 로 검증한다. 최신 원문과 재대조할 때는 PyMuPDF와 beautifulsoup4를 설치한 환경에서 python scripts/ma_authority_index.py --folder PATH --download 를 실행한다. PATH는 저장소 밖의 빈 작업 폴더를 지정한다. 공식 문서나 파서가 바뀌면 차이를 확인한 뒤 스냅샷을 별도로 기록한다.

## 독립 심사 결과

2026-12-23에 독립 세션 3개가 커밋 35e02deaaf01c845a446000ef996c90b6e522c8e의 질문, 출처 한정 설명, 잔여 쟁점과 관련 수업 위치를 묶은 해시를 검토했다. 작성자는 해당 원문과 반대 근거, 새 사례, 수정 요청을 대조하고 수정 뒤 같은 검토자에게 다시 보냈다. 이는 별도의 AI 검토이며 면허기관의 공식 해석이 아니다.

| Review | Items | Initial KEEP | Initial REVISE | Rechecked | Limited KEEP |
|---|---:|---:|---:|---:|---:|
| [C01–C04](staff-review.json) | 21 | 18 | 3 | 3 | 21 |
| [C05–C06](operations-review.json) | 29 | 21 | 8 | 11 | 29 |
| [C07–C09](specialty-review.json) | 38 | 29 | 9 | 9 | 38 |
| Total | 88 | 68 | 20 | 23 | 88 |

[최종 결과](review-outcomes.csv)와 [편집 판정](editor.json)에 기록했다. 같은 문구를 공유한 기존 KEEP 3건도 변경 후 다시 검토했다. 원래 보류 쟁점에 대한 전면 해소는 0건이다. 시험일과 정식 출제 승인은 모두 제외했다. hold-audit.csv는 작성 단계의 자료와 제한을 보존하고 독립 심사 상태는 review-outcomes.csv에 분리했다. 15개 보충 사례도 별도로 확인해 표현을 고쳤지만 기존 740개 수업 전체나 이들 사례에 새 법률 승인 상태를 부여하지 않았다.

기준 커밋이 포함된 저장소에서 python scripts/ma_scope_reviews.py 로 재현한다. 검토 결과를 재생성할 때만 --write 를 사용한다. 해시 오류, 누락, 모의시험 편입, 낡은 검토, 중복, 반대 판정의 임의 승격이 거부되는지 확인한다.
