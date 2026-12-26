"""Tests for ab_test.py. Run with: python -m pytest skills/ab-test/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ab_test as ab  # noqa: E402

FIX = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "analytics"


def test_sample_size_known_value():
    # 10% -> 12%, alpha 0.05, power 0.8: about 3,841 per arm (standard formula)
    assert ab.sample_size(0.10, 0.02) == pytest.approx(3841, abs=5)
    assert ab.sample_size(0.10, 0.2, relative=True) == ab.sample_size(0.10, 0.02)
    with pytest.raises(ValueError):
        ab.sample_size(0.5, 0)


def test_two_proportions():
    r = ab.two_proportions(100, 1000, 130, 1000)
    assert r["difference"] == pytest.approx(0.03)
    assert r["p_value"] == pytest.approx(0.034, abs=0.003) and r["significant"]
    assert r["ci_low"] < 0.03 < r["ci_high"]


def test_srm():
    chi, p = ab.srm({"c": 4980, "v": 4410}, {"c": 0.5, "v": 0.5})
    assert chi == pytest.approx(34.6, abs=0.1) and p < 0.001
    assert ab.srm({"c": 5000, "v": 5010}, {"c": 0.5, "v": 0.5})[1] > 0.5


def test_reference_reminder_experiment():
    data = json.loads((FIX / "experiment-reminder-48h.json").read_text())
    r = ab.readout(data, "visits", "no_shows", lower_is_better=True, guardrails=["unsubscribes<=0.005"])
    assert not r["srm"]["mismatch"] and r["reached_planned_sample"]
    assert r["primary"]["p_value"] == pytest.approx(0.019, abs=0.002)
    assert r["guardrails"][0]["within_limit"]
    assert r["verdict"].startswith("win")
    strict = ab.readout(data, "visits", "no_shows", lower_is_better=True, guardrails=["unsubscribes<=0.004"])
    assert "guardrail is breached" in strict["verdict"]


def test_reference_button_experiment_is_invalid():
    data = json.loads((FIX / "experiment-button-label.json").read_text())
    r = ab.readout(data, "recipients", "clicks")
    assert r["srm"]["mismatch"] and r["verdict"].startswith("invalid")


def test_cli(capsys, tmp_path):
    assert ab.main(["plan", "--baseline", "0.056", "--mde", "0.01", "--daily-units", "1000"]) == 0
    assert "units per arm" in capsys.readouterr().out
    assert ab.main(["readout", str(FIX / "experiment-reminder-48h.json"), "--units", "visits", "--metric", "no_shows",
                    "--lower-is-better", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["primary"]["significant"] is True
    assert ab.main(["readout", str(tmp_path / "x.json"), "--units", "a", "--metric", "b"]) == 1
    assert ab.main(["readout", str(FIX / "experiment-reminder-48h.json"), "--units", "visits", "--metric", "no_shows",
                    "--guardrail", "bad guardrail"]) == 1


def test_min_effect_verdicts():
    data = json.loads((FIX / "experiment-voice-reminder.json").read_text())
    plain = ab.readout(data, "visits", "no_shows", lower_is_better=True)
    assert plain["verdict"].startswith("win")
    small = ab.readout(data, "visits", "no_shows", lower_is_better=True, min_effect=0.005)
    assert small["verdict"].startswith("significant but too small")
    unclear = ab.readout(data, "visits", "no_shows", lower_is_better=True, min_effect=0.003)
    assert unclear["verdict"].startswith("significant but unclear")
    reached = ab.readout(data, "visits", "no_shows", lower_is_better=True, min_effect=0.0005)
    assert reached["verdict"].startswith("win")


def test_subtle_srm_is_invalid():
    data = json.loads((FIX / "experiment-installation-details.json").read_text())
    r = ab.readout(data, "bookings", "first_visit_fixes")
    assert r["srm"]["mismatch"] and r["verdict"].startswith("invalid")
