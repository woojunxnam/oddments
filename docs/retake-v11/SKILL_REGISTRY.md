# V11 skill registry — project-local Codex workflows

2026-12-14. Six original MA-specific instruction-only SKILL.md files are included in this repository under .agents/skills/. Codex can be asked to use them by name or read their exact paths if automatic discovery is unavailable. See [OpenAI repository-local skill workflow](https://developers.openai.com/blog/skills-agents-sdk) and [skill evaluation guidance](https://developers.openai.com/blog/eval-skills). Discovery/execution in the owner's actual Codex session is not tested.

| Local skill | Task | Required result |
|---|---|---|
| ma-mpje-curriculum-audit | V11 asset integration | Evidence-based per-unit gap/duplicate/owner map |
| ma-mpje-legal-verification | Rule, exception, date, answer | Official citation, controlling scope, conflict/HOLD |
| ma-mpje-note-fusion | Complete English lessons | Coherent explanation, comparisons, examples and note-only solvability |
| ma-mpje-assessment-design | Expand/revise questions and mocks | Original items, all-choice rationales, exact note links and review gates |
| ma-mpje-retrieval-review | Tables, cards, due/weak review | Precise recall and safe versioned progress |
| ma-mpje-learning-qa | Integration and deployment | Functional/visual QA, compatibility and observed publication |

Use relevant skills selectively. Read [master plan](README.md), [Practice expansion](PRACTICE_EXPANSION.md), [V10 adaptations](../retake-v10/SKILL_ADAPTATION.md), and current MA governance. These workflows do not replace law, independent review, or release requirements and do not apply to UMPJE.

## Eight additional public GitHub references inspected

GitHub connector returned the following files; listed identifiers are observed Git blob SHAs, not commit SHAs. Relevant excerpts/sections were inspected in this planning task (not an exhaustive full-file/dependency audit for long files). No external skill files or scripts copied, installed or executed. Only selected ideas adapted in original local instructions. Before importing code or broader instructions, read full current file, provenance/license/dependencies and review against repo policy. Links are source paths; recheck version if changed.

| Source | Observed blob | License evidence | Adopt | Exclude |
|---|---|---|---|---|
| [Scibly needs-analysis](https://github.com/scibly-dev/skills/blob/main/skills/needs-analysis/SKILL.md) | 3f705a2eeaff743d4d980441c3ed3110d2b2a936 | root MIT retrieved | evidence-based gap matrix | generic interviews, arbitrary gap caps, private scores |
| [Scibly scenario-generation](https://github.com/scibly-dev/skills/blob/main/skills/scenario-generation/SKILL.md) | 74aa2a470f6aaaaeecfdf9b6cce7fa59611bbf9a | root MIT | vary decisive facts, plausible near misses | fixed choice/count, drama, branching requirement |
| [Scibly microlearning-design](https://github.com/scibly-dev/skills/blob/main/skills/microlearning-design/SKILL.md) | 935d6b879f734d27d5de62d61f0425b4488a67e4 | root MIT | short recall blocks, repeated retrieval | fixed length, fragmented replacement of full notes |
| [Scibly didactic-reduction](https://github.com/scibly-dev/skills/blob/main/skills/didactic-reduction/SKILL.md) | 6db2067fb7215f009d733201447278f6fd124668 | root MIT | remove redundant explanations/examples, teach transferable contrasts | omitting applicable legal definitions, limits or exceptions |
| [eai-org explain-in-simple-language](https://github.com/eai-org/agent-toolkit/blob/main/skills/explain-in-simple-language/SKILL.md) | dc46409055101be69ba38cfc45c7158cca08316f | MIT frontmatter; root not independently inspected | concrete terms for non-native readers | brevity at cost of qualifiers |
| [OpenAI Agents SDK docs-sync](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/docs-sync/SKILL.md) | cbdba999d39aec6d1b31198af7da15f2518ed299 | root MIT retrieved | note-first/rule-first gap review, stale content check | SDK commands or other repo policies |
| [OpenAI playwright-interactive](https://github.com/openai/skills/blob/main/skills/.curated/playwright-interactive/SKILL.md) | 7d85f8284014c8c2690918a596a4b5bef7cb86e1 | root LICENSE fetch 404; exact license not established; reference only | claim-to-test inventory, separate functional/visual evidence, off-path testing | disabling sandbox, install/setup scripts, copying file |
| [Hermes grounded-citations](https://github.com/nousresearch/hermes-agent/blob/main/skills/research/grounded-citations/SKILL.md) | 558e2fcf037e620a7ac5b56a319de0dd35c4011a | root MIT and frontmatter | bind legal claims to actual inspected text, fail closed | external ledger scripts/reset, new competing registry, licensed text copying |

Existing V10 references (10) remain usable: humanizer, study.skill, lecture-to-study-guide, documentation, study-system, learning-objectives, assessment-design, socratic-drill, content-editing, building-accessible-ui. Prior V2 guidelines include frontend design, browser UAT, IES retrieval and usability. Earlier sources not re-read in this update. Public skill instructions are authoring aids, not legal sources or proof of improved exam performance. No unreviewed external package installation, permission escalation, or private data transfer required.

## 2026-12-15 추가 검토

[clawic/skills learning](https://github.com/clawic/skills/blob/main/skills/learning/SKILL.md) 문서의 오개념 교정과 새 상황 적용 부분을 검토했다. GitHub에서 확인한 파일 blob은 `0d7855e75527cb22d396a88ab4e3117cd093bd2e`이며 저장소 라이선스 표시는 MIT다. 외부 코드 설치, 자동 개인 기록, 숙련 판정과 법률 검증 지침은 도입하지 않았다.

학습자가 먼저 답을 선택하고 오답의 근거가 왜 부족한지 확인한 뒤, 달라진 조건을 직접 설명하도록 설계했다. [사례별 근거와 후속 질문](reviews/decision-traps.json)은 단원 본문 해시와 연결한다. 후속 질문은 별도 문항 수에 넣지 않는다. `scripts/verify_decision_drills.py`로 두 선택지, 해설 공개, 본문 이동, 재시도를 확인한다. 학습 성과와 독립 검증은 별도 평가가 필요하다.

## Workflow and evaluation

V11-01 curriculum audit plus legal verification; V11-02 relevant skills for actual labeling pilot; V11-03 legal + note + assessment + retrieval; V11-04 assessment/retrieval and legal where changed; V11-05 QA and independent review. Do not load all by default. Evaluate on C04.04 and contrasting C02/C09 unit: exact rule trace, beginner comprehension, note-only fresh boundary questions, actual UI and regression evidence. Record PASS/FAIL/HOLD/NOT_TESTED; do not confuse same-agent skill-assisted review with independent acceptance. Add further skills only for observable workflow improvement.
