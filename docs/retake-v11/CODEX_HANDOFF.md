# Codex execution handoff — MA MPJE V11

## 2026-12-15 독립 법률 판정

현행법 검토 대기열은 [legal-dispositions.csv](legal-dispositions.csv)의 `currentLegalStatus`를 기준으로 읽는다. `progress.json`의 `currentCounts.legalHolds`는 미검토·보류와 `REVISE`를 합산한다. 세부 사유 및 다음 확인 대상은 각 행의 `nextStep`과 `reviews/` 아래 해당 검토 파일에 있다. V10과 `rule-matrix.csv`의 `legalStatus`는 검토 전의 원본 상태다. `hold-review.json`은 작성자가 남긴 과거 근거이며 독립 판정은 별도로 보존한다.

사용자가 위임한 새 검토 세션은 작성 대화를 상속하지 않았다. [편집 판정](reviews/hold-adjudication.json)은 각 감사 파일의 해시와 세션을 기록한다. 개별 KEEP에는 원문, 작성자 범위, 별도 검토 기록의 해시와 편집 사유가 필요하다. 검토자가 반대한 원문은 수정 후 새 해시로 다시 검토한다. `INDEPENDENT_KEEP`는 해당 시점과 인용 범위의 원문 명제에만 적용한다. 1월 실제 시험일의 시행·경과 규정, 교재 설명, 문항과 선택지의 독립 검토, 점수 및 모의고사 편입은 각각 별도 확인한다. `evidenceCounts.remainingFormalHolds`는 정식 공개 기준이다.

`reviewerVerdict`는 최초 판정이다. `revisionEditor`가 KEEP이면 `reviews/` 아래 `revisionFile`이 가리키는 항목의 `proposedText`와 `boundary`를 함께 읽는다. 그 수정본에만 현행법 판정을 적용한다. 원래 서술, 원본 퀴즈, 기존 노트의 승인으로 소급하지 않는다. `amendments`에는 수정본을 심사한 별도 세션, 검토 대상 파일, 개별 판정과 근거를 기록한다. MA10-R-002310은 연관 수정이며 363건 밖에 있어 해제 수에서 제외한다.

최초 판정이 HOLD인 경우 일반 수정 심사만으로 승인하지 않는다. MA10-R-000837과 MA10-R-000970은 최초 심사가 지적한 2025년 연간판 이후 자료 공백을 [새 연방 근거](reviews/transfer-evidence.json)와 [별도 독립 심사](reviews/independent-transfer.json)로 대조했다. 원 검토 해시와 정확한 eCFR 경로, 주 근거, 판본 반영일과 근거 충족 판정을 모두 검사한다. 이 두 건의 확인 범위는 2026-12-11 반영분까지다. 시험일에 재확인한다.

새 근거에 따른 원문 재검토는 `evidenceChecks`에서 추적한다. 이전 검토와 구분된 세션이 처음 보류한 사유를 새 공식 자료로 해소했는지 확인한다. `evidenceFile`의 항목과 `evidenceVerdict`, `evidenceEditor`를 함께 확인한다. 새 증거로 기존 주장이 해소된 경우에만 두 판정이 모두 KEEP이 된다. 다른 범위로 축소하거나 내용을 바꾼 경우 이 경로를 쓸 수 없다.

`python scripts/check_v11_scoped_reports.py`로 새 문항과 연결 예시의 독립 검토를 재현한다. `python scripts/check_v11_focus_practice.py`는 본문에서 오답을 기록하고 단원에서 재시도하는 과정을 검사한다. `--public`은 실제 배포본을 대상으로 한다.

[관리자 부재 수정안](reviews/manager-correction.json)은 원행을 재검토한 세션이 추가로 지적한 재고조사 절차를 수정한 뒤 다른 세션의 [독립 판정](reviews/independent-manager-correction.json)을 받았다. `managerCorrection`은 MA10-R-001014에만 적용한다. 이전 REVISE, 정반대 경계가 있는 정책, 검사표와 공포 규정, 새 문안 전체와 검토자를 함께 검증한다. [여섯 수정안의 검토](reviews/independent-six-law.json)는 `partial-r2.json`에만 해당한다. 후보가 특정 근거에서 풀려도 원본 6건의 PARTIAL과 새 문항의 채점·모의시험·공개 제외는 유지한다.

재현할 때 저장소 루트에서 `python scripts/audit_v11.py`와 `python scripts/check_v11_adjudication.py`를 실행한다. 검토 자료와 진행 수치를 함께 갱신한 경우에만 전자에 `--write`를 붙여 CSV를 다시 만든다. 원본·감사 기록·판정 중 하나라도 변경하면 연결된 검증을 다시 받아야 한다.

Owner request 2026-12-14: merge Retake into Main Learn as a genuinely integrated, improved course, not a collection of moved links. Save all planning and explanations in GitHub for Codex. Owner-facing status reports concise (what changed, evidence, blocker, next); internal plans/checklists detailed. This is documentation-only authorization in this commit; implementation begins when owner asks Codex to proceed.

## Start here (fresh Codex session)
1. Read [master plan](README.md), [crosswalk](ASSET_CROSSWALK.md), [asset-crosswalk.json](asset-crosswalk.json), [checkpoint](progress.json), [Practice expansion](PRACTICE_EXPANSION.md) and [Skill registry](SKILL_REGISTRY.md). Use relevant project-local MA skills in .agents/skills/ (read exact SKILL.md paths if not discovered). Do not install unreviewed external code.
2. Check clean working tree, current main/head and recent commits/workflows. Baseline before this doc commit f372da5c88d5e40a9712208b0e9e3042358e9be6; if advanced, reconcile rather than overwrite another agent's changes.
3. Read V10 curriculum.json, README.md, remaining-work-packages.json, progress.json including latest history, REQUIREMENT_LEDGER.md, SKILL_ADAPTATION.md, MA governance docs linked in master plan and applicable repo instructions. Preserve existing canonical IDs and release gates. Root AGENTS.md scope is UMPJE only.
4. Inspect site/index.html, assets/study-hub.js/css, old topic routes, source note/data generation ownership, site/retake/study-data.json, speed-run catalog, all engines and storage contracts. Existing builders scripts/build_retake.py, build_retake_v10_preview.mjs, build_retake_v10_c02_c03.mjs, checks scripts/check_study_hub.py, verify_study_hub_browser.py, verify_retake.py, verify_guided_retake.py, test_retake*.mjs, and workflows .github/workflows/retake-study-qa.yml, retake-speed-run-qa.yml and pages.yml. Inspect real current paths, do not assume names imply coverage.
5. V11-01: turn seed topic map into full asset/section/rule/question/card crosswalk and gap list; inventory actual storage/backup schema; reconcile progress counts. Do not mark 01 complete based on this seed. Plan canonical content storage and compatible routing after inspecting builds. Then V11-02 pilot C04.04, not broad relocation.
6. Use targeted branches/PR or permitted scoped commits; preserve original sources/IDs/history, inspect diff and meaningful tests. Verify workflow and actual Pages payload before saying published. For legal material check official current primary texts and applicable January exam date; retain unresolvable HOLD. Use independent review per repo governance. No commercial recalled questions or unauthorized USP copying.
7. After each batch append dated checkpoint (baseline SHA, new SHA, completed scope, counts, PASS/FAIL/HOLD/NOT_TESTED, source evidence, changed paths, remaining blockers, next). Preserve historical V10 work. Do not falsely mark other macro packages complete.

## Pasteable first Codex instruction
```text
Work on woojunxnam/oddments (repository URL https://github.com/woojunxnam/oddments).
Read docs/retake-v11/CODEX_HANDOFF.md, README.md, ASSET_CROSSWALK.md, asset-crosswalk.json, progress.json, PRACTICE_EXPANSION.md and SKILL_REGISTRY.md first.
Use relevant MA skills in .agents/skills/ for curriculum audit, legal verification, note fusion, assessment design, retrieval and QA.
Expand Main Practice with unit/chapter/mixed practice and original missing-decision questions; preserve old forms/history. Fresh holdout only when sufficient distinct independently accepted items exist.
The goal is one coherent Main Learn MA MPJE textbook with 9 chapters / 60 units,
not moving existing pages into a new directory. Keep all old URLs, IDs, revisions,
practice/mock histories and UMPJE intact. Follow the V10 legal/source and existing
release gates. Execute V11-01 using the live tree, inventory and reconcile at section,
rule, question and recall-card level, identify content gaps and collisions, then
build and verify one actual C04.04 end-to-end integrated unit in V11-02 only after
the inventory/compatibility gate. Read, memorize, recall, quiz, error-to-exact-note
and retry must work as a connected flow. Do not treat legal source-check ratio as
textbook completion. Record evidence and blockers, update durable checkpoint.
Do not overwrite protected content or claim deployment/independent review without
actual evidence. Give concise Korean owner report; preserve detailed repo logs.
```

## Completion protocol
For each step verify current head, inspect dependencies, keep scoped diff, run tests, inspect results, commit/PR if authorized, update checkpoint and README links, and verify public page only after deployment when applicable. Avoid broad repeated source inventory for its own sake. A source-equivalent book is the goal, not yet established. No private user data in public files.
