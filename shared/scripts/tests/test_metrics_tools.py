"""Tests for metrics_tools.py. Run with: python -m pytest shared/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import metrics_tools as mt  # noqa: E402

FIX = Path(__file__).resolve().parents[3] / "fixtures" / "reference-company" / "analytics"


def test_funnel_order_and_filters():
    rows = [
        {"id": "a", "timestamp": "2026-11-01T10:00", "event": "open", "page": ""},
        {"id": "a", "timestamp": "2026-11-01T10:01", "event": "view", "page": "picker"},
        {"id": "a", "timestamp": "2026-11-01T10:02", "event": "confirm", "page": ""},
        {"id": "b", "timestamp": "2026-11-01T10:00", "event": "open", "page": ""},
        {"id": "b", "timestamp": "2026-11-01T10:01", "event": "view", "page": "expired"},
        {"id": "c", "timestamp": "2026-11-01T10:05", "event": "confirm", "page": ""},   # confirm before open
        {"id": "c", "timestamp": "2026-11-01T10:06", "event": "open", "page": ""},
    ]
    res = mt.funnel(rows, "id", ["open", "view:page=picker", "confirm"])["all"]
    assert [s["ids"] for s in res] == [3, 1, 1]
    assert res[1]["from_previous"] == pytest.approx(1 / 3, abs=1e-3)


def test_funnel_reference_company():
    rows = mt.read_csv(FIX / "portal-events-2026-11.csv")
    res = mt.funnel(rows, "visit_id", ["RescheduleLinkClicked", "portal_page_viewed:page=slot_picker", "reschedule_confirmed"])
    assert [s["ids"] for s in res["all"]] == [640, 410, 212]
    by = mt.funnel(rows, "visit_id", ["RescheduleLinkClicked", "reschedule_confirmed"], by="customer_company")
    assert sum(g[1]["ids"] for g in by.values()) == 212


def test_cohorts_weighting_skips_young_cohorts():
    rows = [{"cohort": "A", "segment": "x", "accounts": "10", "active_m3": "9", "active_m12": "8"},
            {"cohort": "B", "segment": "x", "accounts": "30", "active_m3": "27", "active_m12": ""}]
    res = mt.cohorts(rows, by="segment")
    assert res["weighted"]["x"]["active_m3"] == 0.9
    assert res["weighted"]["x"]["active_m12"] == 0.8        # only cohort A has reached month 12
    assert res["cohorts"][1]["rates"]["active_m12"] is None


def test_retention_matrix():
    rows = [{"id": "a", "d": "2026-01-05"}, {"id": "a", "d": "2026-02-10"}, {"id": "b", "d": "2026-01-20"},
            {"id": "c", "d": "2026-02-01"}, {"id": "c", "d": "2026-03-01"}]
    res = mt.retention(rows, "id", "d")
    assert res["2026-01"]["size"] == 2 and res["2026-01"]["m1"] == 0.5 and res["2026-01"]["m2"] == 0.0
    assert res["2026-02"]["m1"] == 1.0


def test_compare_reference_offline_mode():
    rows = mt.read_csv(FIX / "offline-mode-weekly.csv")
    res = mt.compare(rows, "week_start", date(2026, 11, 18), ["connectivity_tickets", "crash_free_sessions_pct"],
                     ["connectivity_tickets=-50%", "crash_free_sessions_pct>=99.0"], exclude_launch_period=True)
    t = res["metrics"]["connectivity_tickets"]
    assert res["periods_before"] == 7 and res["periods_after"] == 2
    assert t["before_mean"] == pytest.approx(42.57, abs=0.01) and t["after_mean"] == 25.0
    assert t["change_pct"] == pytest.approx(-0.4128, abs=0.001)
    assert [x["met_on_average"] for x in res["targets"]] == [False, False]
    assert "early read" in res["warning"]


def test_compare_bad_target():
    rows = [{"w": "2026-01-05", "m": "1"}, {"w": "2026-01-12", "m": "2"}]
    with pytest.raises(ValueError):
        mt.compare(rows, "w", date(2026, 1, 12), ["m"], ["m lots"])


def test_cli(capsys):
    assert mt.main(["cohorts", str(FIX / "retention-cohorts.csv"), "--by", "segment", "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert set(data["weighted"]) == {"Enterprise", "Mid-market", "Small"}
    assert mt.main(["funnel", str(FIX / "missing.csv"), "--id", "x", "--step", "y"]) == 1
