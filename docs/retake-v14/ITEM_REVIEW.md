# V14 question review guide

You did not write these notes or questions. Your job has two parts for each unit. Work from the packet files only.
You are a study-quality reviewer. You do not approve law, change a HOLD, or change a legal status.

## Step 1. Solve blind

Read `<unit>-questions.txt`: the note first, then every question. Save your answers **before** you open `<unit>-keys.txt`.
Write `docs/retake-v14/case-check/<unit>.json`:
`{"unit":"C06.01","answers":{"<question id>":"C", ...}}` for every new case and every older question.
Answer from the note and the facts in the question. Do not go back and change an answer after you see the key.

## Step 2. Check the new V14 cases

Open the keys. Add to the same file: `"problems":{"<V14 id>":"<what is wrong and how to fix it>"}`.
Report a problem when: your answer differs from the key and the key is not clearly right from the note; two options can be defended;
a needed fact is missing from the stem; the note does not teach the deciding rule; a reason is wrong; a wrong option is silly;
the right option stands out by length or tone; or the English is unnatural. Do not edit the note or case files. An empty object is a valid result, but look hard.

## Step 3. Judge every older question

Write `docs/retake-v14/item-review/<unit>.json`:
`{"unit":"C06.01","verdicts":{"<id>":{"verdict":"KEEP","reason":"...","anchor":"<section anchor of this unit>"}, ...}}`

- `KEEP`: a real decision from facts, one defensible answer, plausible wrong options, clear English, and the note teaches the rule. Ready for practice as it is.
- `REVISE`: the decision is worth practicing but the question is guessable, awkward, missing a fact, or padded with silly options. Write a better one in `rewrite`.
- `LEARN_ONLY`: only recalls a number, a name or a citation, or rests on a section marked OPEN LEGAL POINT, or tests something the note does not teach. It leaves the main practice rounds. It stays in the older sets.
- `REPLACE`: a V14 case, or a better older question in the same unit, already tests the same decision. Name that id in the reason.

Rules:
- `reason`: one concrete sentence about this question. No template phrases. Do not give the same reason to many questions.
- `anchor`: the one section in this unit that teaches the deciding rule. Round questions have no anchor yet, so choose it. Correct it when a listed anchor points to the wrong rule.
- Be strict. A KEEP goes straight to a tired learner on a phone. If you solved it without the facts, it is not KEEP.
- Eight-option questions are KEEP only when each option needs its own thought. Otherwise REVISE to 4 to 6 options.
- Do not keep more than three practice-ready questions (KEEP + REVISE) on one narrow decision.
- Rewrites: use only the rule in the old question's own reasons, its source line in the keys file and the note. Add no new law. Never write one for an OPEN LEGAL POINT section.
  Follow `AUTHORING.md` (Cases and English). Format:
  `"rewrite":{"stem":"...","options":[["text","reason"], ...],"answer":"B","key":"deciding fact in one sentence"}`
  No `id`. 25 to 80 words, new pharmacy facts, 4 to 6 options, wrong options a half-prepared student would choose, no section numbers, no option letters in reasons.
  With several answers, end the stem with `Select all that apply.` The right option must usually not be the longest. Vary the correct letter.
- Do not aim for a quota. Rewrite when a rewrite helps the learner; otherwise use LEARN_ONLY or REPLACE.

Check with `python scripts/v14_study.py <units>` until it prints OK. Edit nothing except your own two files per unit.
