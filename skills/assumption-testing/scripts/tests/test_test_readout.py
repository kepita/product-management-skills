"""Tests for test_readout.py. Run with: python -m pytest skills/assumption-testing/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import test_readout as tr  # noqa: E402


def test_wilson_known_values():
    low, high = tr.wilson(18, 120, 0.95)
    assert low == pytest.approx(0.0969, abs=0.001) and high == pytest.approx(0.2250, abs=0.001)
    assert tr.wilson(0, 10, 0.9)[0] == 0.0
    assert tr.wilson(10, 10, 0.9)[1] == 1.0


def test_verdicts():
    assert tr.readout("A", 30, 100, 0.10)["verdict"] == "pass"
    assert tr.readout("B", 2, 100, 0.10)["verdict"] == "fail"
    r = tr.readout("C", 3, 20, 0.10)
    assert r["verdict"] == "inconclusive" and r["trials_needed_at_this_rate"] > 20


def test_plan_monotonic_and_consistent():
    n = tr.plan(0.20, 0.10, 0.9)
    assert n == 25                                    # hand-checked: Wilson lower bound 10.09% at 5 of 25
    assert tr.readout("check", round(0.2 * n), n, 0.10)["verdict"] == "pass"
    assert tr.plan(0.15, 0.10) > n                    # closer to the threshold needs more
    assert tr.plan(0.10, 0.10) is None


def test_invalid():
    with pytest.raises(ValueError):
        tr.wilson(5, 0)
    with pytest.raises(ValueError):
        tr.wilson(11, 10)
    with pytest.raises(ValueError):
        tr.z_value(1.2)


def test_cli(tmp_path, capsys):
    assert tr.main(["readout", "--name", "Fake door", "--successes", "18", "--trials", "120", "--threshold", "0.1"]) == 0
    assert "| Fake door | 18 of 120 | 15.0% |" in capsys.readouterr().out
    path = tmp_path / "tests.csv"
    path.write_text("name,successes,trials,threshold\nPilot sign-up,4,12,0.5\nPay intent,9,10,0.5\n")
    assert tr.main(["readout", "--csv", str(path), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert [d["verdict"] for d in data] == ["inconclusive", "pass"]
    assert tr.main(["plan", "--expected", "0.2", "--threshold", "0.1"]) == 0
    assert "trials" in capsys.readouterr().out
    assert tr.main(["readout", "--successes", "5", "--trials", "0", "--threshold", "0.1"]) == 1
