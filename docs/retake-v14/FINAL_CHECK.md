# V14 final check guide

You wrote none of these notes or questions. You compare them with the source text that this site already holds.
You do not approve law, settle a HOLD, or change a legal status. Your work is an editorial cross-check.

## Part 1. Every note section against its source

Read `<unit>-notes.txt`. For **every** section compare NOTE (question, answer, key lines, trap, example) with SOURCE, and check START, TERMS and TABLE against the unit's sources. Report:
- a wrong or changed actor, place, schedule, number, unit of time (calendar or business days), starting event, direction (before or after), must / may / should, federal or Massachusetts;
- a lost condition or exception that could change what a pharmacist does, or a statement broader than the source;
- a fact that is not in the source, or an OPEN or HOLD point that sounds settled;
- a key line that misleads when read alone; a question that its answer does not answer;
- English that a non-native reader would misread, or that sounds unnatural.
Leaving out minor detail is fine: the full rule sits under the note. Do not report taste.

## Part 2. Rewritten questions

Read `<unit>-rewrites.txt` and write down your answers **before** you open `<unit>-rewrite-keys.txt`. Then report: a different defensible answer, a missing fact, a reason that is wrong or goes beyond the source, a silly option, a clue in length or tone, unnatural English.

## Output, one file per unit: `docs/retake-v14/final-check/<unit>.json`

`{"unit":"C07.01","sectionsChecked":12,"notes":{"<anchor>":{"problem":"...","field":"a","fix":"complete replacement text for that field"}},`
`"rewriteAnswers":{"<id>":"C"},"rewrites":{"<id>":{"problem":"...","fix":"exact change"}}}`

`field` is one of `q`, `a`, `key` (then `fix` is the full list), `trap`, `example`, or for the unit `start`, `terms`, `compare` under the anchor name `_unit`.
Fixes follow `AUTHORING.md`: answers up to 95 words, sentences up to 34 words, key lines up to 22 words, no em dashes. Write only problems you can defend with words from SOURCE.
Edit nothing else.
