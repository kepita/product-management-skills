#!/usr/bin/env python3
"""Team shape, ratios and spans of control from an org chart.

Input: a CSV with columns person_id, name, role, team, location, manager (a person_id, or text
for someone outside the file). Roles are grouped by keywords:
  product       product manager, product owner
  design        designer, researcher
  engineering   engineer, engineering lead, engineering manager, principal, QA, developer
  data          data scientist, data analyst, data engineer
  leadership    CPO, VP, head of, director, design lead (counted as people, not as team roles)

  python scripts/org_metrics.py org.csv [--max-span 8] [--min-span 3] [--max-team 10]
      [--exclude-team Leadership --exclude-team Design] [--format json]

Reports per team: size, engineering, product, design and data people, engineers per product
person, locations and whether the trio (product, design, engineering lead) is complete. Per
manager: number of direct reports. Org-wide: engineers per product person and per designer.
Flags: teams without a product person or a designer, teams split across locations, teams
above --max-team, spans above --max-span or below --min-span. Names are used only to label
managers; no other personal data is read. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

GROUPS = [
    ("leadership", ["cpo", "chief", "vp ", "vice president", "head of", "director", "design lead"]),
    ("product", ["product manager", "product owner"]),
    ("design", ["designer", "researcher"]),
    ("data", ["data scientist", "data analyst", "data engineer", "analyst"]),
    ("engineering", ["engineer", "engineering", "developer", "qa", "principal", "architect", "tester"]),
]
LEADS = ["engineering lead", "engineering manager", "tech lead"]


def group(role: str) -> str:
    r = role.lower() + " "
    for name, keys in GROUPS:
        if any(k in r for k in keys):
            return name
    return "other"


def analyze(rows, max_span=8, min_span=3, max_team=10, exclude=()) -> OrderedDict:
    by_id = {r["person_id"]: r for r in rows}
    teams = defaultdict(list)
    for r in rows:
        teams[r["team"]].append(r)
    team_out, flags = OrderedDict(), []
    excluded = {t.lower() for t in exclude}
    for t in sorted(teams):
        people = teams[t]
        counts = Counter(group(p["role"]) for p in people)
        locs = Counter(p["location"] for p in people)
        has_lead = any(any(k in p["role"].lower() for k in LEADS) for p in people)
        trio = counts["product"] > 0 and counts["design"] > 0 and has_lead
        eng = counts["engineering"] + counts["data"]
        team_out[t] = OrderedDict(size=len(people), engineering=counts["engineering"], data=counts["data"], product=counts["product"],
                                  design=counts["design"], leadership=counts["leadership"],
                                  engineers_per_product_person=None if not counts["product"] else round(eng / counts["product"], 1),
                                  locations=dict(locs), trio_complete=trio, excluded_from_team_checks=t.lower() in excluded)
        if t.lower() in excluded:
            continue
        if not counts["product"]:
            flags.append(f"Team {t}: no product manager or product owner ({eng} engineering and data people)")
        if not counts["design"]:
            flags.append(f"Team {t}: no designer")
        if not has_lead:
            flags.append(f"Team {t}: no engineering lead or manager")
        if len(locs) > 1:
            flags.append(f"Team {t}: split across locations ({', '.join(f'{k} {v}' for k, v in locs.items())})")
        if len(people) > max_team:
            flags.append(f"Team {t}: {len(people)} people, above {max_team}; consider splitting")
    spans = Counter(r["manager"] for r in rows)
    span_out = OrderedDict()
    for mgr, n in spans.most_common():
        label = by_id[mgr]["name"] + f" ({by_id[mgr]['role']})" if mgr in by_id else mgr
        span_out[label] = n
        if mgr in by_id:
            if n > max_span:
                flags.append(f"{label}: {n} direct reports, above {max_span}")
            elif n < min_span:
                flags.append(f"{label}: {n} direct reports, below {min_span}")
    total = Counter(group(r["role"]) for r in rows)
    eng_total = total["engineering"] + total["data"]
    org = OrderedDict(people=len(rows), engineering=total["engineering"], data=total["data"], product=total["product"],
                      design=total["design"], leadership=total["leadership"], other=total["other"],
                      engineers_per_product_person=None if not total["product"] else round(eng_total / total["product"], 1),
                      engineers_per_designer=None if not total["design"] else round(eng_total / total["design"], 1),
                      locations=dict(Counter(r["location"] for r in rows)))
    return OrderedDict(org=org, teams=team_out, spans=span_out, flags=flags)


def to_md(r) -> str:
    o = r["org"]
    lines = ["# Org metrics", "",
             f"{o['people']} people: {o['engineering']} engineering, {o['data']} data, {o['product']} product, {o['design']} design, "
             f"{o['leadership']} leadership. Engineers and data people per product person: {o['engineers_per_product_person']}; "
             f"per designer (incl. researchers): {o['engineers_per_designer']}. Locations: "
             + ", ".join(f"{k} {v}" for k, v in o["locations"].items()) + ".", "",
             "| Team | Size | Eng | Data | Product | Design | Eng per product person | Locations | Trio complete |",
             "|---|---|---|---|---|---|---|---|---|"]
    for t, v in r["teams"].items():
        locs = ", ".join(f"{k} {n}" for k, n in v["locations"].items())
        trio = "n/a" if v["excluded_from_team_checks"] else ("yes" if v["trio_complete"] else "**no**")
        lines.append(f"| {t} | {v['size']} | {v['engineering']} | {v['data']} | {v['product']} | {v['design']} | "
                     f"{v['engineers_per_product_person'] or '–'} | {locs} | {trio} |")
    lines += ["", "| Manager | Direct reports |", "|---|---|"] + [f"| {m} | {n} |" for m, n in r["spans"].items()]
    if r["flags"]:
        lines += ["", "## Flags", ""] + [f"- {f}" for f in r["flags"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--max-span", type=int, default=8)
    parser.add_argument("--min-span", type=int, default=3)
    parser.add_argument("--max-team", type=int, default=10)
    parser.add_argument("--exclude-team", action="append", default=[])
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        need = {"person_id", "name", "role", "team", "location", "manager"}
        if not rows or not need <= set(rows[0]):
            raise ValueError("the CSV needs columns " + ", ".join(sorted(need)))
        res = analyze(rows, args.max_span, args.min_span, args.max_team, args.exclude_team)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't analyze: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
