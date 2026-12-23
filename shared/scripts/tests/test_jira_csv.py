"""Tests for jira_csv.py. Run with: python -m pytest shared/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import jira_csv as jc  # noqa: E402

GOOD = {
    "defaults": {"epic": "KST-170", "labels": ["guided-intake"], "fix_version": "4.4.0"},
    "items": [
        {"summary": "Choose installation type when reporting a fault", "as_a": "an end customer",
         "i_want": "to pick my installation type first", "so_that": "I'm asked only relevant questions",
         "acceptance_criteria": ["Given I open the booking form, when I start, then I see the installation types",
                                 "Given I pick 'Heat pump', when I continue, then I see the heat-pump questions"],
         "points": 3, "labels": ["portal"]},
        {"summary": "Spike: reuse Field photo storage for portal uploads", "type": "Spike", "points": 2},
    ],
}


def write(tmp_path, data):
    path = tmp_path / "stories.json"
    path.write_text(json.dumps(data))
    return path


def test_valid_export(tmp_path, capsys):
    out = tmp_path / "stories.csv"
    assert jc.main([str(write(tmp_path, GOOD)), "--out", str(out), "--preview", str(tmp_path / "p.md")]) == 0
    rows = list(csv.reader(open(out)))
    assert rows[0] == ["Summary", "Issue Type", "Description", "Epic Link", "Labels", "Labels",
                       "Story Points", "Fix Version/s", "Priority"]
    story = rows[1]
    assert story[1] == "Story" and story[3] == "KST-170" and sorted(story[4:6]) == ["guided-intake", "portal"]
    assert story[2].startswith("As an end customer, I want to pick my installation type first, so that")
    assert "Acceptance criteria:\n* Given I open" in story[2]
    assert rows[2][1] == "Spike" and rows[2][6] == "2"
    assert "0 error(s), 0 warning(s)" in capsys.readouterr().out
    assert "## 1. Choose installation type" in (tmp_path / "p.md").read_text()


def test_parent_column(tmp_path):
    out = tmp_path / "s.csv"
    assert jc.main([str(write(tmp_path, GOOD)), "--out", str(out), "--parent-column", "Parent"]) == 0
    assert next(csv.reader(open(out)))[3] == "Parent"


def test_errors_block_export(tmp_path, capsys):
    bad = {"items": [
        {"summary": "Upload photos"},                               # story without AC
        {"summary": "Upload photos", "acceptance_criteria": ["Given x when y then z"]},  # duplicate
        {"summary": "x" * 300, "type": "Task"},                     # too long
        {"summary": "Estimate", "type": "Task", "points": "big"},   # not a number
    ]}
    out = tmp_path / "s.csv"
    assert jc.main([str(write(tmp_path, bad)), "--out", str(out)]) == 1
    text = capsys.readouterr().out
    assert "needs acceptance criteria" in text and "duplicate summary" in text
    assert "255" in text and "points must be a number" in text
    assert not out.exists()
    assert jc.main([str(write(tmp_path, bad)), "--out", str(out), "--force"]) == 0 and out.exists()


def test_warnings():
    items = [jc.merged(i, {}) for i in [
        {"summary": "Show intake to technician in Field app", "acceptance_criteria": ["Technician sees answers"],
         "points": 13, "epic": "intake"},
        {"summary": "Show intake to technicians in Field app", "acceptance_criteria": ["Given a, when b, then c"],
         "as_a": "a technician", "i_want": "x", "points": 4},
    ]]
    errors, warnings = jc.check(items)
    text = "\n".join(warnings)
    assert errors == []
    assert "isn't in Given/When/Then form" in text
    assert "no 'As a" in text
    assert "consider splitting" in text and "4 points isn't on the usual scale" in text
    assert "doesn't look like a Jira key" in text
    assert "near-duplicate summaries" in text


def test_unreadable_input(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{oops")
    assert jc.main([str(path)]) == 2
