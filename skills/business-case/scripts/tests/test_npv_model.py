"""Tests for npv_model.py. Run with: python -m pytest skills/business-case/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import npv_model as nm  # noqa: E402

EXAMPLE = Path(__file__).resolve().parents[2] / "assets" / "model-input-example.json"

YEARLY = {
    "name": "Textbook", "period": "year", "periods": 3, "discount_rate_annual": 0.10,
    "items": [
        {"name": "Build", "type": "cost", "amount": 100, "start": 1, "end": 1, "source": "estimate"},
        {"name": "Savings", "type": "benefit", "amount": 60, "start": 2, "end": 3, "source": "estimate"},
    ],
}


def test_textbook_npv_irr_payback():
    res = nm.evaluate(nm.load_model(YEARLY))
    base = res["scenarios"]["base"]
    assert base["npv"] == pytest.approx(3.76, abs=0.01)
    assert base["irr_annual"] == pytest.approx(0.1307, abs=0.0005)
    assert base["roi"] == pytest.approx(0.2)
    assert base["payback_period"] == 3
    assert base["discounted_payback_period"] == 3
    assert base["yearly_net"] == [-100, 60, 60]


def test_default_scenarios_and_order():
    res = nm.evaluate(nm.load_model(YEARLY))
    assert list(res["scenarios"]) == ["pessimistic", "base", "optimistic"]
    pess = res["scenarios"]["pessimistic"]
    assert pess["total_cost"] == 125 and pess["total_benefit"] == 60
    assert pess["npv"] < 0 and pess["payback_period"] is None


def test_monthly_rate_and_ramp():
    model = nm.load_model({"period": "month", "periods": 12, "discount_rate_annual": 0.12,
                           "items": [{"name": "Adoption", "type": "benefit", "amount": 100, "start": 1, "ramp_periods": 4}]})
    assert nm.item_flows(model["items"][0], 12)[:5] == [25, 50, 75, 100, 100]
    assert nm.periodic_rate(0.12, "month") == pytest.approx(0.009489, abs=1e-6)


def test_sensitivity_break_even_and_unsourced():
    data = json.loads(json.dumps(YEARLY))
    data["items"].append({"name": "Run cost", "type": "cost", "amount": 5, "start": 2})
    res = nm.evaluate(nm.load_model(data), sensitivity=0.5)
    top = res["sensitivity"]["items"][0]
    assert top["item"] in ("Build", "Savings") and top["swing"] > 0
    assert res["unsourced_items"] == ["Run cost"]
    be = res["break_even_benefit_multiplier"]
    flows_at_be = nm.net_flows(nm.load_model(data), be, 1.0)
    assert nm.npv(flows_at_be, 0.10) == pytest.approx(0, abs=0.5)


def test_no_sign_change_gives_no_irr():
    res = nm.evaluate(nm.load_model({"period": "year", "periods": 2,
                                     "items": [{"name": "Cost", "type": "cost", "amount": 10}]}))
    assert res["scenarios"]["base"]["irr_annual"] is None
    assert res["scenarios"]["base"]["roi"] == -1


def test_invalid_models():
    with pytest.raises(nm.ModelError):
        nm.load_model({"period": "week", "periods": 3, "items": []})
    with pytest.raises(nm.ModelError):
        nm.load_model({"periods": 3, "items": [{"name": "x", "type": "gain", "amount": 1}]})
    with pytest.raises(nm.ModelError):
        nm.load_model({"periods": 3, "items": [{"name": "x", "type": "cost", "amount": 1, "start": 3, "end": 2}]})


def test_cli_and_example(tmp_path, capsys):
    assert nm.main([str(EXAMPLE)]) == 0
    out = capsys.readouterr().out
    assert "| base |" in out and "Sensitivity" in out and "Break-even" in out
    assert nm.main([str(EXAMPLE), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert set(data["scenarios"]) == {"pessimistic", "base", "optimistic"}
    bad = tmp_path / "bad.json"
    bad.write_text("{not json")
    assert nm.main([str(bad)]) == 1
