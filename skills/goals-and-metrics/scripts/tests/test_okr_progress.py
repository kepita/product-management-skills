"""Tests for okr_progress.py. Run with: python -m pytest skills/goals-and-metrics/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import okr_progress as op  # noqa: E402

TODAY = date(2026, 12, 10)
# The reference company's Q4 2026 key results (fixtures/reference-company/confluence/q4-2026-okrs.md).
KESTREL = [
    {"objective": "Recover from disruption", "key_result": "KR1 dispatcher minutes per reschedule", "unit": " min",
     "baseline": "11.0", "target": "4.0", "current": "7.5", "measured_at": "2026-12-01", "start": "2026-10-01", "end": "2026-12-31"},
    {"objective": "Recover from disruption", "key_result": "KR2 self-served share", "unit": "%",
     "baseline": "0", "target": "30", "current": "12", "measured_at": "2026-12-01", "start": "2026-10-01", "end": "2026-12-31"},
    {"objective": "Recover from disruption", "key_result": "KR3 no-show rate", "unit": "%",
     "baseline": "6.1", "target": "4.5", "current": "5.6", "measured_at": "2026-12-01", "start": "2026-10-01", "end": "2026-12-31"},
]


def test_kestrel_q4_progress_and_status():
    r = [op.assess(row, TODAY) for row in KESTREL]
    assert [x["progress"] for x in r] == pytest.approx([0.5, 0.4, 0.3125], abs=0.001)
    assert r[0]["elapsed_at_measurement"] == pytest.approx(0.670, abs=0.001)
    assert [x["status"] for x in r] == ["behind", "behind", "off track"]
    assert r[0]["direction"] == "decrease" and r[1]["direction"] == "increase"


def test_rates_and_staleness():
    r = op.assess(KESTREL[1], TODAY)
    assert r["remaining_change"] == 18
    assert r["rate_needed_per_week"] == pytest.approx(18 / 3, abs=0.01)  # 21 days left = 3 weeks
    assert r["rate_so_far_per_week"] == pytest.approx(12 / (61 / 7), abs=0.01)
    assert r["stale"] is False and r["days_since_measurement"] == 9
    assert op.assess(KESTREL[1], date(2026, 12, 20))["stale"] is True


def test_done_and_on_track():
    row = dict(KESTREL[1], current="31")
    assert op.assess(row, TODAY)["status"] == "done"
    row = dict(KESTREL[1], current="18")  # 60% progress at 67% elapsed
    assert op.assess(row, TODAY)["status"] == "on track"


def test_invalid_rows(tmp_path):
    with pytest.raises(op.InputError):
        op.assess(dict(KESTREL[0], target="11.0"), TODAY)
    path = tmp_path / "krs.csv"
    path.write_text("objective,key_result,baseline,target,current,measured_at,start,end\nO,KR,,5,3,2026-12-01,2026-10-01,2026-12-31\n")
    with pytest.raises(op.InputError):
        op.read_rows(path)


def test_cli_csv_and_json(tmp_path, capsys):
    csv_path = tmp_path / "krs.csv"
    header = "objective,key_result,unit,baseline,target,current,measured_at,start,end\n"
    csv_path.write_text(header + "\n".join(",".join(row[k] for k in
                        ["objective", "key_result", "unit", "baseline", "target", "current", "measured_at", "start", "end"])
                        for row in KESTREL) + "\n")
    assert op.main([str(csv_path), "--today", "2026-12-10"]) == 0
    out = capsys.readouterr().out
    assert "**behind**" in out and "**off track**" in out and "Status rule" in out
    json_path = tmp_path / "krs.json"
    json_path.write_text(json.dumps({"key_results": KESTREL}))
    assert op.main([str(json_path), "--today", "2026-12-10", "--format", "json"]) == 0
    assert len(json.loads(capsys.readouterr().out)) == 3
    assert op.main([str(tmp_path / "missing.csv")]) == 1
