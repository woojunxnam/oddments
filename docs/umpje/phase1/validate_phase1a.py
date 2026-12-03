"""Validate draft integrity; never authorize publication or claim legal audit."""
import json
import re
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate(data, matrix):
    units = {u["id"]: (c["number"], u["outline_code"]) for c in matrix["chapters"] for u in c["units"]}
    require(data["status"] == "AUDIT_PENDING" and data["language"] == "en", "draft-only packet")
    rules = data["rules"]
    questions = data["questions"]
    ids = {r["rule_id"] for r in rules}
    require(len(ids) == len(rules), "duplicate rule")
    for r in rules:
        rid = r["rule_id"]
        require(re.fullmatch(r"UMPJE-R-\d{4}", rid), rid)
        require(r["category"] == "FEDERAL" and r["status"] == "SOURCE_VERIFIED" and r["review_level"] == "AUTHOR_SOURCE_CHECK_ONLY", rid + ": scope/state")
        require(r["release_eligible"] is False and r["audit_ids"] == [] and r["adjudication"] is None, rid + ": blocked release")
        require(bool(r["unit_ids"]) and all(units[u][0] == r["chapter"] for u in r["unit_ids"]), rid + ": unit linkage")
        require(r["primary_outline_code"] == units[r["unit_ids"][0]][1], rid + ": outline")
        require(bool(r["authority"]), rid + ": authority")
        for a in r["authority"]:
            source = data["sources"][a["source_id"]]
            require(bool(a["sections"]) and a["url"] == source["url"] and a["url"].startswith("https://www.ecfr.gov/"), rid + ": citation")
            require(a["operative_text_as_of"] == source["operative_text_as_of"] and bool(a["checked_at"]), rid + ": source date")
        require(bool(r["statement"]) and bool(r["exceptions"]) and bool(r["applicability"]), rid + ": substance")
    require(len({q["id"] for q in questions}) == len(questions), "duplicate question")
    for q in questions:
        require(re.fullmatch(r"UMPJE-Q-\d{4}", q["id"]), "question namespace")
        require(q["type"] == "SBA" and len(q["options"]) == 3 and len(set(q["options"])) == 3 and q["correct"] in ("A", "B", "C"), q["id"] + ": answer shape")
        require(len(q["rationales"]) == 3 and all(len(x) >= 10 for x in q["rationales"]), q["id"] + ": rationale")
        require(bool(q["rule_ids"]) and set(q["rule_ids"]) <= ids, q["id"] + ": references")
        require(q["status"] == "AUDIT_PENDING" and q["release_eligible"] is False and q["audit_ids"] == [], q["id"] + ": blocked release")
    for h in data["holds"]:
        require(h["status"] == "HOLD" and h["release_eligible"] is False and set(h["unit_ids"]) <= units.keys(), h["id"] + ": hold")
    coverage = data["coverage"]
    touched = {u for r in rules for u in r["unit_ids"]}
    require(coverage["units_touched"] == len(touched) and coverage["units_completed"] == 0, "coverage")
    require({u["unit_id"] for u in coverage["unit_progress"]} == touched, "progress linkage")
    require(all(u["status"] == "PARTIAL_DRAFT" and set(u["rule_ids"]) == {r["rule_id"] for r in rules if u["unit_id"] in r["unit_ids"]} for u in coverage["unit_progress"]), "unit rule references")
    require(coverage["author_source_checked_rules"] == len(rules) and coverage["draft_questions"] == len(questions), "counts")
    require(coverage["released_rules"] == coverage["released_questions"] == coverage["independent_legal_audits"] == 0, "release count")
    print(f"PASS: {len(rules)} rule drafts, {len(questions)} SBA drafts, {len(touched)} partial units; no release.")

if __name__ == "__main__":
    validate(json.loads((HERE / "phase1a.json").read_text()), json.loads((HERE.parent / "coverage-matrix.json").read_text()))
