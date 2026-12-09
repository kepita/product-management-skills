#!/usr/bin/env python3
"""Collect the facts for a stakeholder update from Jira, git and pull requests.

Reads a Jira CSV (a Jira export, or the output of atlassian_fetch.py jira-search),
optional `git log` files and optional pull-request JSON, and reports, for a period:

  - Jira status counts, items resolved and items added in the period
  - sprint commitment: points committed, done and not done (with --sprint)
  - progress per epic (stories and points)
  - blocked items
  - merged pull requests and commits per repository
  - reconciliation between GitHub and Jira: work merged but still open in Jira,
    Jira keys in GitHub that are missing from the Jira data, and changes without a key

Standard library only; no network access. Facts only: no status judgements.

Examples
  python scripts/collect_status.py --jira KST-issues.csv --since 2026-11-25 --until 2026-12-08 \\
      --sprint "KST Sprint 48" --git-log git-log-portal.txt --git-log git-log-dispatch-web.txt \\
      --prs pull-requests.json
  python scripts/collect_status.py --jira issues.csv --epic KST-100 --format json

Input formats
  --jira     CSV with Jira export columns: Issue key, Issue Type, Summary, Status, Sprint,
             Story Points, Epic Link (or Parent), Resolved, Created, Updated, ...
             Dates like "04/Dec/26 3:12 PM", "2026-12-04T15:12:00.000+0100" or "2026-12-04".
             Several sprints in one cell are separated by ";" or ",".
  --git-log  Lines of `git log --date=short --pretty='%h %ad %an %s'`. An optional first
             comment line "# owner/repo: ..." names the repository.
  --prs      JSON list of pull requests (gh pr list --json number,title,mergedAt,headRefName,url)
             or an object mapping "owner/repo" to such lists.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, OrderedDict
from datetime import date, datetime
from pathlib import Path

KEY_RE = re.compile(r"\b([A-Z][A-Z0-9]+-\d+)\b")
MERGE_RE = re.compile(r"\bMerge pull request #(\d+) from (\S+)")
DEFAULT_DONE = ["done", "closed", "resolved", "released"]
DATE_FORMATS = ["%d/%b/%y %I:%M %p", "%d/%b/%y %H:%M", "%d/%b/%Y %I:%M %p", "%Y-%m-%d %H:%M", "%Y-%m-%d"]


# --------------------------------------------------------------------------- parsing

def parse_date(value: str) -> date | None:
    value = (value or "").strip()
    if not value:
        return None
    iso = re.match(r"^(\d{4}-\d{2}-\d{2})T", value)
    if iso:
        return date.fromisoformat(iso.group(1))
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def parse_points(value: str) -> float | None:
    value = (value or "").strip()
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def split_multi(value: str) -> list[str]:
    return [part.strip() for part in re.split(r"[;,]", value or "") if part.strip()]


def read_jira(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    issues = []
    for row in rows:
        key = (row.get("Issue key") or row.get("Key") or "").strip()
        if not key:
            continue
        issues.append({
            "key": key,
            "type": (row.get("Issue Type") or "").strip(),
            "summary": (row.get("Summary") or "").strip(),
            "status": (row.get("Status") or "").strip(),
            "assignee": (row.get("Assignee") or "").strip(),
            "sprints": split_multi(row.get("Sprint", "")),
            "points": parse_points(row.get("Story Points") or row.get("Story point estimate") or ""),
            "epic": (row.get("Epic Link") or row.get("Parent") or row.get("Parent key") or "").strip(),
            "created": parse_date(row.get("Created", "")),
            "resolved": parse_date(row.get("Resolved", "")),
            "updated": parse_date(row.get("Updated", "")),
        })
    return issues


def read_git_log(path: Path) -> tuple[str, list[dict]]:
    repo = path.stem
    commits = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            header = re.match(r"^#\s*([\w.-]+/[\w.-]+)", line)
            if header:
                repo = header.group(1)
            continue
        match = re.match(r"^([0-9a-f]{6,40})\s+(\d{4}-\d{2}-\d{2})\s+(.*)$", line.strip())
        if not match:
            continue
        rest = match.group(3)
        merge = MERGE_RE.search(rest)
        commits.append({
            "hash": match.group(1),
            "date": date.fromisoformat(match.group(2)),
            "text": rest,
            "keys": sorted(set(KEY_RE.findall(rest))),
            "merge_pr": int(merge.group(1)) if merge else None,
        })
    return repo, commits


def read_prs(path: Path) -> dict[str, list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    grouped = {"(unknown repository)": data} if isinstance(data, list) else {
        repo: prs for repo, prs in data.items() if not repo.startswith("_") and isinstance(prs, list)}
    result = {}
    for repo, prs in grouped.items():
        result[repo] = [{
            "number": pr.get("number"),
            "title": pr.get("title", ""),
            "merged": parse_date(pr.get("mergedAt") or ""),
            "url": pr.get("url", ""),
            "keys": sorted(set(KEY_RE.findall(f"{pr.get('title', '')} {pr.get('headRefName', '')}"))),
        } for pr in prs]
    return result


# --------------------------------------------------------------------------- analysis

def in_period(day: date | None, since: date | None, until: date | None) -> bool:
    if day is None:
        return False
    return (since is None or day >= since) and (until is None or day <= until)


def collect(issues, git_logs, prs, since=None, until=None, sprint=None, epics=None, done_statuses=None) -> dict:
    done_set = {s.lower() for s in (done_statuses or DEFAULT_DONE)}
    is_done = lambda issue: issue["status"].lower() in done_set  # noqa: E731
    by_key = {i["key"]: i for i in issues}
    work = [i for i in issues if i["type"].lower() != "epic"]

    report: dict = OrderedDict()
    report["period"] = {"since": since.isoformat() if since else None, "until": until.isoformat() if until else None}
    report["jira"] = OrderedDict()
    report["jira"]["issues"] = len(issues)
    report["jira"]["status_counts"] = dict(Counter(i["status"] for i in work).most_common())
    report["jira"]["resolved_in_period"] = [brief(i) for i in work if is_done(i) and in_period(i["resolved"], since, until)]
    report["jira"]["added_in_period"] = [brief(i) for i in work if in_period(i["created"], since, until)]
    report["jira"]["blocked"] = [brief(i) for i in issues if i["status"].lower() == "blocked"]

    if sprint:
        members = [i for i in work if sprint in i["sprints"]]
        committed = sum(i["points"] or 0 for i in members)
        done = sum(i["points"] or 0 for i in members if is_done(i))
        report["sprint"] = OrderedDict([
            ("name", sprint),
            ("items", len(members)),
            ("items_done", sum(1 for i in members if is_done(i))),
            ("points_committed", num(committed)),
            ("points_done", num(done)),
            ("unestimated_items", [i["key"] for i in members if i["points"] is None]),
            ("not_done", [brief(i) for i in members if not is_done(i)]),
        ])

    epic_keys = epics or sorted({i["epic"] for i in work if i["epic"]})
    report["epics"] = []
    for key in epic_keys:
        children = [i for i in work if i["epic"] == key]
        if not children and key not in by_key:
            continue
        report["epics"].append(OrderedDict([
            ("key", key),
            ("summary", by_key.get(key, {}).get("summary", "")),
            ("status", by_key.get(key, {}).get("status", "")),
            ("items", len(children)),
            ("items_done", sum(1 for i in children if is_done(i))),
            ("points_total", num(sum(i["points"] or 0 for i in children))),
            ("points_done", num(sum(i["points"] or 0 for i in children if is_done(i)))),
            ("open_items", [brief(i) for i in children if not is_done(i)]),
        ]))

    github = OrderedDict()
    github_keys: dict[str, list[str]] = {}
    no_key: list[str] = []
    for repo, commits in git_logs:
        period_commits = [c for c in commits if in_period(c["date"], since, until) or (since is None and until is None)]
        merged_numbers = {c["merge_pr"] for c in period_commits if c["merge_pr"]}
        entry = github.setdefault(repo, OrderedDict(commits=0, merged_prs=[]))
        entry["commits"] += sum(1 for c in period_commits if not c["merge_pr"])
        for commit in period_commits:
            ref = f"{repo}@{commit['hash']}"
            for key in commit["keys"]:
                github_keys.setdefault(key, []).append(ref)
            if not commit["keys"] and not commit["merge_pr"]:
                no_key.append(f"{repo}@{commit['hash']} {commit['text']}")
        entry["merge_commits"] = sorted(merged_numbers)
    for repo, items in prs.items():
        entry = github.setdefault(repo, OrderedDict(commits=0, merged_prs=[]))
        for pr in items:
            if pr["merged"] and (in_period(pr["merged"], since, until) or (since is None and until is None)):
                entry["merged_prs"].append(OrderedDict(number=pr["number"], title=pr["title"], keys=pr["keys"],
                                                       merged=pr["merged"].isoformat(), url=pr["url"]))
                for key in pr["keys"]:
                    github_keys.setdefault(key, []).append(f"{repo}#{pr['number']}")
                if not pr["keys"]:
                    no_key.append(f"{repo}#{pr['number']} {pr['title']}")
    report["github"] = github

    merged_open = []
    unknown = []
    for key, refs in sorted(github_keys.items()):
        issue = by_key.get(key)
        if issue is None:
            unknown.append({"key": key, "seen_in": sorted(set(refs))})
        elif not is_done(issue):
            merged_open.append({**brief(issue), "seen_in": sorted(set(refs))})
    report["reconciliation"] = OrderedDict([
        ("code_merged_but_jira_not_done", merged_open),
        ("keys_not_in_jira_data", unknown),
        ("changes_without_jira_key", sorted(set(no_key))),
    ])
    return report


def brief(issue: dict) -> dict:
    out = OrderedDict(key=issue["key"], summary=issue["summary"], status=issue["status"])
    if issue["points"] is not None:
        out["points"] = num(issue["points"])
    if issue["epic"]:
        out["epic"] = issue["epic"]
    return out


def num(value: float):
    return int(value) if float(value).is_integer() else round(value, 1)


# --------------------------------------------------------------------------- output

def to_markdown(report: dict, sources: list[str]) -> str:
    lines = ["# Status facts", ""]
    period = report["period"]
    lines.append(f"Period: {period['since'] or 'start'} to {period['until'] or 'now'}. Sources: {', '.join(sources)}.")
    lines += ["", "## Jira", ""]
    counts = ", ".join(f"{k}: {v}" for k, v in report["jira"]["status_counts"].items())
    lines.append(f"- Work items by status: {counts}")
    lines.append(f"- Resolved in period: {fmt_items(report['jira']['resolved_in_period'])}")
    lines.append(f"- Added in period: {fmt_items(report['jira']['added_in_period'])}")
    lines.append(f"- Blocked: {fmt_items(report['jira']['blocked'])}")
    if "sprint" in report:
        s = report["sprint"]
        lines += ["", f"## Sprint: {s['name']}", "",
                  f"- Points: {s['points_done']} done of {s['points_committed']} committed; "
                  f"items: {s['items_done']} of {s['items']} done",
                  f"- Not done at the end of the sprint: {fmt_items(s['not_done'])}",
                  f"- Unestimated items: {', '.join(s['unestimated_items']) or 'none'}"]
    if report["epics"]:
        lines += ["", "## Epics", "", "| Epic | Status | Items done | Points done | Open items |", "|---|---|---|---|---|"]
        for e in report["epics"]:
            lines.append(f"| {e['key']} {e['summary']} | {e['status'] or '?'} | {e['items_done']}/{e['items']} | "
                         f"{e['points_done']}/{e['points_total']} | {', '.join(i['key'] for i in e['open_items']) or 'none'} |")
    if report["github"]:
        lines += ["", "## GitHub", ""]
        for repo, g in report["github"].items():
            prs = "; ".join(f"#{p['number']} {p['title']}" for p in g["merged_prs"])
            if not prs and g.get("merge_commits"):
                prs = "#" + ", #".join(str(n) for n in g["merge_commits"]) + " (from merge commits)"
            prs = prs or "none found"
            lines.append(f"- {repo}: {g['commits']} commits (excluding merges); merged pull requests: {prs}")
    rec = report["reconciliation"]
    lines += ["", "## Reconciliation (check these before writing)", ""]
    lines.append("- Code merged but Jira not done: " + (
        "; ".join(f"{i['key']} ({i['status']}) in {', '.join(i['seen_in'])}" for i in rec["code_merged_but_jira_not_done"]) or "none"))
    lines.append("- Keys in GitHub but not in the Jira data: " + (
        "; ".join(f"{i['key']} in {', '.join(i['seen_in'])}" for i in rec["keys_not_in_jira_data"]) or "none"))
    lines.append("- Changes without a Jira key: " + ("; ".join(rec["changes_without_jira_key"]) or "none"))
    return "\n".join(lines) + "\n"


def fmt_items(items: list[dict]) -> str:
    if not items:
        return "none"
    return "; ".join(f"{i['key']} {i['summary']}" + (f" ({i['points']} pts)" if "points" in i else "") for i in items)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--jira", type=Path, required=True, help="Jira CSV (export or atlassian_fetch.py output)")
    parser.add_argument("--git-log", type=Path, action="append", default=[], help="git log file (repeatable)")
    parser.add_argument("--prs", type=Path, action="append", default=[], help="pull-request JSON (repeatable)")
    parser.add_argument("--since", type=date.fromisoformat, help="first day of the period (YYYY-MM-DD)")
    parser.add_argument("--until", type=date.fromisoformat, help="last day of the period (YYYY-MM-DD)")
    parser.add_argument("--sprint", help='sprint name exactly as in Jira, e.g. "KST Sprint 48"')
    parser.add_argument("--epic", action="append", default=[], help="limit epic progress to these keys (repeatable)")
    parser.add_argument("--done-status", action="append", default=[], help="statuses that count as done (repeatable)")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)

    try:
        issues = read_jira(args.jira)
        git_logs = [read_git_log(p) for p in args.git_log]
        prs: dict[str, list[dict]] = {}
        for path in args.prs:
            for repo, items in read_prs(path).items():
                prs.setdefault(repo, []).extend(items)
    except (OSError, json.JSONDecodeError, csv.Error) as exc:
        sys.stderr.write(f"Could not read the inputs: {exc}\n")
        return 1

    report = collect(issues, git_logs, prs, args.since, args.until, args.sprint, args.epic or None,
                     args.done_status or None)
    sources = [args.jira.name] + [p.name for p in args.git_log] + [p.name for p in args.prs]
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        sys.stdout.write(to_markdown(report, sources))
    return 0


if __name__ == "__main__":
    sys.exit(main())
