"""Tests for changelog_build.py. Run with: python -m pytest skills/release-notes/scripts/tests"""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import changelog_build as cb  # noqa: E402

REL = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "release-4.2.0"
KEY = re.compile(r"\b[A-Z][A-Z0-9]+-\d+\b")


def reference():
    commits = cb.parse_git_log((REL / "git-log.txt").read_text(), KEY)
    prs = cb.load_prs(REL / "pull-requests.json")
    jira = list(csv.DictReader(open(REL / "jira-fixversion-4.2.0.csv", newline="", encoding="utf-8")))
    return cb.build(commits, prs, jira, KEY)


def test_parse_git_log():
    c = cb.parse_git_log("## o/r\nabc1234 2026-12-01 Ana de Vries feat(x)!: drop y (ABC-1)\n", KEY)
    assert c[0]["repo"] == "o/r" and c[0]["author"] == "Ana de Vries" and c[0]["keys"] == ["ABC-1"]


def test_reference_release():
    r = reference()
    portal, dispatch, api = (r["repositories"][k] for k in ("kestrel-example/portal", "kestrel-example/dispatch-web", "kestrel-example/public-api"))
    assert api["semver_bump"] == "major" and portal["semver_bump"] == "minor"
    br = api["breaking"][0]
    assert br["keys"] == ["KST-127"] and "technician_id" in br["breaking_note"]
    assert all(e["keys"] != ["KST-127"] for e in api["Added"])
    assert [e["flags"] for e in portal["behind_flag"]] == [["portal_self_reschedule"]]
    assert [e["flags"] for e in dispatch["behind_flag"]] == [["suggestions"]]
    assert all(e["prs"] == sorted(set(e["prs"])) for s in portal.values() if isinstance(s, list) for e in s)
    assert any("date-fns" in e["description"] for e in portal["internal"])
    checks = "\n".join(r["checks"])
    assert "KST-999 is referenced" in checks
    assert "KST-116 has commits" in checks and "In Review" in checks
    assert "KST-124 is in the Jira export but not Done" in checks and "KST-126" in checks
    assert "without a pull request" in checks and "KST-118" in checks


def test_prs_only_and_cli(capsys, tmp_path):
    p = tmp_path / "prs.json"
    p.write_text(json.dumps([{"number": 5, "title": "fix: crash on save (APP-3)", "labels": [], "body": ""}]))
    assert cb.main(["--prs", str(p), "--format", "json"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["repositories"]["(repository)"]["Fixed"][0]["keys"] == ["APP-3"]
    assert cb.main(["--git-log", str(tmp_path / "missing.txt")]) == 1
