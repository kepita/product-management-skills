"""Tests for ai_eval.py. Run with: python -m pytest skills/ai-feature-spec/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ai_eval as ae  # noqa: E402

RES = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "analytics" / "ai-summary-pilot-results.csv"


def test_budget():
    b = ae.budget(2000, 21, 6000, 400, 3, 15, users=1000)
    assert b["cost_per_call"] == pytest.approx(0.024)
    assert b["cost_per_month"] == pytest.approx(1008.0)
    assert b["cost_per_user_per_month"] == pytest.approx(1.008)


def test_score_reference():
    rows = list(csv.DictReader(open(RES, newline="", encoding="utf-8")))
    r = ae.score(rows, 0.9, 8000, ["blamed_named_technician_wrongly", "invented_cause"])
    assert r["cases"] == 40 and r["passed"] == 32
    assert r["latency_p95_ms"] > 8000 and r["bars_met"]["latency"] is False
    assert len(r["zero_tolerance_failures"]["blamed_named_technician_wrongly"]) == 6
    assert not r["by_category"]["mixed causes"]["meets"] and r["by_category"]["traffic"]["meets"]
    assert r["verdict"].startswith("not ready")


def test_all_bars_met():
    rows = [{"case": f"c{i}", "category": "a", "passed": "yes", "latency_ms": "100", "bad": "no"} for i in range(10)]
    assert ae.score(rows, 0.9, 200, ["bad"])["verdict"] == "all bars met"


def test_cli(capsys, tmp_path):
    assert ae.main(["score", str(RES), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["cases"] == 40
    assert ae.main(["score", str(RES), "--zero-tolerance", "nope"]) == 1
    assert ae.main(["budget", "--calls-per-day", "10", "--days", "1", "--input-tokens", "1000", "--output-tokens", "100",
                    "--price-in", "3", "--price-out", "15"]) == 0


V2 = RES.parent / "ai-summary-v2-results.csv"


def test_judge_on_held_out(capsys):
    assert ae.main(["score", str(V2), "--min-pass", "0.9", "--judge-on", "set=held_out", "--format", "json"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert r["cases"] == 20 and r["passed"] == 15 and r["verdict"].startswith("not ready")
    assert r["by_split"]["tuning"]["rate"] == 1.0
    assert ae.main(["score", str(V2), "--min-pass", "0.9", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["pass_rate"] > 0.9
    assert ae.main(["score", str(V2), "--judge-on", "set=nope"]) == 1
