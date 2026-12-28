# V14 authoring guide: easy-English notes and paired cases

Reader: a pharmacist whose first language is not English, studying for the Massachusetts MPJE.
Goal: after one reading they can say what to do, what to memorize, and which fact changes the answer.
Finished examples: `notes/C04.02.json`, `notes/C06.06.json`, `notes/C09.04.json` and the matching files in `cases/`.

## Legal boundary (most important)

- Use only what the unit's own sections say (`intro`, `detail`, `memory`, `citation`). Add no rule, number, exception or date from memory. If you believe the source text is wrong or unclear, leave it out and report it.
- Keep the actor, the setting, the schedule, the trigger that starts a clock, must / may / should, and federal versus Massachusetts. If simplifying would change the meaning, keep the longer version.
- `HOLD` sections: say in plain words what is unresolved. Never give a final answer.
- `OPEN` sections: some points lack full verification. Explain the idea without making it sound more certain than the source.
- You are the author. Nothing you write is independently approved.

## Notes: `notes/<unit>.json`

- `start`: 2 to 4 short sentences. A real pharmacy moment plus the one idea that organizes the unit.
- `terms`: 2 to 6 words the reader must know, each explained in one plain sentence.
- `compare`: a table only when the unit has rules that people really mix up (deadlines, who may act, federal vs Massachusetts, two forms). 2 or 3 columns, few words per cell. Otherwise `null`.
- `sections`: every anchor, original order.
  - `q`: the question a pharmacist would ask. Start from the situation, not from the regulation.
  - `a`: **answer the question in the first sentence.** Then the conditions. At most 95 words, usually 35 to 70. Say what to do; never "check the rule" or "look at the source".
  - `key`: 1 to 4 lines worth memorizing, each understandable alone, 22 words or fewer. Put `**bold**` on the deciding words, never on a bare number without what it measures.
  - `trap`: optional. The mistake a prepared student would really make, or the exception that flips the answer. Never hide a key exception anywhere else.
  - `example`: optional. Only when one concrete case makes the rule click.
- Do not force every field. A simple rule can be two sentences and one key line.

## English

- The subject is a person or an office: "The pharmacist records…", not "Documentation requires…" or "Stock caused…".
- Common verbs: give, send, keep, count, sign, ask, start, stop. One idea per sentence, usually under 20 words.
- Keep exam vocabulary (dispense, prescriber, Schedule II, partial fill) and explain it once.
- Write numbers with what they count and when they start: "within 45 days of discovery".
- No arrows, no telegraph style, no em dashes, no "not only… but also", no "it is important to note", "ensure", "leverage", "crucial", "navigate", and no rhetorical filler.

## Cases: `cases/<unit>.json`

Each topic holds **two sibling cases on one rule. One changed fact must change the answer or the reason.** Changing only names or dates is not enough.

- Choose the decisions that matter most in practice and that people confuse. Skip trivia. 2 to 5 topics per unit, depending on size.
- Only sections marked `CASE OK`.
- `stem`: a new pharmacy situation, 25 to 80 words, with every fact needed and no hint of the rule's name when naming it gives the answer away. Say "federal rule" or "Massachusetts rule" when they could differ. No section numbers. State an assumption when another rule could interfere.
- `options`: 4 (up to 6 for multiple answers) as `[text, reason]`. Wrong answers are what a student who half-remembers the rule would choose: the neighbor rule's deadline, the wrong person, the wrong starting date, the right action too late. No silly or extreme options.
- Keep options similar in length and grammar. The correct one should usually not be the longest. Vary the correct letter.
- Exactly one defensible answer, or `answer: "ACD"` with a stem ending `Select all that apply.` Each option must then stand on its own. About one case in five is multiple-answer.
- `reason`: one or two short sentences that say why this option is right or wrong **in this case**. Never mention option letters.
- `key`: the deciding fact from the stem in one sentence.
- `decide`: the question to ask yourself in any case like this one.
- Original work only. Never recall or imitate real exam or commercial questions.
- IDs: `V14-C0402-01`, counting up inside the unit.

Check with `python scripts/v14_study.py C04.01 C04.03` until it prints OK, then reread every answer against the source once more.
