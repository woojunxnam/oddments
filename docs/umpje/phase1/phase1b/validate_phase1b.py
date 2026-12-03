"""Draft-only structural validation; not a legal audit. Run from any directory."""
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def validate(d, matrix, old):
    units = {u["id"]: (c["number"], u["outline_code"]) for c in matrix["chapters"] for u in c["units"]}
    require(d["status"] == "AUDIT_PENDING" and d["release_eligible"] is False, "release gate")
    rs, qs = d["rules"], d["questions"]
    ids = {r["rule_id"] for r in rs}
    qids = {q["id"] for q in qs}
    require(len(ids) == len(rs) and len(qids) == len(qs), "duplicate IDs")
    require(not ids.intersection(r["rule_id"] for r in old["rules"]) and not qids.intersection(q["id"] for q in old["questions"]), "prior IDs")
    for r in rs:
        require(r["status"] == "SOURCE_VERIFIED" and r["review_level"] == "AUTHOR_SOURCE_CHECK_ONLY" and r["release_eligible"] is False and not r["audit_ids"] and r["adjudication"] is None, r["rule_id"] + " status")
        require(r["unit_ids"] and all(units[u][0] == r["chapter"] for u in r["unit_ids"]) and units[r["unit_ids"][0]][1] == r["primary_outline_code"], r["rule_id"] + " units")
        require(r["authority"] and all(a["url"] == d["sources"][a["source_id"]]["url"] and a["sections"] and a["checked_at"] == d["checked_at"] for a in r["authority"]), r["rule_id"] + " source")
        require(all(r[k] for k in ("statement", "applicability", "exceptions", "example", "teaching_note")), r["rule_id"] + " detail")
        e = r["effective_date_evidence"]
        require((e is None and r["unknown_historical_effective_date"] is True) or (e is not None and e["source_id"] in d["sources"] and r["unknown_historical_effective_date"] is False), r["rule_id"] + " date")
    for q in qs:
        require(q["type"] == "SBA" and q["status"] == "AUDIT_PENDING" and q["release_eligible"] is False and not q["audit_ids"], q["id"] + " status")
        require(len(q["options"]) == len(set(q["options"])) == len(q["rationales"]) == 3 and q["correct"] in ("A","B","C") and all(len(x)>10 for x in q["rationales"]), q["id"] + " shape")
        require(q["rule_ids"] and set(q["rule_ids"]) <= ids, q["id"] + " references")
    for h in d["holds"]:
        require(h["status"] == "HOLD" and h["release_eligible"] is False and all(u in units for u in h["units"]) and all(s in d["sources"] for s in h["evidence"]), h["id"] + " hold")
    counts = Counter(q["correct"] for q in qs)
    require(max(counts.values()) - min(counts.values()) <= 1 and len(counts)==3, "answer balance")
    require(d["coverage"]["batch_units_touched"] == len({u for r in rs for u in r["unit_ids"]}) and d["coverage"]["rule_drafts"] == len(rs) and d["coverage"]["question_drafts"] == len(qs) and d["coverage"]["released"] == 0, "counts")
    print(f"PASS: {len(rs)} draft rules; {len(qs)} draft questions; release blocked.")

if __name__ == "__main__":
    validate(json.loads((HERE/"phase1b-b1.json").read_text()), json.loads((HERE.parent.parent/"coverage-matrix.json").read_text()), json.loads((HERE.parent/"phase1a.json").read_text()))
