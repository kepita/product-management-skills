"""Tests for forecast.py. Run with: python -m pytest skills/delivery-planning/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import forecast as fc  # noqa: E402

TP = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "jira" / "throughput-falcon.csv"


def test_constant_throughput_is_exact():
    r = fc.when([5.0] * 10, 20, date(2027, 1, 4), trials=200)
    assert r["finish"]["p50"] == r["finish"]["p95"] == "2027-01-29"     # 4 weeks, Friday of week 4
    assert fc.when([5.0] * 10, 20, date(2027, 1, 4), trials=50, target=date(2027, 1, 29))["chance_by_target"] == 1.0
    assert fc.when([5.0] * 10, 20, date(2027, 1, 4), trials=50, target=date(2027, 1, 25))["chance_by_target"] == 0.0
    h = fc.howmany([5.0] * 10, date(2027, 1, 4), date(2027, 1, 29), trials=50)
    assert h["weeks"] == 4 and h["at_least"]["p85"] == 20


def test_reference_guided_intake():
    hist = fc.load(TP)
    r = fc.when(hist, 27, date(2027, 1, 4), target=date(2027, 2, 15))
    assert r["finish"]["p50"] <= r["finish"]["p85"] <= r["finish"]["p95"]
    assert 0.3 < r["chance_by_target"] < 0.6
    slower = fc.when(hist, 27, date(2026, 12, 28), scope_growth=0.15, week_factor={date(2026, 12, 28): 0.3}, target=date(2027, 2, 15))
    assert slower["finish"]["p85"] >= r["finish"]["p85"]
    assert fc.when(hist, 27, date(2027, 1, 4), seed=7) == fc.when(hist, 27, date(2027, 1, 4), seed=7)


def test_errors(tmp_path):
    short = tmp_path / "t.csv"
    short.write_text("week_start,items_done\n2026-01-05,3\n2026-01-12,4\n")
    with pytest.raises(ValueError):
        fc.load(short)
    assert fc.main(["when", str(short), "--items", "5", "--start", "2027-01-04"]) == 1
    assert fc.main(["howmany", str(TP), "--start", "2027-02-01", "--end", "2027-01-01"]) == 1


def test_cli(capsys):
    assert fc.main(["when", str(TP), "--items", "27", "--start", "2027-01-04", "--format", "json"]) == 0
    assert "p85" in json.loads(capsys.readouterr().out)["finish"]
