# MA MPJE V12 · 2026-12-18

V11 시점의 기록은 유지한다. 첫 배치 범위는 6개 단원의 13개 판단을 다루는 Study Preview다. Drive 검토 자료 00–15 중 직접요건, 시계 비교, 오답 장부, 개인과 기관의 구분을 반영했다. 수험 후기의 출제율이나 실제 기출 내용은 근거로 사용하지 않았다.

- V12-01과 V12-02에서 Learn의 Core decisions, 기준을 바꾸는 조건, 회상 질문과 공식 출처를 연결했다. 라벨의 글자 밀도 요청 대상도 수정했다. progress.json의 scopeByTopic 숫자는 MA10-R- 뒤 여섯 자리의 일부 범위와 연결된다. 빈 배열 두 개는 Board의 지역약국 HD 가이드 2–3쪽을 직접 추가한 것으로 기존 요건으로 집계하지 않는다.
- V12-03은 챕터 1,374문항과 ID와 정규화된 발문이 다른 5지선다 26문항이다. 단일 21개, 복수 5개다. 기존 법적 개념은 재사용한다. 정답이 최장 보기와 길이가 같은 경우도 있어 길이 단서와 오답 난이도는 후속 검토 대상이다. round-review.json은 독립 에이전트의 미리보기 범위 검토다.
- V12-04와 V12-05에서 기기별 첫 응답과 마지막 응답, 횟수, 확신도, 다음 날짜를 별도 보관한다. 미제출은 Daily mix에서 재개한다. 당일 재시도로 간격을 앞당기지 않는다. 자동 일정과 수동 플래그는 별개다. 기존 모의시험과 챕터 기록에는 적용하지 않았다. 시간제 성적과 섞지 않는다.
- authority, operations, compounding, people 파일은 각각 17, 20, 30, 21개 원행의 재검토 기록이다. 발급 기관, 개정안 시행 여부, USP 본문, 신고 시점과 범위 등은 각 파일의 잔여 사유를 따른다. 88개 모두 HOLD다. 2027년 1월 시험일은 미정이다.
- 실행은 저장소 루트에서 `python scripts/build_v11.py`, `python scripts/verify_v12.py`, 배포 후 `python scripts/verify_v12.py --public`을 사용한다. Playwright Chromium과 beautifulsoup4가 필요하다.
- 남은 범위는 다른 54개 단원, 기존 문제의 오답 보기 전수 개선, 별도 시간제 분석, 원문 충돌 해소와 시험일 재검증이다. 정식 승인이나 합격 예측은 하지 않는다.


## 두 번째 배치

C05.04의 DoxyPEP과 STI 서비스, C08.03의 Policy 2025-01, C08.02의 자동 비무균 조제기기를 추가했다. extension-review.json에 공식 자료와 독립 검토 해시를 기록했다. 7개 주제는 공식 자료에서 범위를 따로 정해 기존 원행의 HOLD와 분리했다. 처방 대상 환자의 개별 적격성이나 재처방 요건은 다루지 않는다.

두 배치 합계 9개 단원, 20개 주제, 전용 40문항이다. 이 중 MA 32개, 연방 8개이고 단일 30개, 복수 10개다. 남은 단원은 51개다. My round-only review log는 첫 응답과 마지막 응답의 소요 시간과 선택한 오류 유형을 보여 준다. 시간은 창을 열어 둔 시간도 포함한다. 기존 기록에는 시간을 소급 입력하지 않는다. 별도 시간제 모의시험에는 쓰지 않는다.

## 247 CMR 및 105 CMR 학습 배치

기존 60개 단원을 유지하고 247 CMR과 105 CMR에 규정 순서로 읽는 별도 페이지를 만들었다. 두 페이지의 기존 단원 설명 233곳과 73곳은 독립 검증 수에 추가하지 않는다. 기존 HOLD에 연결된 5곳은 문맥 링크만 남긴다. 105 CMR 700.140은 게시본 한정이다. 최종 개정과 응시일은 별도로 확인한다.

이번에 C04 7개 및 C07 6개 단원에서 17개 판단과 34개 전용 문제를 보완했다. 총 22/60개에 Core 보충 설명이 있으며 나머지 38개와 정식 단원 승인은 남아 있다. 기존 40개를 포함한 전용 74문항은 주제마다 답이 있는 꼬리 질문 두 개를 공유한다. 49개 단일정답과 25개 복수선택이다. 첫 시도 여부는 현재 브라우저에 저장한다. 개정 8문항은 새 전용 문제 개수에서 제외한다. 원래 Speed Run과 비스크립트 본문을 보존하고 JS가 활성화된 Learn 및 Practice에서 원 ID에 새 버전을 적용한다. 원문에 대한 이전 플래그는 유지한다.

dispensing-review.json, operations-review.json, revisions-review.json은 현재 해시의 미리보기 검토 기록이다. proxy-review.json은 HOLD 해제를 위한 승인서가 아니다. 실제 시험일 및 정식 출시 검토는 열려 있다. scripts/verify_v12.py가 해시와 학습 화면을 검증한다.

## 154문항 학습 배치

집중 보완한 12개 단원은 C02.04, C03.02–04, C05.01–02, C06.05–08, C07.01과 C07.07이다. 누적 34/60개 단원에 Core 보충 설명을 제공한다. 57개 주제의 후속 질문 114개는 같은 주제의 문제들이 공유한다. 247 및 105 페이지에서 각각 28개와 13개의 핵심 설명을 볼 수 있다. 연방 비교도 포함한 개수다.

전용 문제 154개 중 단일정답은 100개, 복수선택은 54개다. 새 80문항 중 같은 주제의 네 문항은 각기 다른 판단을 묻지만 관련 개념을 공유한다. 독립적인 모의시험 표본으로 사용하지 않는다. 기존 독립 검토와 마찬가지로 최종 해시와 정답을 검사하고, 수정안 재검토는 최초 블라인드 풀이와 구별한다. care, orders, stock, improved 검토 기록의 문항 본문은 site/assets/ma-rounds.json 및 ma-revisions.json에서 ID와 해시로 찾는다.

### 복습 설계와 자료 사용

[보건의료 교육 연구 검토](https://pubmed.ncbi.nlm.nih.gov/37615780/)와 [분산 학습 및 인출 연구](https://www.nature.com/articles/s44159-022-00089-1)를 참고해, 해설을 다시 보기 전에 다음 날 새로운 사례를 시도하도록 했다. 브라우저에 저장된 첫 응답 또는 마지막 응답의 오류·불확실성이 대상이다. 당일 제출한 주제는 제외하고 한 주제에서 처음 보는 사례 하나만 고른다. 모든 변형을 열어 본 주제에는 새 문제를 가장한 반복을 제공하지 않는다. 정확한 간격이나 합격 효과는 검증하지 않았다.

[Missouri 및 Texas 경험담](https://www.youtube.com/watch?v=Mw8npMSd6ps)과 [Oregon 준비 경험담](https://www.youtube.com/watch?v=yp4mqQ5vuYA)은 공개 설명 수준에서 일정과 준비 자료를 비교할 후보로만 검토했다. 영상 전체, 실제 시험 문항, 타 주 법령은 채점 근거로 사용하지 않았다. [Board 목록](https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download)과 [NABP 응시일별 안내](https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/)를 기준으로 한다.

기존 HOLD 88개는 그대로 유지한다. 구두 처방 후속 제출은 기존 C03.04의 미확정 비교를 유지하고 연방 종이 경로만 별도 연습한다. PMP 보고 시점도 미해결이다.

## V13-01 · 2026-12-18

C03 5개와 C06 7개를 같은 ID의 별도 학습 리비전으로 수정했다. 수정 누계 30개에서 단어 수 단독 최장 정답은 원본 20개, 수정본 2개다. 이번 12개만 비교하면 2개에서 1개로 바뀌었다. 105 CMR 및 247 CMR의 기존 공유 카드 앞에 5개 사례를 추가했다. 두 검토 기록은 비채점 범위다. 공식 법률 승인, 독립적인 블라인드 시험 및 응시일 확인은 별도다.

scripts/screen_ma_released.py가 생성하는 released-screen.csv는 RELEASED 397개를 대상으로 한다. 별도 배포 보류 여부는 deliveryHold에 기록한다. SBA 247개 중 문자 수 기준 단독 최장 정답은 152개다. Mixed 120 두 취약 영역에서 해당하는 33개에 제출 후 회상 질문을 추가했다. 독립 대조 후 세 문구를 명확하게 다듬었다. 기존 보기와 해설, 점수, 응시 기록은 그대로다. 이 검사는 난이도나 합격 가능성을 측정하지 않는다.

기존 부분 연결 검사의 해시 불일치 2건은 MA-Q-0147의 단회 포장과 MA-CASE-0205의 펌프 1회 공급 상한을 현재 단원과 대조하고 연결을 갱신했다. 판정 범위는 AUTHOR_PARTIAL_DECISION으로 유지했다. 로컬 build_v11, verify_v12, check_v11_submission, verify_mixed_120, check_mixed_coverage 통과. 다음은 정식 문항 개정 및 새 해시별 법률·현실성 재감사다.

### 정식 개정 후보

replacement-candidates.json은 현행 MA-Q-0059, 0061, 0063, 0064, 0067, 0125에 대한 채점 제외 시안이다. GitHub에 공개된 편집 자료이며 학습 앱의 문제은행에는 포함하지 않는다. scripts/check_ma_replacements.py로 기존 해시·ID·정답·노트 연결을 확인한다. 별도 검토자는 GovInfo 2025판으로 초안을 대조했다. 이후 0059 날짜 표현과 0063 오답을 조정하고 0125 무효화 근거를 추가했다. 최종 문구 재감사와 실제 시험일 확인은 남아 있다. 0059는 C06.04의 최초 재고조사 범위 설명을 보강해야 한다.

## V13-02 · 2026-12-18

247 CMR 9·15의 24개 수업과 105 CMR 700·720·721·722의 19개 수업을 조문별로 새로 썼다. 각 수업에는 판단 사례와 회상 문답이 있다. 기존 카드와 원문은 링크로 보존했다. 인용한 항목 중심의 부분 교재다. 남은 조항과 700 개정안 최종 공포, 응시일 법령 확인이 필요하다.

두 권별 8지선다 복수정답형 각 4개, 기존 정식 문항 6개의 분리 연습판을 추가했다. 정식 문제은행과 모의시험은 원본 그대로이며 대체안은 정식 채점에서 제외한다. 개별 SHA-256이 별도 검토의 KEEP과 일치할 때만 생성한다. 별도 세션의 답안 포함 검토로, 정식 재감사와 블라인드 평가를 대체하지 않는다. 신규 연습의 오답은 별도 키를 쓰고 기존 기록을 수정하지 않는다.

기존 HOLD 5건은 v13-hold-review.json을 참조한다. 규정과 상위법 또는 기관 지침 차이가 남은 항목은 모두 보류했다. 88건 유지. 스크립트 build_v11.py, verify_v12.py, verify_ma_readers.py 로컬 통과.

## V13-03 · 2026-12-18

247 CMR 8과 Policy 2026-02를 함께 읽는 8개 수업, 105 CMR 700.004–.006의 등록·보안·기록 9개 수업을 추가했다. 두 교재의 합계 60개 수업은 기존 Learn의 60개 단원과 집계 범위가 다르다. 공식 규정 전체를 포괄하지 않는다. 중앙기록 허가와 대체 감독자 승인 범위는 미확정으로 남겼다.

두 교재의 신규 SATA 6개와 C01.06 개정 8개는 독립 검토를 통과한 비채점 학습용이다. 기존 개정 누계 38개 중 단어 수 단독 최장 정답은 원본 24개, 개정판 5개이다. 실제 시험 난이도나 변별력과의 관계는 검증하지 않았다. HOLD 807과 1101은 근거 차이를 재확인해 보류를 유지했다.

이전 Pages 실행 50360310406은 공개 후 Chapter 30 Random 10 새로고침 검사에서 실패했다. 새 세트의 모든 문항에 현재 버전을 저장하는 테스트를 추가했고 수정 전 실패와 수정 후 통과를 확인했다. 과거 버전 기록은 그대로 두며 이미 사라진 응답을 추측하여 복원하지 않는다.

## V13-04 · 2026-12-18

247 CMR 면허·시설·징계·등록·비무균조제에 14개 수업, 105 CMR 700 분류·등록·보고·PMP·행정처분에 13개 수업을 추가했다. 누계 87개 수업과 8지선다 SATA 21개는 선별한 규정의 Study Preview다. 700.001 정의와 700.003–.004 특수 등록·면제, USP 원문과 세부 조제 기준 등은 전수 검토가 남아 있다. MA와 연방의 판단 사례 6개는 2026-12-16 eCFR 원문 9개와 독립 대조했다.

C06.01과 C07.06 기존 문항 8개를 개정했다. 개정 누계 46개 중 단어 수 기준 단독 최장 정답은 원본 28개, 개정판 6개다. 난이도 실측은 별개다. 법률 HOLD 7건을 다시 검토했고 88건 모두 유지한다. 외주시설 등록 만료일은 c.94C §7(a)와 247 CMR 11.06(2)의 문언 차이만 비교한다. 시험일 적용과 정식 채점 승인은 보류한다.

## V13-05 · 2026-12-18

비무균조제 6개와 특수 등록·면제 등 8개 수업을 추가했다. 8지선다 SATA 신규 16개는 조제 4개, 등록과 면제 4개, 조제·교부 판단 8개로 구성했다. 규정 교재 누계는 수업 101개와 SATA 37개다. 신규 문항과 수업의 독립 검토는 비채점 Study Preview에 한정한다. USP 전문 및 무균조제 세부 기준, 피임약 재처방 시 진료 증빙 기한 및 개별 판단은 확정하지 않았다.

두 교재 하단에서 Learn 본문 306곳과 핵심 판단 41곳을 직접 펼쳐 읽는다. 링크 기준 집계로 중복을 포함한다. 기존 법률 검토 보류 대상 5곳에는 출처와 보류 표시를 유지했다. 전체 HOLD는 88건이다.

## V13-06 · 2026-12-18

무균조제 면허·보고·현장 판단 8개 수업과 USP 795·797·800 비교표 5행을 추가했다. 신규 8지선다 SATA는 247 CMR 운영·조제 10개, 105 CMR 교부·처방 판단 8개, 무균조제·위해의약품 4개다. 누계 109개 수업과 59개 사례이며 기존 37개 사례의 ID, 키, 저장 버전은 동일하다. 신규 자료 독립 검토는 Study Preview 범위다.

247 CMR 17.00의 2023-01-12 검토용 초안은 현행 조문 근거에서 제외했다. c.112 §§39G·39I 및 공개 USP 자료를 구분했으며 전문에 의존하는 제형별 기한이나 시험일 적용은 확정하지 않았다. 기존 HOLD 88건의 일괄 재검토는 중단하고 새 학습 자료 범위의 검증은 유지한다.

## Fresh rounds 01 · 2026-12-19

기존 154문항을 보존하고 전용 510문항을 단계적으로 추가한다. 목표 합계는 664문항이다. 첫 배치에서는 C03·C04·C07·C08의 15개 주제에 단일 정답 15개와 복수 정답 15개를 추가했다. 30문항 각각에 전용 노트와 답이 있는 꼬리 질문 2개를 작성했다. 기존 주제별 노트는 보존했다. 최초 열람 여부는 해당 브라우저의 문항 ID와 버전으로 구분한다. 기존 법률 개념의 변형도 포함하므로 첫 열람은 새로운 법률 판단이나 미노출 모의고사 보증이 아니다.

| 배치 | 추가 목표 | 우선 범위 |
| --- | ---: | --- |
| 01 | 30 | 처방 요건, 포장, 운영, 시설 |
| 02–05 | 120 | C03·C04 교부 판단, 수량·기한, 라벨 결함, 대체·부분 조제 |
| 06–09 | 120 | C06·C07 수불, 재고, 보안, 기관별 운영 |
| 10–13 | 120 | C01·C02·C05 인력, 약물 분류, 상담과 권한 |
| 14–17 | 120 | C08·C09 조제·연방 요건 및 취약 영역 교차 사례 |

배치별 목표는 30개이며 중복 제거와 독립 검토를 우선한다. 매 배치마다 원문과 예외 확인, 기존 지문과 판단 중복 검토, 개별 해설·오답 근거·꼬리 문답 확인, 독립 검토 해시 대조, 저장 기록·미열람 필터·모바일·공개 URL 검사를 거친다. 학습용 문항을 정식 모의시험에 합산하지 않는다.

## Fresh rounds 02 · 2026-12-19

C04와 C07.06에 전용 30문항을 추가했다. 247 CMR 9 교부·리필·표시, 105 CMR 722 병원·클리닉, 105 CMR 720 대체조제 기준과 목록 변경을 각각 10개씩 다룬다. 개별 노트 30개와 꼬리 문답 60개를 연결했다. Latest batch · unseen은 선택한 범위에서 이번 배치 중 브라우저에 열람 기록이 없는 문항만 가져온다. 기존 184문항은 그대로 보존했다. 누적 60/510개 추가, 전용 은행 총 214개다. 학습용 사례이며 정식 모의시험이나 새로운 법률 요건 수와 별도로 집계한다.

## Fresh rounds 03 · 2026-12-19

연방 부분 조제, 최초·리필 이전, 응급·팩스 처방 각 10문항을 한 번에 추가했다. 신규 30문항에 개별 노트와 꼬리 문답 60개를 연결했다. 전용 은행 244문항, 확장 90/510개다. 답변 전에 관할을 표시한다. 연방 요건에 한정하며 주법 적용과 미확정 후속 처방 기한은 정식 채점에서 제외한다. 1306.13(d)(3)의 검색 조문 참조 불일치도 정답으로 쓰지 않는다.

## Fresh rounds 04 · 2026-12-19

MA c.94C §§21–23을 근거로 처방 유효기간과 공급량, 직접 교부와 처방 기록, 환자 안내와 조제약 표시를 10문항씩 추가했다. SBA 15개와 SATA 15개에 개별 노트 30개, 후속 문답 60개를 연결했다. 기존 244개와 합쳐 274문항이다. 전용 문항 확장 목표 중 120/510개를 추가했다. 독립 검토는 신규 학습 문항 범위이며 시험일 법률과 정식 출시는 별도다.

Submit 후 각 출처 바로 아래와 ma-core의 같은 노트에서 Read source excerpt를 펼칠 수 있다. 117개 주제의 링크 127개에 대응하는 원문 일부를 수록했다. 한 주제의 두 사례가 같은 근거를 공유할 수 있다. 발췌는 작성자가 대조했고 생략은 …로 표시한다. 정책과 지침은 본문에서 표시한 범위로만 읽는다. 특히 MOR의 100일 경계 및 응급 처방 후속 기한에 대한 발췌 하나로 충돌을 해소할 수 없다.

round-excerpts.json의 배열은 각 주제 urls 순서다. excerpt-provenance.json의 spans는 출처 번호, 시작 문자, 문자 수, 발췌 SHA-256 순서다. 원문 textSha256은 PDF는 PyMuPDF 페이지 텍스트, HTML은 본문, 연방 XML은 해당 절을 추출한 뒤 공백을 단일 공백으로 바꾼 UTF-8 텍스트 기준이다. 연방 규정은 2026-12-17 eCFR XML을 사용했다. §1304.11 수량 확인 문구는 GovInfo 2025년판에서 발췌했다. 링크는 현행 조문으로 유지한다.

## Fresh rounds 05 · 2026-12-19

[247 CMR 9](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download)의 9.08, 9.19, 9.21을 대조해 다약제 포장·재포장, 근무 중 휴식·점검·전산 복구, Schedule II 재고 대조·수정·반품 대기 사례를 각 10개 추가했다. 연방 통제약을 환자로부터 돌려받아도 된다는 오해를 막기 위해 반품 사례는 연방 통제 대상이 아닌 MA Schedule VI로 한정했다. 재고 대조에서는 전산 입력과 수량 불일치 수정 권한을 구분한다.

단일정답 15개와 8지선다 SATA 15개에 개별 노트 30개, 후속 문답 60개, 주제별 원문 15개를 연결했다. 이전 274문항을 유지하여 총 304문항, 510개 확장 중 150개를 추가했다. Practice에서 Include의 Round-only · 8-option SATA (unseen)을 선택하면 현재 범위에서 이 브라우저에 열람 기록이 없는 전용 8지선다만 고른다. 기존 챕터 8지선다 선택과 구분한다. 전체 정답 조합이 맞아야 일치로 표시한다. 독립 검토는 세 검토자의 신규 30개 학습 문항에 한정한다. 정식 채점·법률 HOLD·시험일 확정 상태는 바꾸지 않았다.

## Fresh rounds 06 · 2026-12-19

C06의 연방 규정 전용 30문항을 추가했다. 종이 주문서 발송·수령·반려·분실과 CSOS 주문 검증 10개, 재고 및 유통업체의 운송 중 분실·도난 보고 10개, 폐기·역유통·입회 요건 10개다. 기존 304개를 보존해 총 334개이고, 확장 목표 510개 중 180개를 추가했다. 신규 단일정답 12개와 8지선다 SATA 18개에 개별 노트 30개, 후속 문답 60개를 연결했다. 이번 묶음은 연방 기준을 묻는다. MA의 별도 의무나 확정되지 않은 시험일 법률까지 판정하지 않는다.

12월 17일자 eCFR XML에서 21 CFR [Part 1305](https://www.ecfr.gov/current/title-21/part-1305), [§1304.11](https://www.ecfr.gov/current/title-21/section-1304.11), [§1301.74](https://www.ecfr.gov/current/title-21/section-1301.74), [Part 1317](https://www.ecfr.gov/current/title-21/part-1317)의 해당 문구를 추출해 15개 주제의 접이식 원문과 연결했다. 연방 등록자의 역할과 서식, 출고일과 수령일, 분실 발견과 회수, 폐기 목적 수령과 회수 목적 반납을 구분한다. 신규 문항의 독립 검토는 학습용 미리보기에 한정된다. 정식 문제와 법률 HOLD는 변경하지 않았다.

## Fresh rounds 07 · 2026-12-19

[PMP 정보 요청](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section24A), [분실·절도와 기관별 신고](https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download), 약국 보안·운영 중단·폐업과 [재고 이전](https://www.mass.gov/doc/247-cmr-6-licensure-of-pharmacies/download)을 각 10문항으로 구성했다. 단일정답 12개, 8지선다 SATA 18개, 개별 노트 30개, 후속 문답 60개를 추가했다. 기존 334개를 유지해 총 364문항이다. 신규 전용 문항 확장 목표 중 210/510개를 추가했다.

Practice의 Include에서 Round-only · MA + Federal sources (includes repeats)를 선택하면 두 관할의 원문을 함께 연결한 기존 10개와 신규 6개를 복습할 수 있다. 해당 범위의 문항에는 제출 전 Massachusetts + Federal을 표시한다. 통계의 MA 280개에는 이 16개가 포함되며 별도 연방 전용 84개와 합쳐 집계한다. 이번 주제 15개에 발췌 23개를 연결했다. DCP, Board, DEA, 경찰의 신고 요건을 구별하고 각 발췌가 다른 기관의 의무를 대체하지 않도록 설명했다. 세 검토자의 독립 검토는 신규 학습용 문항에 한정된다. 정식 출시와 시험일 효력은 별도이며 HOLD는 변경하지 않았다.

## Fresh rounds 08 · 2026-12-19

병원·요양시설과 응급약물 키트, 자동조제장치(ADD)의 재고 보충·감사, 약국·요양시설·도매상의 반품과 재사용을 10문항씩 추가했다. 단일정답 13개와 8지선다 SATA 17개에 개별 노트 30개, 후속 문답 60개, 원문 발췌 18개를 연결했다. 기존 364문항을 유지하여 전용 은행은 394개다. 확장 목표 510개 중 240개를 추가했다.

[105 CMR 150.008](https://www.mass.gov/doc/105-cmr-150-standards-for-long-term-care-facilities/download)의 개봉 후 키트 재사용 조건은 원문을 표시하고 재사용 계획이 없는 경우의 별도 기한은 묻지 않았다. [105 CMR 722.090](https://www.mass.gov/doc/105-cmr-722-dispensing-procedures-for-clinic-and-hospital-pharmacies/download)의 제조사 최소포장과 소매 구입 불가 예외를 구분했다. [Policy 2019-02 개정 PDF](https://www.mass.gov/doc/2019-02-automated-dispensing-device-use-pdf/download)와 [Policy 2023-08](https://www.mass.gov/doc/2023-08-pharmacy-technician-stocking-of-automated-dispensing-devices-pdf/download)의 적용 시설과 담당자 요건을 비교했다. [247 CMR 9](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download)의 환자 반품은 연방 통제 대상이 아닌 Schedule VI로 한정했으며 [도매 반품](https://www.mass.gov/doc/247-cmr-7-wholesale-druggists/download)의 별도 조사 요건과 구별했다. 독립 검토는 신규 학습 문항에 한정하며 정식 출시와 시험일 검증은 별도다.

## Fresh rounds 09 · 2026-12-19

C04.04의 외래 라벨 결함 10문항은 [MA c.94C §21](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section21)과 [21 CFR 1306.14](https://www.ecfr.gov/current/title-21/section-1306.14) 또는 [1306.24](https://www.ecfr.gov/current/title-21/section-1306.24)를 나란히 연결했다. 두 관할 필터는 16개에서 26개로 늘었다. 같은 단원의 시설 투약 예외 및 중앙 조제 라벨 10문항은 연방 조항만 다룬다. C04.01의 전산 리필 10문항은 [1306.22(f)](https://www.ecfr.gov/current/title-21/section-1306.22)에 따른 Schedule III·IV 종이 처방을 대상으로 한다. 일일 보고서 제공과 감사 출력물 전송 능력, 장애 복구 후 입력 시점을 구분한다. 연방 원문은 2026-12-17 eCFR Part 1306 XML을 12월 19일 확인했다.

기존 394개를 보존하고 단일정답 15개와 8지선다 SATA 15개, 개별 노트 30개, 후속 문답 60개, 주제별 원문 발췌 23개를 추가했다. 단일정답 15개 중 정답이 단독 최장인 경우는 2개다. 전용 문제는 424개, 확장 목표는 270/510개다. 세 검토자의 KEEP은 학습용 30문항에 한정한다. 법률 HOLD 88개와 정식 채점 은행은 그대로 유지하며 실제 시험일의 효력은 재확인해야 한다.

## Fresh rounds 10 · 2026-12-19

C04.01 복수 처방의 조제 시작일과 MA 유효기간, C04.02 부분 조제의 요청자·수량·시점, C03.04 및 C04.02 긴급 구두 처방과 후속 서류를 각 10문항으로 구성했다. [MA §23](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section23)과 [연방 복수 처방 요건](https://www.ecfr.gov/current/title-21/section-1306.12)을 분리해 날짜 비교 자체를 MA 발급 허가로 오해하지 않도록 했다. [§1306.13](https://www.ecfr.gov/current/title-21/section-1306.13)의 재고 부족과 환자 요청에 따른 긴급 구두 처방은 72시간의 기산점을 구분해 묻는다.

서면 후속 처방 사례에는 §23(h) 예외를 전제로 명시했다. [§20(c)](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section20), [105 CMR 721.060 및 .070](https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download), [21 CFR 1306.11(d)](https://www.ecfr.gov/current/title-21/section-1306.11)의 적용 범위를 함께 확인했다. 연방 원문은 12월 17일 eCFR Part 1306 XML, MA 규정은 2024-09-27 판본을 12월 19일 확인했다.

기존 424문항을 보존하고 단일정답 15개, 8지선다 SATA 15개, 개별 노트 30개, 후속 문답 60개, 주제별 원문 발췌 28개를 추가했다. 단일정답 중 정답이 단독 최장인 신규 문항은 1개다. 두 관할 필터는 36개, 전용 문제는 454개, 확장 목표는 300/510개다. 독립 검토는 비채점 학습용 문항에 한정한다. 시험일 효력과 정식 출시는 별도이며 법률 HOLD 88개는 변경하지 않았다.

## Fresh rounds 11 · 2026-12-19

C06.04 재고조사·거래 기록 16문항, C06.07 폐기·투여 후 잔량 기록 4문항, C06.06 분실·도난 신고 10문항을 추가했다. [21 CFR 1304.11](https://www.ecfr.gov/current/title-21/section-1304.11)의 실사 시점 및 포장 단위와 [1304.21](https://www.ecfr.gov/current/title-21/section-1304.21) 및 [1304.22](https://www.ecfr.gov/current/title-21/section-1304.22)의 거래·폐기 기록을 구분한다. [247 CMR 9.21](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download)의 MA 소재 약국 Schedule II 계속재고 요건은 별도로 다룬다.

[Board Policy 2026-01](https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download), [105 CMR 700.008](https://www.mass.gov/doc/105-cmr-700-implementation-of-mgl-c94c-0/download), [21 CFR 1301.76(b)](https://www.ecfr.gov/current/title-21/section-1301.76)의 보고 대상과 기산점을 비교한다. 연방 통제 대상 여부를 명시하고, 주말 사례에서는 도난 발생·발견·확인 시각을 일치시켰다. 별도 경찰 신고는 이 사례의 판정 범위에서 제외했다. 12월 19일 MA 공식 자료와 12월 17일 기준 eCFR XML을 대조했다.

기존 454문항을 보존하고 단일정답 15개, 8지선다 SATA 15개, 개별 노트 30개, 후속 문답 60개, 주제별 발췌 29개를 추가했다. 단일정답 중 정답이 단독 최장인 신규 문항은 2개다. 두 관할 필터는 52개이며 C06.06에서 16개를 복습할 수 있다. 전용 문제는 484개, 확장 목표는 330/510개다. 독립 검토는 비채점 학습용 문항에 한정한다. 시험일 효력과 정식 출시는 별도이며 법률 HOLD 88개는 그대로다.

## Fresh rounds 12 · 2026-12-20

C08.02 자동화 장비 4문항과 C08.04 위험약물 관리 6문항은 [MA Board 자동 비멸균 조제 메모](https://www.mass.gov/doc/automated-non-sterile-compounding-devices-pdf/download)와 [지역약국 USP <800> 안내](https://www.mass.gov/doc/usp-800-in-community-pharmacies/download)를 근거로 작성했다. C08.03의 4문항은 [Policy 2026-03](https://www.mass.gov/doc/2026-03-action-level-environmental-monitoring-results/download)에 따른 행정 의무를 다룬다. USP 유료 전문과 별도 수치 요건은 검증 범위에서 제외했다.

C08.07 결함 대응 6문항은 [§39D(e)](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section39D)의 즉시 회수와 회수일 기준 로그 제공, [247 CMR 20.06](https://www.mass.gov/doc/247-cmr-20-reporting/download)의 결함 확인일 기준 보고, [Policy 2024-04](https://www.mass.gov/doc/2024-04-defective-drug-preparations-pdf/download)의 보고 범위를 구분한다. C07.04 보관·운송 10문항은 [Policy 2020-05](https://www.mass.gov/doc/2020-05-refrigerated-and-frozen-medication-storage-pdf/download)와 [247 CMR 9.22](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download)에 따른 장비별 기록과 온도 이탈 대응을 다룬다.

기존 484문항을 보존하고 단일정답 15개, 8지선다 SATA 15개, 개별 노트 30개, 후속 문답 60개, 주제별 발췌 28개를 추가했다. 단일정답 중 정답이 단독 최장인 신규 문항은 없다. 전용 문제는 514개, 확장 목표는 360/510개다. 세 검토자의 KEEP은 비채점 학습용 문항에 한정된다. 시험일 효력과 정식 출시는 별도이며 법률 HOLD 88개는 유지했다.

## Fresh rounds 13 · 2026-12-20

처음으로 C01에 전용 문항 30개를 연결했다. C01.06 18개는 [247 CMR 8](https://www.mass.gov/doc/247-cmr-8-pharmacy-interns-and-technicians/download), [Board Policy 2020-15](https://www.mass.gov/doc/2020-15-scope-of-practice-pdf/download), [Policy 2026-02](https://www.mass.gov/doc/2026-02-ratios-supervision-and-dedicated-training-personnel/download), [247 CMR 9.21](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download)에 따라 전화 처방 접수, 이전, Schedule II 재고, 일반 조제 감독과 교육 전담자의 역할을 구분한다. 구두 처방 자체의 허용 여부는 전제로 분리했다. 백신 특례와 일반 조제의 비율을 섞지 않았다.

C01.04 인턴 감독 2개, C01.05 인증과 면허 만료 2개, C01.02 [면허 은퇴](https://www.mass.gov/doc/247-cmr-3-pharmacist-licensure-requirements/download) 2개, C01.07 [징계 절차](https://www.mass.gov/doc/247-cmr-10-disciplinary-proceedings/download) 6개를 추가했다. 임시 정지와 약국 운영 제한에 대한 심리의 기산점과 시간 단위를 구분했다.

기존 514문항을 유지했다. 신규 단일정답 15개는 정답 위치 A–E 각 3개이며 정답이 단독 최장인 사례는 없다. 8지선다 SATA 15개, 개별 노트 30개, 후속 문답 60개, 주제별 발췌 25개를 추가했다. 면허 만료 사례는 [기한 내 요건을 충족한 신청의 효력](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleIII/Chapter30A/Section13)과 구별했다. 전용 문제는 544개, 확장 목표는 390/510개다. 독립 검토 범위는 비채점 Study Preview이며 정식 출시와 시험일 효력은 별도다. 법률 HOLD 88개는 변경하지 않았다.

## Fresh 14 · C02 · 2026-12-20

기존 전용 544문항을 유지하고 60문항을 추가했다. MA 분류와 예외 20문항은 [G.L. c.94C §§2–5](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section2), 105 CMR 700.002 및 c.112 §41A를 다룬다. 연방 [약물·제형 분류](https://www.ecfr.gov/current/title-21/part-1308) 20문항과 [제한 판매](https://www.ecfr.gov/current/title-21/part-1314) 20문항은 서로 다른 농도 기준, 판매 주체, 기록과 보고 기산점을 연습한다.

단일정답 30개 중 정답이 단독 최장인 사례는 4개다. 8지선다 SATA 30개, 개별 노트 60개, 후속 문답 120개와 원문 발췌 42개를 추가했다. Latest batch에서 60개 또는 20개씩 이어 풀 수 있다. 전용 문제는 총 604개이고 추가 목표는 450/510개다. 독립 검토는 비채점 Study Preview 범위이며 시험일 효력, 정식 승인 및 법률 HOLD 88건은 별도다.

## Fresh 15 · 2026-12-20 · 510/510

기존 604문항을 유지하고 독립 검토를 거친 전용 60문항을 추가했다. 기준 154개에 510개를 더해 664개다. 단일정답 30개의 정답 위치는 A–E 각 6개다. 단독 최장 정답은 5개였다. 8지선다 SATA 30개, 개별 노트 60개, 후속 문답 120개, 원문 발췌 33개를 추가했다.

- Dispensing 30개는 [21 CFR Part 1306](https://www.ecfr.gov/current/title-21/part-1306)에서 처방 작성·서명과 조제 자격 8개, 온라인 조제 2개, central fill 양측의 기록·기한 10개, §1306.26 조건부 무처방 경로 10개를 다룬다. 이 경로의 가상 수량 계산은 MA에서 특정 제품을 판매해도 된다는 뜻이 아니다.
- Pharmacy Operations 30개는 [Part 1305](https://www.ecfr.gov/current/title-21/part-1305) 주문 위임·철회·배서·보관·취소 10개, [Part 1317](https://www.ecfr.gov/current/title-21/part-1317) 우편 회수 10개, 수거함과 장기요양시설 10개다.

2026-12-17 eCFR 공개본을 기준으로 12월 20일에 확인한 연방 규정 연습이다. 비채점 Study Preview 범위이며 시험일 법률 검증, 정식 문제은행 승인과 법률 HOLD 88건은 별도다. 기존 1,374개 챕터 문항은 변경하지 않았다.

직전 배포의 Form C 후속 CI에서 #mock-open-c 대기 시간이 초과됐다. 공개 URL에서 verify_ch30_form_c_browser.py를 재실행해 390/1280 화면, 120문항, 타이머·채점·이력 분리를 확인했다.

## 2026-12-23 · MA Learn 영어 읽기 개편

- 작업 기준은 work/ma-v12의 661ae889이며 당시 origin/main은 1269eba4였다. 로컬 Study Preview이며 공개 배포와 신규 독립 법률 검토는 진행하지 않았다.
- [도입부](../retake-v11/reading-guides.psv)와 [비교표](../retake-v11/reading-terms.psv)를 60개 단원에 작성했다. 단원별 사례는 기존 What changes?와 같은 자료다. 새 문제로 집계하지 않는다. [기존 연결표](../retake-v11/lesson-map.csv)의 740개 소단락 원문과 인용을 보존하고 긴 문단을 나눴다. 기존 강조 허용 범위인 685개에만 요약을 붙였다. 나머지 55개에는 별도 강조를 추가하지 않았다. 본문 전 문장의 쉬운 영어 재작성은 남아 있다.
- 기존 영어 가이드 27개와 원래 33개 주제의 차이를 표시했다. 전용 영어 글이 없는 6개 중 5개에는 관련 영어 소단락을 연결했다. [시험 대비 읽기 목록](../retake-v11/reading-map.csv)은 [NABP 역량 기준](https://nabp.pharmacy/programs/examinations/mpje/competency-statements/)의 22개 항목별 출발점이다. 시험일이 2027-03-01 이후라면 [새 개요](https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/)를 사용한다. 각 하위 요건과 [MA Board 자료](https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download)의 전체 충족 여부는 미확정이다.
- 재생성은 py scripts/build_v11.py --write 로 실행한다. py scripts/build_v11.py, py scripts/verify_learn_reading.py, py scripts/verify_v11.py, py scripts/verify_v12.py 통과. 마지막 목차 추가 후 빌드와 읽기 검증을 다시 실행하고 Chromium에서 390/768/1440 너비와 C04.05 이동을 확인했다. MA 규정 페이지 두 개에는 연결된 본문 발췌가 반영됐다. 기존 법적 승인 상태와 채점 자료는 그대로 유지했다.

## 2026-12-23 · 소단락별 영어 문답과 보충 수업

- 이전 1차 개편에 이어 [C01·C02](../retake-v11/plain-01.psv), [C03–C05](../retake-v11/plain-03.psv), [C06·C09](../retake-v11/plain-06.psv), [C07·C08](../retake-v11/plain-07.psv)에서 모든 소단락에 직접 작성한 질문과 설명을 첫 본문으로 제공한다. 전체 740개 모두 기존 법적 설명, 인용과 anchor를 보존했다. 문장별 직역이 아닌 두 단계 읽기로 설계했다. 기존 685개 강조 범위 밖 55개는 세부 설명을 기본으로 펼친다. 읽기 완료 키에는 개정 내용을 반영하고 기존 문제 및 복습 키는 보존한다.
- [6개 보충 수업](../retake-v11/bridge-lessons.html)은 Learn 목차에서 읽을 수 있다. 2026-12-23에 해당 링크의 법령, 규정과 정책의 관련 부분을 대조했다. 기본 법원과 권한은 c.94C §6, 징계와 자체 점검은 247 CMR 10.06–10.08, 9.19(21), 포장과 반품은 16 CFR 1700.14(a)(10), 247 CMR 9.01, 9.13을 사용했다. 제한 판매 예시는 21 USC 830(d), 844(a) 및 21 CFR 1314.20으로 확인했다. CQI는 247 CMR 15.02–15.04를, 환경 모니터링은 Policy 2026-03의 1–2쪽을 사용했고 2쪽 원본 표에서 단위와 초과 부호를 확인했다. 소단락 전체를 시험일 기준으로 재검증한 것은 아니다.
- [추가 독해 검토](../retake-v11/reviews/reading-manifest.json)는 두 자료의 이전 해시와 새 해시를 구분한다. 이전 검토 파일은 동결했다. 별도 대화의 검토자에게 노트 본문, 출처 및 정답과 해설을 제외한 질문과 보기만 제공했다. C05.03 14건과 C06.03 50건의 답안은 각각 기존 키와 일치했다. 도매 50건에는 이전 비공개 비교 문항도 포함되며 이들의 공개 상태는 변경하지 않았다. 접종 권한 및 도매 인허가와 보고 해석을 포함해 기존 88개 HOLD를 해제하지 않았다. 독립 전문가 승인, 정식 출시, 전체 출제 범위 보장을 뜻하지 않는다.
- 로컬 검사에서 build_v11.py, verify_learn_reading.py, check_v11_reader_scope.py, check_study_hub.py, verify_v11.py, verify_v12.py, verify_decision_drills.py, verify_ma_readers.py와 관련 V11 근거 검사를 통과했다. Windows 체크아웃의 CRLF와 Unix fcntl 의존성 때문에 공개용 빌드는 Ubuntu Pages 작업에서 확인한다. 공개 상태는 해당 리비전의 실제 배포 결과를 기준으로 한다.
