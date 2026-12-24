"""Tests for plan_reconcile.py. Run with: python -m pytest skills/annual-planning/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import plan_reconcile as pr  # noqa: E402

ASKS = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "confluence" / "2027-planning-asks.csv"


def rows():
    return list(csv.DictReader(open(ASKS, newline="", encoding="utf-8")))


def test_reference_draft_rank():
    r = pr.reconcile(rows(), 58, "draft_rank")
    assert r["asked"] == 75 and r["over_by"] == 17 and r["funded"] == 58
    funded = {a["initiative"]: a["funded"] for a in r["initiatives"]}
    assert funded["Cloud, data, CI and security"] == 0          # skipped at the line
    assert funded["Parts-aware scheduling"] == 6                 # a later, smaller ask still fits
    assert funded["Kestrel Pay"] == 0
    text = "\n".join(r["dependency_problems"])
    assert "Platform: identity service" in text and "no team has asked to fund" in text
    assert "ARR €34M" in r["goals_without_funding"]


def test_overrides_partial_and_broken_dependency():
    r = pr.reconcile(rows(), 58, "draft_rank", overrides=["Parts-aware=0", "Kestrel Pay=0", "Scheduling engine performance=0"])
    text = "\n".join(r["dependency_problems"])
    assert "Smart rescheduling rollout" in text and "below the cut line" in text
    r2 = pr.reconcile(rows(), 30, "draft_rank", partial=True)
    part = [a for a in r2["initiatives"] if 0 < a["funded"] < a["asked"]]
    assert len(part) == 1 and r2["unallocated"] == 0
    with pytest.raises(ValueError):
        pr.reconcile(rows(), 58, "draft_rank", overrides=["nothing like this=3"])


def test_cli(capsys):
    assert pr.main([str(ASKS), "--capacity", "58", "--rank-column", "draft_rank", "--goal", "NRR 110%", "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert "NRR 110%" in data["goals_without_funding"]
    assert pr.main([str(ASKS), "--capacity", "58", "--rank-column", "nope"]) == 1
