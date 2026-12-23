#!/usr/bin/env python3
"""Reconcile bottom-up planning asks with top-down capacity and goals.

Input: a CSV of asks with columns team, initiative, people_asked, depends_on, goal and a rank
column (1 = most important). depends_on names other initiatives as "Team: initiative" or just
"initiative", separated by ";"; anything that matches no ask is reported as a dependency
nobody has asked to fund (external or missing work).

  python scripts/plan_reconcile.py asks.csv --capacity 58 [--rank-column draft_rank]
      [--set "Kestrel Pay=0"] [--set "Smart rescheduling=8"] [--partial] [--goal "ARR €34M" ...]

Funding goes in rank order until capacity runs out (the cut line). With --partial, the
initiative at the cut line gets the remaining people; otherwise it's skipped and later,
smaller asks can still fit. --set changes an ask (0 removes it), to compare scenarios.

Reports: funded and unfunded initiatives, people per team, the cut line, dependency problems
(a funded initiative that depends on an unfunded or unasked one), and people per goal, with
goals that get nobody. Exit 1 if the file can't be read or a flag doesn't match it.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path


def num(text) -> float:
    text = str(text or "").strip()
    return float(text) if text else 0.0


def reconcile(rows, capacity, rank_col="rank", overrides=(), partial=False, goals=()) -> OrderedDict:
    asks = []
    for r in rows:
        asks.append(OrderedDict(team=r.get("team", "").strip(), initiative=r["initiative"].strip(),
                                asked=num(r.get("people_asked")), rank=num(r.get(rank_col)) or 999,
                                depends_on=[d.strip() for d in (r.get("depends_on") or "").split(";") if d.strip()],
                                goals=[g.strip() for g in (r.get("goal") or "").split(";") if g.strip()]))
    for spec in overrides:
        name, _, value = spec.rpartition("=")
        hits = [a for a in asks if name.strip().lower() in a["initiative"].lower()]
        if not name or not hits:
            raise ValueError(f"--set '{spec}': no initiative matches '{name}'")
        for a in hits:
            a["asked"] = float(value)
    left = float(capacity)
    for a in sorted(asks, key=lambda a: a["rank"]):
        if a["asked"] <= 0:
            a["funded"] = 0.0
        elif a["asked"] <= left:
            a["funded"] = a["asked"]
        elif partial and left > 0:
            a["funded"] = left
        else:
            a["funded"] = 0.0
        left -= a["funded"]
    total_asked = sum(a["asked"] for a in asks)

    def find(dep):
        team, _, init = dep.partition(":") if ":" in dep else ("", "", dep)
        init = (init or team).strip().lower()
        return [a for a in asks if init and (init in a["initiative"].lower() or a["initiative"].lower() in init)
                and (not ":" in dep or team.strip().lower() == a["team"].lower())]

    problems = []
    for a in asks:
        if not a["funded"]:
            continue
        for dep in a["depends_on"]:
            hits = find(dep)
            if not hits:
                problems.append(f"{a['initiative']} depends on '{dep}', which no team has asked to fund")
            elif not any(h["funded"] for h in hits):
                problems.append(f"{a['initiative']} depends on '{dep}', which is below the cut line")
            elif any(0 < h["funded"] < h["asked"] for h in hits):
                problems.append(f"{a['initiative']} depends on '{dep}', which is only partly funded")
        if 0 < a["funded"] < a["asked"]:
            problems.append(f"{a['initiative']} is partly funded: {a['funded']:g} of {a['asked']:g} people")
    per_team = defaultdict(lambda: [0.0, 0.0])
    per_goal = defaultdict(lambda: [0.0, 0.0])
    for a in asks:
        per_team[a["team"]][0] += a["asked"]
        per_team[a["team"]][1] += a["funded"]
        for g in a["goals"]:
            per_goal[g][0] += a["asked"]
            per_goal[g][1] += a["funded"]
    for g in goals:
        per_goal.setdefault(g, [0.0, 0.0])
    ordered = sorted(asks, key=lambda a: a["rank"])
    cut = next((a["initiative"] for a in ordered if a["asked"] > 0 and a["funded"] < a["asked"]), None)
    return OrderedDict(capacity=capacity, asked=total_asked, funded=capacity - left, unallocated=left,
                       over_by=max(0.0, total_asked - capacity), cut_line=cut, initiatives=ordered,
                       teams=OrderedDict((t, OrderedDict(asked=v[0], funded=v[1])) for t, v in sorted(per_team.items())),
                       goals=OrderedDict((g, OrderedDict(asked=v[0], funded=v[1])) for g, v in sorted(per_goal.items())),
                       goals_without_funding=[g for g, v in sorted(per_goal.items()) if v[1] == 0],
                       dependency_problems=problems)


def to_md(r) -> str:
    lines = ["# Plan reconciliation", "",
             f"Asked {r['asked']:g} people against capacity {r['capacity']:g} (over by {r['over_by']:g}). "
             f"Funded {r['funded']:g}; unallocated {r['unallocated']:g}." + (f" First initiative below the line: **{r['cut_line']}**." if r["cut_line"] else ""), "",
             "| Rank | Initiative | Team | Asked | Funded |", "|---|---|---|---|---|"]
    for a in r["initiatives"]:
        rank = "" if a["rank"] == 999 else f"{a['rank']:g}"
        lines.append(f"| {rank} | {a['initiative']} | {a['team']} | {a['asked']:g} | {a['funded']:g} |")
    lines += ["", "| Team | Asked | Funded |", "|---|---|---|"] + [f"| {t} | {v['asked']:g} | {v['funded']:g} |" for t, v in r["teams"].items()]
    lines += ["", "| Goal | People asked | People funded |", "|---|---|---|"] + [f"| {g} | {v['asked']:g} | {v['funded']:g} |" for g, v in r["goals"].items()]
    if r["goals_without_funding"]:
        lines += ["", "**Goals with nobody funded:** " + "; ".join(r["goals_without_funding"])]
    if r["dependency_problems"]:
        lines += ["", "## Dependency problems", ""] + [f"- {p}" for p in r["dependency_problems"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--capacity", type=float, required=True)
    parser.add_argument("--rank-column", default="rank")
    parser.add_argument("--set", action="append", default=[], dest="overrides")
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--goal", action="append", default=[])
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or "initiative" not in rows[0] or "people_asked" not in rows[0]:
            raise ValueError("the CSV needs 'initiative' and 'people_asked' columns and at least one row")
        if args.rank_column not in rows[0]:
            raise ValueError(f"rank column '{args.rank_column}' not in the file")
        res = reconcile(rows, args.capacity, args.rank_column, args.overrides, args.partial, args.goal)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't reconcile: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
