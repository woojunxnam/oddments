# Study Hub navigation

The root hub groups existing resources by task: Learn links all 33 topic IDs (27 English guides and 33 Korean chapters); Practice links existing A–H forms and supplemental practice; Review links existing histories and flashcards; Archive preserves earlier collections and original readers.

This is navigation integration, not a migration of legal registries, question IDs, exam manifests, scoring or browser histories. The old root quiz engine remains at `site/legacy.html` on the same origin. Legacy root links carrying `set`, `question` or `seed` redirect there with parameters preserved. The publication builder now transforms the archived workspace instead of the new root. Existing source status, preview labels and holds remain in their original engines. The retired `notes/#return` route is redirected to flashcards; shared cards and prior progress are preserved.

Run `python scripts/check_study_hub.py --site site` for static navigation checks. Pages runs the check on the built site before upload. Further content consolidation must preserve original sources, stable IDs, versions, eligibility gates and user histories.
