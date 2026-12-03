"""Structural validation for UMPJE Phase 0 planning data, not a legal audit."""
import json
from pathlib import Path

p = Path(__file__).with_name("coverage-matrix.json")
m = json.loads(p.read_text(encoding="utf-8"))
expected = (
    {f"1.{x}" for x in "ABCDEF"}
    | {f"2.A.{i}" for i in range(1, 4)}
    | {f"2.B.{i}" for i in range(1, 10)}
    | {"2.C", "3.A.1", "3.A.2", "3.C"}
    | {f"3.B.{i}" for i in range(1, 7)}
    | {f"4.{x}" for x in "ABC"}
)
chapters = m["chapters"]
units = [u for c in chapters for u in c["units"]]
assert m["language"] == "en"
assert len(chapters) == 29 and [c["number"] for c in chapters] == list(range(1, 30))
assert len({c["id"] for c in chapters}) == 29
assert len({u["id"] for u in units}) == len(units)
assert len({u["objective"].casefold() for u in units}) == len(units)
assert set(m["crosswalk"]) == expected and len(expected) == 31
assert {u["outline_code"] for u in units} == expected
for code, record in m["crosswalk"].items():
    assert set(record["unit_ids"]) == {u["id"] for u in units if u["outline_code"] == code}
    assert set(record["chapter_ids"]) == {c["id"] for c in chapters if any(u["outline_code"] == code for u in c["units"])}
    assert record["unit_ids"]
for c in chapters:
    assert c["units"] and c["source_ids"] and set(c["source_ids"]) <= set(m["sources"])
    assert all(u["id"].startswith(c["id"] + "-") for u in c["units"])
    assert all(int(u["outline_code"][0]) == c["domain"] for u in c["units"])
    for u in c["units"]:
        assert u["content_status"] == "PLANNED" and not u["rule_ids"] and not u["audit_ids"]
        assert u["legal_verified_at"] is None
assert [d["weight"] for d in m["domains"]] == [30, 30, 20, 20]
for d in m["domains"]:
    assert sum(c["practice_target"] for c in chapters if c["domain"] == d["id"]) == d["practice_target"]
    assert d["practice_target"] == 6 * d["weight"]
    assert d["mock_target"] == d["weight"] * 120 // 100
assert sum(c["practice_target"] for c in chapters) == 600
assert len(m["appendices"]) == 8
assert m["targets"]["learning_units"] == len(units)
assert m["targets"]["planned_total_distinct_questions"] == 600 + 3 * 120
assert sum(m["targets"]["editorial_mix"].values()) == 100
assert m["verified_legal_rules"] == m["published_chapters"] == m["released_questions"] == 0
assert all(not s["legal_rule_verified"] for s in m["sources"].values())
print(f"PASS: 31 outline areas, 29 chapters, {len(units)} planned units, {len(m['sources'])} source leads, 600 + 360 planned questions; no legal verification asserted.")
