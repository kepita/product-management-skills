"""Tests for prioritize.py. Run with: python -m pytest skills/prioritization/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prioritize as pz  # noqa: E402

CAND = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "confluence" / "2027-h1-candidates.csv"


def test_scores():
    x = dict(reach=100, impact=2, confidence=50, effort=2, bv=8, tc=5, rr=2, size=5)
    assert pz.score("rice", x) == 50
    assert pz.score("wsjf", x) == 3
    assert pz.score("ice", x) == pytest.approx(2 * 5 * 5)


def test_reference_rice_and_wsjf():
    items = pz.load(CAND, pz.COLS)
    rice = pz.rank("rice", [dict(i) for i in items], 0.2)
    wsjf = pz.rank("wsjf", [dict(i) for i in items], 0.2)
    assert rice["ranked"][0]["key"] == "KST-178"
    assert any("KST-182" in m for m in rice["not_ranked"])          # effort missing: not ranked, not guessed
    assert {wsjf["ranked"][0]["key"], wsjf["ranked"][1]["key"]} == {"KST-170", "KST-178"}
    pos = {r["key"]: r for r in rice["ranked"]}
    assert pos["KST-250"]["rank"] > 8 and pos["KST-174"]["rank"] < 8   # RICE ignores time criticality
    assert all(r["best_rank"] <= r["rank"] <= r["worst_rank"] for r in rice["ranked"])


def test_cli(capsys, tmp_path):
    assert pz.main([str(CAND), "--method", "rice", "--method", "wsjf"]) == 0
    out = capsys.readouterr().out
    assert "disagree" in out and "KST-121" in out
    assert pz.main([str(CAND), "--method", "ice", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)[0]["method"] == "ice"
    bad = tmp_path / "b.csv"
    bad.write_text("key,item,reach_accounts_per_quarter,impact,confidence_pct,effort_person_months\nA,x,1,1,50,0\n")
    assert pz.main([str(bad)]) == 1


def test_report_shows_the_inputs(capsys):
    assert pz.main([str(CAND), "--method", "rice", "--method", "wsjf"]) == 0
    table = capsys.readouterr().out.split("## Inputs behind the scores")[1]
    assert "| Key | Reach | Impact | Confidence % | Effort | Business value | Time criticality | Risk reduction | Job size |" in table
    assert "| KST-170 | 80 | 1 | 80 | 1.5 | 8 | 13 | 3 | 3 |" in table
    assert next(line for line in table.splitlines() if line.startswith("| KST-182")).split(" | ")[4] == "missing"
    assert pz.main([str(CAND), "--method", "rice"]) == 0
    assert "Job size" not in capsys.readouterr().out       # only the inputs of the methods asked for
