"""Tests for meeting_load.py. Run with: python -m pytest skills/product-ops/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import meeting_load as ml  # noqa: E402

INV = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "people" / "meeting-inventory.csv"


def rows():
    return list(csv.DictReader(open(INV, newline="", encoding="utf-8")))


def test_reference_load():
    r = ml.load(rows())
    assert 95 < r["person_hours_per_week"] < 110
    assert r["per_person"]["Mira Jansen"] > 10 and r["per_person"]["Joost Bakker"] > 10
    top3 = {m["meeting"]: m for m in r["meetings"][:3]}
    assert "Monday product sync" in top3 and not top3["Monday product sync"]["written_output"]
    assert r["meetings"][0]["meeting"] == "Falcon stand-up"          # daily, 9 people


def test_scenario():
    base = ml.load(rows())
    s = ml.load(rows(), drops=["Weekly status email"], sets=["Monday product sync=30"])
    assert round(base["person_hours_per_week"] - s["person_hours_per_week"], 1) == 8.5
    with pytest.raises(ValueError):
        ml.load([{"meeting": "x", "cadence": "yearly", "duration_min": "60", "attendees": "a"}])


def test_cli(capsys):
    assert ml.main([str(INV), "--drop", "Roadmap review", "--format", "json"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["scenario"]["person_hours_per_week"] < out["current"]["person_hours_per_week"]
