"""Tests for pricing_research.py. Run with: python -m pytest skills/pricing-and-packaging/scripts/tests"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pricing_research as pr  # noqa: E402

FIX = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company"
SURVEY = FIX / "market" / "pricing-survey-2026.csv"
ACCOUNTS = FIX / "finance" / "accounts-2026.csv"


def test_crossing():
    assert pr.crossing([0, 1, 2], [1.0, 0.5, 0.0], [0.0, 0.5, 1.0]) == 1
    assert pr.crossing([0, 1, 2], [1.0, 0.8, 0.6], [0.0, 0.2, 0.4]) is None


def test_reference_survey():
    rows = pr.read(SURVEY)
    vw = pr.van_westendorp(rows)
    assert vw["respondents"] == 118
    assert vw["pmc"] < vw["opp"] < vw["ipp"] < vw["pme"]
    assert 13 < vw["pme"] < 15                       # the proposed €15 sits at or above the top of the range
    gg = pr.gabor_granger(rows, seats=8000)
    assert gg["revenue_maximizing_price"] == 10
    shares = [p["share_yes"] for p in gg["prices"]]
    assert shares == sorted(shares, reverse=True)
    assert gg["prices"][0]["annual_revenue_low"] == pytest.approx(gg["prices"][0]["annual_revenue_high"] / 2, abs=1)


def test_reference_price_change():
    rows = pr.read(ACCOUNTS)
    r = pr.price_change(rows, "Pro", 229, date(2027, 1, 4))
    assert r["accounts"] == 187 and r["locked_accounts"] > 0
    assert 0.06 < r["uplift_pct"] < 0.07
    assert r["uplift_this_year"] < r["full_year_uplift"]
    for i in r["largest_increases"]:
        assert i["effective"] >= "2027-04-01"         # never inside the 90-day notice period
    locked = [i for i in r["largest_increases"] if i["locked_until"]]
    assert all(i["effective"] > i["locked_until"] for i in locked)


def test_cli(capsys, tmp_path):
    assert pr.main(["vw", str(SURVEY), "--segment", "Enterprise", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["respondents"] == 18
    assert pr.main(["gg", str(SURVEY), "--segment", "Nobody"]) == 1
    assert pr.main(["change", str(ACCOUNTS), "--plan", "Platinum", "--new-list", "300", "--as-of", "2027-01-04"]) == 1
