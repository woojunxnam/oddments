# C04.04 편집 기록 · 2026-12-14

저자 검토용 부분 단원이다. [원본](units/C04.04.json)의 refs는 V10 ID이고 questionRevision과 cardRevision은 원본과 일치해야 한다. owner는 이 연습의 분류다. 원장 소유자는 변경하지 않았다. 혼합 7개는 C03.02 1개, C04.01 1개, C04.04 5개다. 20문항 균형 세트 또는 신규 모의고사로 간주하지 않는다.

## 원문과 통합 판단

- [Mass.gov c.94C §21](https://www.mass.gov/info-details/mass-general-laws-c94c-ss-21) 첫 문단, 접근성, 안내문, 조제 및 전화 요건을 대조했다. [의회 통합본](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section21)에 빠진 처방자 예외는 [St. 2025 c.16 §§7,27](https://malegislature.gov/Laws/SessionLaws/Acts/2025/Chapter16)과 [주 안내](https://www.mass.gov/news/pharmacies-and-practitioners-who-prescribe-reproductive-and-gender-affirming-medications)로 확인했다. 2026-01-01 시행, 개별 처방 요청과 리필 유지, 연방 우선, 기록 보존, PBM 회수를 구분했다. [c.19A §14](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter19A/Section14)의 용어 변경 때문에 연령만으로 판단하는 문항은 보류했다.
- [105 CMR 721.010 및 721.020(D)](https://www.mass.gov/doc/105-cmr-721-standards-for-prescription-format-and-security-in-massachusetts/download), [247 CMR 9.04(3),(6),(7),(15) 및 9.05(3)](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download), [Board Policy 2023-07 II 및 V](https://www.mass.gov/doc/2023-07-non-sterile-compounding-pdf/download)의 게시 본문을 확인했다. 원문 전체의 개정 이력, 시험일 효력 및 USP 판본은 미확정이다. eCFR 직접 요청이 접근 확인 화면으로 반환되어 GovInfo 2025판 1306.14/.24는 비교 자료로만 사용했다. 연방 개별 항목, Medication Guides, 복약포장, 특수 제품 및 날짜 기준은 HOLD다.
- 한국어 w3-a-1/2/3/4/9, 영어 label-interchange unit1–4/8, Retake labeling.html과 C04 초안에서 문서 구분, 표시 의무와 추가 조건을 분리했다. w3-a-3의 기존 검토 상태는 바꾸지 않았다. required-documents-master의 practitioner 직접 조제 항목은 약국 조제 목록과 합치지 않았다. 대체 가능 제품의 선정은 C04.06에 남긴다.
- 기존 LABEL-001/002/003/004/006/008/009에 조건별 복귀 링크를 추가했다. 005의 광범위한 표현에는 동일 병원 입원 예외 검토가 필요하다. 007/010 연방 현행성 확인 전 통합 채점은 제외한다. RT-LABEL-02/06/07도 제외한다. 기존 은행에서 삭제하거나 재채점하지 않는다.
- 기존 MA-EXP-0733–0736, E114, MA-Q-0117, mgl94c-21-18–20의 초점을 비교했다. PBM 회수의 직접 판단과 주간 합계가 충족돼도 일별 공백이 있는 사례를 각각 새로 작성했다. 두 사례는 AUDIT_PENDING, 무점수이며 정식 bank 등록과 family 심사 및 독립 검토 전이다. 새 상황에서 전혀 다른 청구 사유라면 회수 금지 조항만으로 결론낼 수 없고, 7일 각 8시간 영업에 모두 응대하면 56시간이라는 두 요건을 모두 만족한다.

## 재현

저장소 루트에서 UTF-8 모드로 python scripts/build_v11.py --write 실행 후 인수 없이 재검증한다. python scripts/verify_v11.py 는 임시 로컬 서버와 Playwright Chromium으로 열람·회상·정답·오답·복습·재시도·기존 화면 공유, 두 탭 순차 저장과 비활성 저장소를 확인한다. 기존 verify_retake.py --browser, verify_guided_retake.py, check_study_hub.py와 Node 엔진 테스트를 함께 실행한다. 기존 홈페이지의 전면 링크 금지 검사는 Learn 안의 링크만 허용하며 Home에서 엔진을 불러오지 않는지 확인하도록 바꿨다.

신규 저장은 oddments.mpje.learn.resume.v1의 단계와 oddments.mpje.learn.read.C04.04@내용해시의 가역 읽음 표시다. 원래 회상과 문제는 각 기존 엔진의 백업에 포함된다. 두 신규 표시의 별도 백업, 동시 쓰기 경쟁, Safari, 시험일 확정과 실제 배포 검증은 남아 있다.

## 2026-12-14 연방 후속 대조

[Title 21 날짜 정보](https://www.ecfr.gov/api/versioner/v1/titles.json)의 최신 제공일 2026-12-10을 적용했다. 사이트 일반 페이지의 접근 확인과 XML의 HTTP 406은 별개의 문제였다. 공식 API의 요구대로 응답 압축을 허용한 뒤 [§1306.14](https://www.ecfr.gov/api/versioner/v1/full/2026-12-10/title-21.xml?section=1306.14), [§1306.24](https://www.ecfr.gov/api/versioner/v1/full/2026-12-10/title-21.xml?section=1306.24), [§290.5](https://www.ecfr.gov/api/versioner/v1/full/2026-12-10/title-21.xml?section=290.5)의 XML 본문과 조항 경계를 확인했다. python scripts/verify_v11_sources.py로 세 본문의 SHA-256을 재확인한다. 이후 개정 또는 시험일 효력까지 검증하는 도구는 아니다.

기존 LABEL-010과 RT-LABEL-07을 복귀시켜 8문제와 8카드로 확장했다. 1306.14(c)의 기관 조제 예외는 주법과 결합한 적용 판단을 계속 HOLD로 둔다. 290.5는 직접 근거를 본문에 표시하되 기존 원장 ID 연결 전 채점·카드에서 제외했다. 201.100은 인체용 처방약의 별도 면제 조건이며 일반 약국 용기 목록으로 전용하지 않았다. 1월 중 정확한 날짜는 미정이다. [NABP](https://nabp.pharmacy/programs/examinations/mpje/competency-statements/)가 안내한 2027-03-01 전 기준을 사용한다.

Branch QA 49363635516에서 기존 메인 화면의 초안 상태 링크가 예상 2개와 달리 1개라 실패했다. Home 빠른 접근에 상태 링크를 복원하고 기존 Archive 링크를 보존했다. 실제 이동, DRAFT 표기, 스크립트 경계, 320/390/768/1440 폭과 돌아오기를 로컬 Chromium에서 확인했다.

## 2026-12-14 C04.07 및 평가 보완

[247 CMR 9.00](https://www.mass.gov/doc/247-cmr-9-professional-practice-standards/download) 게시본 9.01(5),(7), 9.08(3)–(6), 9.13, 9.19(12)를 [C04.07](units/C04.07.json)에 대조했다. refs 숫자는 MA10-R- 6자리 번호의 숫자 부분이다. 한국어 packaging-returns/return-pathways와 RT-GAP-14, RT-DOC-11을 함께 검토했다. 미교부 재고 복귀, 오류·결함 반환, 치료 변경에 따른 동일 환자 재포장을 구분했다. 기존 9.13 세트의 첫 7개만 원본 지문·기존 추적과 대조하여 무점수 예제로 연결했다. 580개 추적에 중복 가산하지 않았다. 도매, 시설별 특별 규정과 USP 세부 조건은 HOLD다.

C04.04는 PBM, 전화 운영 및 실제 라벨 결함 판단의 무점수 사례 3개다. MA-Q-0380의 원문·정답·제공 상태·기록은 변경하지 않았다. Quiz 8개와 별개이며 새 고정 시험에 사용할 수 없다. GitHub Practice draft integration QA의 수정 후 실행 49365670692은 success였다.
