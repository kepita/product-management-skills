"""Tests for sunset_impact.py. Run with: python -m pytest skills/deprecation-and-sunset/scripts/tests"""
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sunset_impact as si  # noqa: E402

FIX = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company"
USAGE = FIX / "ops" / "planner-classic" / "usage-last-90-days.csv"
ACC = FIX / "finance" / "accounts-2026.csv"


def test_reference_impact():
    r = si.impact(si.read(USAGE), si.read(ACC), contracts=["Rijnmond Facilitair=guaranteed until 2027-12-31"], shutdown=date(2027, 2, 26))
    assert r["accounts"] == 31 and r["heavy_accounts"] == 13
    assert 3_000_000 < r["arr"] < 3_800_000
    rij = [h for h in r["heavy_users"] if h["account"] == "Rijnmond Facilitair"][0]
    assert rij["contract"] and rij["reason"] == "prints the A3 day sheet"
    assert set(r["by_segment"]) == {"Enterprise", "Mid-market", "Small"}


def test_unknown_account(tmp_path):
    u = tmp_path / "u.csv"
    u.write_text("account,share_of_planning_sessions_in_classic_pct\nNobody BV,50\n")
    with pytest.raises(ValueError):
        si.impact(si.read(u), si.read(ACC))


def test_timeline():
    t = si.timeline(date(2027, 2, 26), date(2027, 2, 1))
    assert not t["feasible"] and date.fromisoformat(t["earliest_shutdown_with_full_timeline"]).weekday() < 5
    ok = si.timeline(date(2027, 6, 30), date(2027, 2, 1))
    assert ok["feasible"] and ok["steps"][0]["label"] == "T-90"
    assert all(date.fromisoformat(s["date"]).weekday() < 5 for s in ok["steps"][:-1])


def test_cli(capsys):
    assert si.main(["impact", str(USAGE), "--accounts", str(ACC)]) == 0
    assert "Sunset impact" in capsys.readouterr().out
    assert si.main(["timeline", "--shutdown", "2027-02-26", "--today", "2027-02-01"]) == 0
