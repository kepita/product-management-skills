#!/usr/bin/env python3
"""Meeting load from a recurring-meeting inventory, with scenarios.

Input: a CSV with columns meeting, cadence (weekly, biweekly, monthly), duration_min, attendees
(names or roles separated by ";"), owner, purpose, has_written_output (yes/no).

  python scripts/meeting_load.py meetings.csv [--max-hours 10] [--drop "Weekly status email"]
      [--set "Monday product sync=30"] [--format json]

Reports total person-hours a week, hours per person a week (monthly meetings count as 12/52 of
a week), people above --max-hours, the meetings with the most person-hours, and meetings with no
written output. --drop removes a meeting and --set changes its duration (repeatable), to compare
scenarios against the current load. It counts time only; it doesn't judge people.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

PER_WEEK = {"weekly": 1.0, "biweekly": 0.5, "fortnightly": 0.5, "monthly": 12 / 52, "daily": 5.0}


def load(rows, drops=(), sets=()) -> OrderedDict:
    drops = [d.lower() for d in drops]
    durations = {k.lower(): float(v) for k, v in (s.rsplit("=", 1) for s in sets)}
    people = defaultdict(float)
    meetings = []
    for r in rows:
        name = r["meeting"].strip()
        if any(d in name.lower() for d in drops):
            continue
        freq = PER_WEEK.get(r["cadence"].strip().lower())
        if freq is None:
            raise ValueError(f"{name}: unknown cadence '{r['cadence']}'")
        dur = next((v for k, v in durations.items() if k in name.lower()), float(r["duration_min"]))
        attendees = [a.strip() for a in r["attendees"].split(";") if a.strip()]
        hours = dur / 60 * freq
        for a in attendees:
            people[a] += hours
        meetings.append(OrderedDict(meeting=name, attendees=len(attendees), hours_per_week_each=round(hours, 2),
                                    person_hours_per_week=round(hours * len(attendees), 2),
                                    written_output=r.get("has_written_output", "").strip().lower() in ("yes", "y", "true")))
    return OrderedDict(person_hours_per_week=round(sum(m["person_hours_per_week"] for m in meetings), 1),
                       per_person=OrderedDict(sorted(((k, round(v, 2)) for k, v in people.items()), key=lambda kv: -kv[1])),
                       meetings=sorted(meetings, key=lambda m: -m["person_hours_per_week"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--max-hours", type=float, default=10)
    parser.add_argument("--drop", action="append", default=[])
    parser.add_argument("--set", action="append", default=[], dest="sets")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or not {"meeting", "cadence", "duration_min", "attendees"} <= set(rows[0]):
            raise ValueError("the CSV needs meeting, cadence, duration_min and attendees columns")
        now = load(rows)
        res = OrderedDict(current=now)
        if args.drop or args.sets:
            res["scenario"] = load(rows, args.drop, args.sets)
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    def block(title, r):
        over = [(k, v) for k, v in r["per_person"].items() if v > args.max_hours]
        out = [f"## {title}", "", f"Total: **{r['person_hours_per_week']} person-hours a week** in recurring meetings.", "",
               "| Person | Hours a week |", "|---|---|"] + [f"| {k} | {v} |" for k, v in list(r["per_person"].items())[:10]]
        out += ["", f"Above {args.max_hours:g} hours a week: " + (", ".join(f"{k} ({v})" for k, v in over) if over else "nobody") + ".", "",
                "| Meeting | Attendees | Person-hours a week | Written output |", "|---|---|---|---|"]
        out += [f"| {m['meeting']} | {m['attendees']} | {m['person_hours_per_week']} | {'yes' if m['written_output'] else '**no**'} |" for m in r["meetings"]]
        return out
    lines = ["# Meeting load", ""] + block("Current", res["current"])
    if "scenario" in res:
        lines += [""] + block("Scenario", res["scenario"])
        lines += ["", f"Saving: {round(res['current']['person_hours_per_week'] - res['scenario']['person_hours_per_week'], 1)} person-hours a week."]
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
