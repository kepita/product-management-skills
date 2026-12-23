"""Tests for portfolio_mix.py. Run with: python -m pytest skills/portfolio-allocation/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import portfolio_mix as pm  # noqa: E402

FIX = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "finance" / "portfolio-2027-draft.csv"
NOW = "engineers_2026+other_people_2026"
NEXT = "engineers_2027_draft+other_people_2027_draft"


def rows():
    import csv
    return list(csv.DictReader(open(FIX, newline="", encoding="utf-8")))


def test_reference_mix_and_capacity():
    r = pm.analyze(rows(), NOW, NEXT, "non_people_k_eur_2026", "non_people_k_eur_2027_draft", capacity=58)
    assert r["total_people_now"] == 52 and r["total_people_next"] == 75 and r["over_capacity_by"] == 17
    assert r["mix"]["core"]["people_now"] == 41 and r["mix"]["unlaunched"]["people_next"] == 14
    assert r["checks"][0].startswith("Next year needs 75 people but capacity is 58")
    text = "\n".join(r["checks"])
    assert "Parts-aware scheduling: unlaunched bet with 6 people next year but no business case" in text
    assert "Kestrel Pay" in text and "differentiated weak" in text
    assert "isn't a separable team" in text


def test_scenario_override():
    r = pm.analyze(rows(), NOW, NEXT, capacity=58, overrides=["kestrel pay=0", "Parts-aware=3"])
    assert r["total_people_next"] == 75 - 8 - 3 and r["over_capacity_by"] == 6
    with pytest.raises(ValueError):
        pm.analyze(rows(), NOW, NEXT, overrides=["no such bet=2"])


def test_unknown_stage_and_missing_owner():
    data = [{"bet": "X", "stage": "moonshot", "owner": "", "team": "", "p": "2", "q": "3"}]
    r = pm.analyze(data, "p", "q")
    text = "\n".join(r["checks"])
    assert "unknown stage 'moonshot'" in text and "X: no owner" in text and "no team named" in text


def test_cli(capsys, tmp_path):
    assert pm.main([str(FIX), "--people-now", NOW, "--people-next", NEXT, "--capacity", "58", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["over_capacity_by"] == 17
    assert pm.main([str(FIX), "--people-now", "missing_col", "--people-next", NEXT]) == 1
    assert pm.main([str(tmp_path / "none.csv"), "--people-now", "a", "--people-next", "b"]) == 1
