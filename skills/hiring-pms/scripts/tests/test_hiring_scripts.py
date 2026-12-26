"""Tests for jd_check.py and scorecard_tally.py. Run with: python -m pytest skills/hiring-pms/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import jd_check as jd  # noqa: E402
import scorecard_tally as st  # noqa: E402

H = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "people" / "hiring-heron-pm"


def test_jd_reference_ad():
    flags = jd.check((H / "brief.md").read_text())
    cats = {f["category"] for f in flags}
    assert {"age-coded", "language origin", "credential proxy", "hard year count", "vague fit", "always-on availability"} <= cats
    assert any(f["phrase"].lower().startswith("work-hard") for f in flags)


def test_jd_clean_ad():
    text = "Product Manager, mobile. You'll own the app with the engineering manager and designer. Fluent professional English (C1)."
    assert jd.check(text) == []


def test_tally_reference():
    rows = list(csv.DictReader(open(H / "scorecards.csv", newline="", encoding="utf-8")))
    r = st.tally(rows)
    assert r["C1"]["average"] == 3.0 and not r["C1"]["excluded"]
    c2 = r["C2"]
    assert c2["average"] == 4.0 and "delivery" in c2["missing_competencies"]
    assert any("not job-related" in e["reason"] and "kids" in e["reason"] for e in c2["excluded"])
    c3 = r["C3"]
    assert any("culture fit" in e["reason"] for e in c3["excluded"])
    assert sum(1 for e in c3["excluded"] if e["reason"] == "no evidence") == 2


def test_cli(capsys, tmp_path):
    assert st.main([str(H / "scorecards.csv"), "--format", "json"]) == 0
    assert set(json.loads(capsys.readouterr().out)) == {"C1", "C2", "C3"}
    assert jd.main([str(H / "brief.md")]) == 0
    bad = tmp_path / "b.csv"
    bad.write_text("a,b\n1,2\n")
    assert st.main([str(bad)]) == 1
