"""Tests for collect_status.py. Run with: python -m pytest skills/stakeholder-update/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import collect_status as cs  # noqa: E402

FIXTURES = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company"

JIRA_CSV = """Issue key,Issue Type,Summary,Status,Sprint,Story Points,Epic Link,Created,Resolved
APP-1,Epic,Checkout revamp,In Progress,,,,01/Oct/26 9:00 AM,
APP-2,Story,Pay with a saved card,Done,APP Sprint 9;APP Sprint 10,5,APP-1,2026-10-02T10:00:00.000+0200,2026-11-20T16:00:00.000+0100
APP-3,Story,Show order summary,In Progress,APP Sprint 10,3,APP-1,05/Nov/26 9:00 AM,
APP-4,Bug,Total rounds wrongly,Closed,APP Sprint 10,,APP-1,18/Nov/26 2:00 PM,19/Nov/26 3:30 PM
APP-5,Story,Apple Pay,Blocked,APP Sprint 10,8,APP-1,10/Nov/26 9:00 AM,
APP-6,Story,Gift cards,To Do,,2,,21/Nov/26 9:00 AM,
"""

GIT_LOG = """# acme/web: git log v1..main
aaa1111 2026-11-19 Dev One fix(cart): round totals correctly (APP-4)
bbb2222 2026-11-20 Dev One Merge pull request #12 from acme/feature/APP-3-summary
ccc3333 2026-11-20 Dev Two feat(cart): order summary (APP-3)
ddd4444 2026-11-21 Dev Two chore: bump eslint
eee5555 2026-11-22 Dev Two feat: loyalty points (APP-77)
fff6666 2026-10-01 Dev One feat: old work (APP-2)
"""


def write_inputs(tmp_path):
    jira = tmp_path / "jira.csv"
    jira.write_text(JIRA_CSV)
    log = tmp_path / "web.txt"
    log.write_text(GIT_LOG)
    prs = tmp_path / "prs.json"
    prs.write_text(json.dumps({"_comment": "x", "acme/web": [
        {"number": 12, "title": "Order summary", "headRefName": "feature/APP-3-summary",
         "mergedAt": "2026-11-20T10:00:00Z", "url": "https://github.com/acme/web/pull/12"},
        {"number": 13, "title": "Bump eslint", "headRefName": "chore/eslint",
         "mergedAt": "2026-11-21T10:00:00Z", "url": "https://github.com/acme/web/pull/13"},
    ]}))
    return jira, log, prs


def test_date_formats():
    assert cs.parse_date("04/Dec/26 3:12 PM") == date(2026, 12, 4)
    assert cs.parse_date("2026-12-04T15:12:00.000+0100") == date(2026, 12, 4)
    assert cs.parse_date("2026-12-04") == date(2026, 12, 4)
    assert cs.parse_date("") is None and cs.parse_date("someday") is None


def test_sprint_epic_and_period_facts(tmp_path):
    jira, log, prs = write_inputs(tmp_path)
    repo, commits = cs.read_git_log(log)
    report = cs.collect(cs.read_jira(jira), [(repo, commits)], cs.read_prs(prs),
                        since=date(2026, 11, 18), until=date(2026, 11, 22), sprint="APP Sprint 10")
    sprint = report["sprint"]
    assert (sprint["items"], sprint["items_done"]) == (4, 2)
    assert (sprint["points_committed"], sprint["points_done"]) == (16, 5)
    assert sprint["unestimated_items"] == ["APP-4"]
    assert [i["key"] for i in sprint["not_done"]] == ["APP-3", "APP-5"]
    assert [i["key"] for i in report["jira"]["resolved_in_period"]] == ["APP-2", "APP-4"]
    assert [i["key"] for i in report["jira"]["added_in_period"]] == ["APP-4", "APP-6"]
    assert [i["key"] for i in report["jira"]["blocked"]] == ["APP-5"]
    [epic] = report["epics"]
    assert (epic["key"], epic["items"], epic["items_done"], epic["points_total"], epic["points_done"]) == \
        ("APP-1", 4, 2, 16, 5)


def test_github_counts_and_reconciliation(tmp_path):
    jira, log, prs = write_inputs(tmp_path)
    repo, commits = cs.read_git_log(log)
    assert repo == "acme/web"
    report = cs.collect(cs.read_jira(jira), [(repo, commits)], cs.read_prs(prs),
                        since=date(2026, 11, 18), until=date(2026, 11, 22))
    gh = report["github"]["acme/web"]
    assert gh["commits"] == 4  # the merge commit and the October commit are excluded
    assert gh["merge_commits"] == [12]
    assert [p["number"] for p in gh["merged_prs"]] == [12, 13]
    rec = report["reconciliation"]
    assert [i["key"] for i in rec["code_merged_but_jira_not_done"]] == ["APP-3"]
    assert [i["key"] for i in rec["keys_not_in_jira_data"]] == ["APP-77"]
    assert any("bump eslint" in c for c in rec["changes_without_jira_key"])
    assert any("#13" in c for c in rec["changes_without_jira_key"])


def test_custom_done_statuses(tmp_path):
    jira, _, _ = write_inputs(tmp_path)
    report = cs.collect(cs.read_jira(jira), [], {}, sprint="APP Sprint 10", done_statuses=["Done"])
    assert report["sprint"]["items_done"] == 1  # "Closed" no longer counts


def test_cli_markdown_and_json(tmp_path, capsys):
    jira, log, prs = write_inputs(tmp_path)
    assert cs.main(["--jira", str(jira), "--git-log", str(log), "--since", "2026-11-18",
                    "--until", "2026-11-22", "--sprint", "APP Sprint 10"]) == 0
    out = capsys.readouterr().out
    assert "Points: 5 done of 16 committed" in out
    assert "#12 (from merge commits)" in out
    assert "APP-77" in out
    assert cs.main(["--jira", str(jira), "--prs", str(prs), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["github"]["acme/web"]["merged_prs"][0]["number"] == 12


def test_missing_input_fails_cleanly(tmp_path, capsys):
    assert cs.main(["--jira", str(tmp_path / "nope.csv")]) == 1
    assert "Could not read" in capsys.readouterr().err


def test_reference_company_canonical_facts():
    """The facts in fixtures/reference-company/README.md must come out of the data."""
    jira = cs.read_jira(FIXTURES / "jira" / "KST-issues.csv")
    logs = [cs.read_git_log(FIXTURES / "github" / f) for f in ("git-log-portal.txt", "git-log-dispatch-web.txt")]
    prs = cs.read_prs(FIXTURES / "github" / "pull-requests.json")
    report = cs.collect(jira, logs, prs, since=date(2026, 11, 25), until=date(2026, 12, 8), sprint="KST Sprint 48")
    assert (report["sprint"]["points_committed"], report["sprint"]["points_done"]) == (42, 21)
    assert {"KST-115", "KST-142"} <= {i["key"] for i in report["sprint"]["not_done"]}
    assert [i["key"] for i in report["jira"]["blocked"]] == ["KST-121"]
    merged_open = {i["key"] for i in report["reconciliation"]["code_merged_but_jira_not_done"]}
    assert "KST-119" in merged_open
    assert [i["key"] for i in report["reconciliation"]["keys_not_in_jira_data"]] == ["KST-999"]
