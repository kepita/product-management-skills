"""Tests for feedback_stats.py. Run with: python -m pytest skills/feedback-triage/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feedback_stats as fs  # noqa: E402

FIXTURE = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "feedback" / "feedback-2026-11.csv"

ROWS = [
    ("F-1", "2026-11-30", "Support ticket", "Acme", "Enterprise", "600000", "Reschedule link expired", "link-expired"),
    ("F-2", "2026-12-01", "Support ticket", "Acme", "Enterprise", "600000", "Reschedule link has expired again", "link-expired"),
    ("F-3", "2026-12-02", "Support ticket", "Bolt", "Mid-market", "100000", "Link expired after one hour", "link-expired;portal"),
    ("F-4", "2026-11-10", "NPS comment", "Bolt", "Mid-market", "", "We want SMS reminders. Call me on +31 6 1234 5678", "sms"),
    ("F-5", "2026-11-11", "Sales note", "", "", "", "Mail anna@example.com about SSO", ""),
]


def write(tmp_path, rows=ROWS):
    path = tmp_path / "tagged.csv"
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "date", "source", "customer", "segment", "arr_eur", "text", "tags"])
        w.writerows(rows)
    return path


def test_counts_customers_and_arr(tmp_path):
    res = fs.aggregate(fs.read_items(write(tmp_path)))
    top = res["tags"][0]
    assert top["tag"] == "link-expired" and top["items"] == 3 and top["customers"] == 2
    assert top["arr_affected"] == 700000              # Acme counted once
    assert top["segments"] == {"Enterprise": 2, "Mid-market": 1}
    assert top["first"] == "2026-11-30" and top["last"] == "2026-12-02"
    assert top["weekly"] == {"2026-W49": 3}
    assert res["untagged"] == ["F-5"] and res["tagged_items"] == 4


def test_duplicates_and_contact_details(tmp_path):
    res = fs.aggregate(fs.read_items(write(tmp_path)), similarity=0.7)
    pairs = {tuple(d["items"]): d["similarity"] for d in res["possible_duplicates"]}
    assert ("F-1", "F-2") in pairs and pairs[("F-1", "F-2")] >= 0.7
    assert res["contains_contact_details"] == ["F-4", "F-5"]


def test_missing_tags_column(tmp_path):
    path = tmp_path / "raw.csv"
    path.write_text("id,text\nF-1,hello\n")
    with pytest.raises(ValueError):
        fs.read_items(path)


def test_cli(tmp_path, capsys):
    path = write(tmp_path)
    assert fs.main([str(path)]) == 0
    out = capsys.readouterr().out
    assert "| link-expired | 3 | 2 | €700,000 |" in out and "Redact before sharing" in out
    assert fs.main([str(path), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["total_items"] == 5
    assert fs.main([str(tmp_path / "missing.csv")]) == 1


def test_reference_feedback_needs_tags_first():
    # The raw export has no tags column: the skill tags it before running the script.
    with pytest.raises(ValueError, match="tag the items first"):
        fs.read_items(FIXTURE)
