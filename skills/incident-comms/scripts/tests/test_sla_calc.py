"""Tests for sla_calc.py. Run with: python -m pytest skills/incident-comms/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sla_calc as sc  # noqa: E402

MIN = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "ops" / "incident-2027-01-19" / "error-rate-per-minute.csv"
CREDITS = [(99.9, 5), (99.5, 10), (99.0, 25)]


def test_runs_and_threshold():
    rows = [(f"m{i}", r) for i, r in enumerate([0.01, 0.2, 0.2, 0.2, 0.01, 0.3, 0.3, 0.3, 0.3, 0.3, 0.01])]
    r = sc.analyze(rows, 0.05, 5, 1000, 99.9, CREDITS)
    assert r["unavailable_minutes"] == 5 and r["borderline_minutes"] == 3
    assert r["availability_pct"] == 99.5 and r["credit_pct"] == 5
    assert sc.rate("30%") == 0.3 and sc.rate("0.3") == 0.3


def test_reference_incident():
    rows = [(r["minute_cet"], r["dispatch_portal_error_rate"]) for r in csv.DictReader(open(MIN))]
    r = sc.analyze(rows, 0.05, 5, 44640, 99.9, CREDITS)
    assert r["unavailable_minutes"] == 50 and not r["sla_met"] and r["credit_pct"] == 5
    assert [w["minutes"] for w in r["unavailable_windows"]] == [44, 6]
    worse = sc.analyze(rows, 0.05, 5, 44640, 99.9, CREDITS, other=200)
    assert worse["credit_pct"] == 10


def test_cli(capsys):
    assert sc.main([str(MIN), "--credits", "99.9=5,99.5=10,99.0=25", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["availability_pct"] < 99.9
    assert sc.main([str(MIN.parent / "missing.csv")]) == 1
