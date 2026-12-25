"""Tests for backlog_health.py. Run with: python -m pytest skills/backlog-management/scripts/tests"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import backlog_health as bh  # noqa: E402

JIRA = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "jira"


def rows(name):
    return list(csv.DictReader(open(JIRA / name, newline="", encoding="utf-8")))


def test_dates_and_words():
    assert bh.parse_date("07/Dec/26 4:55 PM") == date(2026, 12, 7)
    assert bh.parse_date("10/Oct/26") == date(2026, 10, 10)
    assert bh.parse_date("2026-12-01") == date(2026, 12, 1)
    assert bh.words("Display technician picture on the portal") == {"show", "technician", "photo", "portal"}


def test_reference_backlog():
    r = bh.audit(rows("KST-backlog-export.csv"), date(2026, 12, 23), rows("KST-issues.csv"))
    f = r["findings"]
    assert r["open"] == 28 and r["high_priority_share"] == 0.5
    assert any(x.startswith("KST-147") for x in f["stuck"])
    assert {x.split(" ")[0] for x in f["oversized"]} == {"KST-145", "KST-146"}
    dups = "\n".join(f["duplicate"])
    assert "KST-164" in dups and "KST-163" in dups and "Done" in dups
    assert "KST-172" in dups and "KST-173" in dups
    assert "KST-140" not in dups                      # epics are not compared
    assert any(x.startswith("KST-174") for x in f["stale"])
    assert "KST-143 Dispatcher accepts a suggestion in one click" not in f["no-criteria"]


def test_cli(capsys, tmp_path):
    assert bh.main([str(JIRA / "KST-backlog-export.csv"), "--as-of", "2026-12-23", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["open"] == 28
    bad = tmp_path / "x.csv"
    bad.write_text("a,b\n1,2\n")
    assert bh.main([str(bad)]) == 1
