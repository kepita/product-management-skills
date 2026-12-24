"""Tests for org_metrics.py. Run with: python -m pytest skills/product-org-design/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import org_metrics as om  # noqa: E402

ORG = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "people" / "org-2026.csv"


def rows():
    return list(csv.DictReader(open(ORG, newline="", encoding="utf-8")))


def test_groups():
    assert om.group("Engineering manager") == "engineering"
    assert om.group("Product owner") == "product"
    assert om.group("UX researcher") == "design"
    assert om.group("Data scientist") == "data"
    assert om.group("Design lead") == "leadership"
    assert om.group("Head of Product") == "leadership"


def test_reference_org():
    r = om.analyze(rows(), exclude=["Leadership", "Design"])
    assert r["org"]["people"] == 52 and r["org"]["product"] == 3
    assert r["teams"]["Falcon"]["trio_complete"] and not r["teams"]["Heron"]["trio_complete"]
    text = "\n".join(r["flags"])
    assert "Team Heron: no product manager" in text and "split across locations" in text
    assert "Miguel Santos (Engineering manager): 12 direct reports" in text
    assert "Daan Kuipers (CPO): 2 direct reports, below 3" in text
    assert "Team Leadership" not in text


def test_small_org_and_cli(tmp_path, capsys):
    p = tmp_path / "org.csv"
    p.write_text("person_id,name,role,team,location,manager\n"
                 "A,Ann,Engineering lead,T,X,Z\nB,Bo,Engineer,T,X,A\nC,Cy,Product manager,T,X,Z\nD,Di,Product designer,T,X,Z\n")
    r = om.analyze(list(csv.DictReader(open(p))))
    assert r["teams"]["T"]["trio_complete"] and r["teams"]["T"]["engineers_per_product_person"] == 2.0
    assert om.main([str(p), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["org"]["people"] == 4
    bad = tmp_path / "bad.csv"
    bad.write_text("name,role\nA,B\n")
    assert om.main([str(bad)]) == 1
