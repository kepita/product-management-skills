#!/usr/bin/env python3
"""Health audit of a backlog exported from Jira (CSV), or any tracker with similar columns.

Columns used when present: Issue key, Issue Type, Summary, Status, Priority, Created, Updated,
Story Points, Epic Link (or Parent), Description, Sprint. Jira date formats ("07/Dec/26 4:55 PM")
and ISO dates both work.

  python scripts/backlog_health.py backlog.csv --as-of 2026-12-23
      [--compare done-items.csv] [--stale-days 90] [--stuck-days 14] [--max-points 8] [--format json]

Checks for open items (not Done, Closed or Resolved):
  stale         not updated for --stale-days
  stuck         In Progress (or In Review) but not updated for --stuck-days
  oversized     stories above --max-points
  unestimated   stories without points
  no-criteria   stories whose description has no acceptance criteria ("Given" or "Acceptance criteria")
  no-epic       stories and bugs without an epic or parent
  duplicate     summaries that look alike (word overlap, with a few synonyms), also against
                --compare (e.g. done items, to find work already done); epics are not compared
and for the backlog as a whole: the share of open items at High or Highest priority (above
30% means priority has stopped meaning anything), and the age of the oldest items.
It reads only. Standard library only.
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

DONE = {"done", "closed", "resolved", "won't do", "wont do", "cancelled"}
ACTIVE = {"in progress", "in review", "review", "testing"}
STOP = {"a", "an", "the", "of", "to", "for", "in", "on", "and", "or", "with", "by", "at", "from", "as", "is", "be", "can",
        "when", "all", "our", "per", "page", "view"}
SYN = {"picture": "photo", "image": "photo", "photos": "photo", "display": "show", "displays": "show", "shows": "show",
       "visits": "visit", "customers": "customer", "technicians": "technician", "reschedules": "reschedule"}


def col(row: dict, *names) -> str:
    for n in names:
        if n in row and row[n] is not None:
            return row[n].strip()
    return ""


def parse_date(text: str) -> date | None:
    text = (text or "").strip()
    if not text:
        return None
    for fmt in ("%d/%b/%y %I:%M %p", "%d/%b/%y", "%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%d/%m/%Y"):
        try:
            return datetime.strptime(text[:len(text)], fmt).date()
        except ValueError:
            continue
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return None


def words(summary: str) -> set[str]:
    out = set()
    for w in re.findall(r"[a-z0-9]+", summary.lower()):
        w = SYN.get(w, w)
        if w not in STOP and len(w) > 1:
            out.add(w)
    return out


def similar(a: set[str], b: set[str]) -> float:
    if len(a) < 2 or len(b) < 2:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def audit(rows, as_of: date, compare=(), stale_days=90, stuck_days=14, max_points=8.0, dup_threshold=0.66) -> OrderedDict:
    items = []
    for r in rows:
        status = col(r, "Status").lower()
        items.append(dict(key=col(r, "Issue key", "Key", "key"), type=col(r, "Issue Type", "Type").lower(),
                          summary=col(r, "Summary", "summary"), status=status, open=status not in DONE,
                          priority=col(r, "Priority"), created=parse_date(col(r, "Created")), updated=parse_date(col(r, "Updated")),
                          points=col(r, "Story Points", "Points"), epic=col(r, "Epic Link", "Parent", "Parent link"),
                          description=col(r, "Description")))
    findings = OrderedDict((k, []) for k in ("stale", "stuck", "oversized", "unestimated", "no-criteria", "no-epic", "duplicate"))
    open_items = [i for i in items if i["open"]]
    for i in open_items:
        label = f"{i['key']} {i['summary']}"
        upd = i["updated"] or i["created"]
        if upd:
            age = (as_of - upd).days
            if i["status"] in ACTIVE and age > stuck_days:
                findings["stuck"].append(f"{label}: '{i['status']}' but last updated {upd.isoformat()} ({age} days)")
            elif i["status"] not in ACTIVE and age > stale_days:
                findings["stale"].append(f"{label}: last updated {upd.isoformat()} ({age} days)")
        is_story = i["type"] == "story"
        if is_story:
            try:
                pts = float(i["points"]) if i["points"] else None
            except ValueError:
                pts = None
            if pts is None:
                findings["unestimated"].append(label)
            elif pts > max_points:
                findings["oversized"].append(f"{label}: {pts:g} points (split it)")
            if not re.search(r"given\b|acceptance criteria", i["description"], re.I):
                findings["no-criteria"].append(label)
        if i["type"] in ("story", "bug") and not i["epic"]:
            findings["no-epic"].append(label)
    pool = [(i["key"], i["summary"], words(i["summary"]), "backlog") for i in open_items if i["type"] != "epic"]
    others = []
    for r in compare:
        if col(r, "Issue Type", "Type").lower() == "epic":
            continue
        others.append((col(r, "Issue key", "Key", "key"), col(r, "Summary", "summary"), words(col(r, "Summary", "summary")),
                       col(r, "Status") or "other file"))
    seen = set()
    for n, (k1, s1, w1, _) in enumerate(pool):
        for k2, s2, w2, where in pool[n + 1:] + others:
            if k1 == k2 or (k2, k1) in seen:
                continue
            if similar(w1, w2) >= dup_threshold:
                seen.add((k1, k2))
                extra = "" if where == "backlog" else f" (status in other file: {where})"
                findings["duplicate"].append(f"{k1} '{s1}' looks like {k2} '{s2}'{extra}")
    prio = Counter(i["priority"].lower() for i in open_items)
    high = prio.get("highest", 0) + prio.get("high", 0)
    flagged = {f.split(" ")[0] for v in findings.values() for f in v}
    healthy = sum(1 for i in open_items if i["key"] not in flagged)
    oldest = sorted((i for i in open_items if i["created"]), key=lambda i: i["created"])[:3]
    return OrderedDict(as_of=as_of.isoformat(), items=len(items), open=len(open_items),
                       healthy=healthy, healthy_share=round(healthy / len(open_items), 3) if open_items else None,
                       high_priority_share=round(high / len(open_items), 3) if open_items else None,
                       priority_counts=dict(prio), oldest=[f"{i['key']} created {i['created'].isoformat()}" for i in oldest],
                       findings=findings)


def to_md(r) -> str:
    lines = ["# Backlog health", "",
             f"As of {r['as_of']}: {r['open']} open items of {r['items']}; **{r['healthy']} ({r['healthy_share']:.0%}) have no finding**.",
             f"High or Highest priority: {r['high_priority_share']:.0%} of open items" + (" (above 30%: priority has stopped meaning much)." if (r['high_priority_share'] or 0) > 0.3 else "."),
             "Oldest: " + "; ".join(r["oldest"]) + ".", "", "| Check | Items |", "|---|---|"]
    for k, v in r["findings"].items():
        lines.append(f"| {k} | {len(v)} |")
    for k, v in r["findings"].items():
        if v:
            lines += ["", f"## {k}", ""] + [f"- {x}" for x in v]
    return "\n".join(lines) + "\n"


def read(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--compare", type=Path, action="append", default=[])
    parser.add_argument("--stale-days", type=int, default=90)
    parser.add_argument("--stuck-days", type=int, default=14)
    parser.add_argument("--max-points", type=float, default=8)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        rows = read(args.path)
        if not rows or not ({"Summary", "summary"} & set(rows[0])):
            raise ValueError("the CSV needs a Summary column and at least one row")
        other = [r for p in args.compare for r in read(p)]
        res = audit(rows, args.as_of, other, args.stale_days, args.stuck_days, args.max_points)
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't audit: {exc}\n")
        return 1
    print(json.dumps(res, indent=2, default=str) if args.format == "json" else to_md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
