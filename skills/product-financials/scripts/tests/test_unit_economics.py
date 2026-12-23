"""Tests for unit_economics.py. Run with: python -m pytest skills/product-financials/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import unit_economics as ue  # noqa: E402

PNL = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "finance" / "pnl-2026.csv"


def rows():
    import csv
    return list(csv.DictReader(open(PNL, newline="", encoding="utf-8")))


def test_reference_year():
    p = ue.metrics(rows())["period"]
    assert p["gross_margin"] == pytest.approx(0.78, abs=0.001)
    assert p["net_revenue_retention"] == pytest.approx(1.081, abs=0.002)
    assert p["cac"] == pytest.approx((1640 + 1690 + 1760 + 1820) / 114, abs=0.01)
    assert p["cac_payback_months"] == pytest.approx(16.3, abs=0.1)
    assert p["customer_life_years_used"] == 7.0          # churn ~10.5% → 9.5 years, capped at 7
    assert p["ltv_to_cac"] == pytest.approx(5.14, abs=0.02)
    assert p["arr_growth_annualized"] == pytest.approx(0.453, abs=0.002)


def test_new_business_share_and_cap():
    full = ue.metrics(rows())["period"]
    part = ue.metrics(rows(), share=0.8, max_life=5)["period"]
    assert part["cac"] == pytest.approx(full["cac"] * 0.8, abs=0.01)
    assert part["customer_life_years_used"] == 5
    assert part["ltv_to_cac"] == pytest.approx(full["ltv"] * 5 / 7 / (full["cac"] * 0.8), abs=0.02)


def test_headcount(tmp_path):
    plan = tmp_path / "plan.csv"
    plan.write_text("role,people,start_month,monthly_cost\nEngineer,10,1,10.5\nEngineer,2,4,10.5\nProduct manager,1,7,11\n")
    h = ue.headcount(list(__import__("csv").DictReader(open(plan))))
    assert h["by_role"]["Engineer"]["cost"] == pytest.approx(10 * 10.5 * 12 + 2 * 10.5 * 9)
    assert h["by_quarter"][0] == pytest.approx(10 * 10.5 * 3)
    assert h["total"] == pytest.approx(1260 + 189 + 66)
    assert h["run_rate_next_year"] == pytest.approx((12 * 10.5 + 11) * 12)


def test_cli(capsys, tmp_path):
    assert ue.main(["saas", str(PNL), "--quarters", "2026-Q1,2026-Q2", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["quarters"] == ["2026-Q1", "2026-Q2"]
    assert ue.main(["saas", str(PNL), "--quarters", "2030-Q1"]) == 1
    bad = tmp_path / "bad.csv"
    bad.write_text("quarter,revenue\n2026-Q1,10\n")
    assert ue.main(["saas", str(bad)]) == 1
    plan = tmp_path / "p.csv"
    plan.write_text("role,people,start_month,monthly_cost\nEngineer,1,13,10\n")
    assert ue.main(["headcount", str(plan)]) == 1
