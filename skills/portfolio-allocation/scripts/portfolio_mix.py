#!/usr/bin/env python3
"""Investment mix and health checks for a portfolio of bets.

Input: a bet register CSV, one row per bet. Required columns: bet, stage (core, scaling,
new or unlaunched). Optional columns the checks use: owner, team, depends_on,
business_case, and the bet-filter ratings needle, underserved, differentiated,
capability, purpose (strong, medium, weak or unknown).

People and spend columns are named with flags, and several columns can be added
together with "+":

  python scripts/portfolio_mix.py portfolio.csv \\
      --people-now "engineers_2026+other_people_2026" \\
      --people-next "engineers_2027_draft+other_people_2027_draft" \\
      --spend-now non_people_k_eur_2026 --spend-next non_people_k_eur_2027_draft \\
      --capacity 58 [--set "Kestrel Pay=0" --set "Parts-aware=3"] [--format json]

--set overrides the next-year people for a bet (matched by a case-insensitive part of its
name), to compare scenarios. Output: the mix by stage now and next (people, share, spend),
the change per bet, and checks:
  - next-year people above --capacity, and by how much
  - bets that depend on another team (not separable)
  - new or unlaunched bets without a business case
  - bets without an owner, or without a team while they have people next year
  - weak or unknown bet-filter ratings, per bet
  - unknown stages
Exit 1 if the file can't be read or a flag doesn't match the file. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path

STAGES = ["core", "scaling", "new", "unlaunched"]
FILTER = ["needle", "underserved", "differentiated", "capability", "purpose"]


def value(row: dict, spec: str | None) -> float:
    if not spec:
        return 0.0
    total = 0.0
    for col in spec.split("+"):
        col = col.strip()
        if col not in row:
            raise KeyError(f"column '{col}' not in the file")
        text = (row[col] or "").strip().replace(",", "")
        total += float(text) if text else 0.0
    return total


def analyze(rows, people_now, people_next, spend_now=None, spend_next=None, capacity=None, overrides=()) -> dict:
    over = []
    for spec in overrides:
        name, _, num = spec.rpartition("=")
        if not name:
            raise ValueError(f"--set '{spec}' must look like 'bet name=people'")
        over.append((name.strip().lower(), float(num)))
    bets, checks = [], []
    matched = set()
    for row in rows:
        name = row.get("bet", "").strip()
        stage = (row.get("stage") or "").strip().lower()
        if stage not in STAGES:
            checks.append(f"{name}: unknown stage '{stage}' (use {', '.join(STAGES)})")
        p_now, p_next = value(row, people_now), value(row, people_next)
        for key, num in over:
            if key in name.lower():
                p_next = num
                matched.add(key)
        bets.append(OrderedDict(bet=name, stage=stage, people_now=p_now, people_next=p_next,
                                change=p_next - p_now, spend_now=value(row, spend_now), spend_next=value(row, spend_next)))
        if not (row.get("owner") or "").strip():
            checks.append(f"{name}: no owner")
        if p_next and not (row.get("team") or "").strip():
            checks.append(f"{name}: {p_next:g} people next year but no team named")
        if (row.get("depends_on") or "").strip():
            checks.append(f"{name}: depends on {row['depends_on'].strip()}, so it isn't a separable team")
        if stage in ("new", "unlaunched") and p_next and not (row.get("business_case") or "").strip():
            checks.append(f"{name}: {stage} bet with {p_next:g} people next year but no business case")
        weak = [f"{f} {row[f].strip().lower()}" for f in FILTER if f in row and (row[f] or "").strip().lower() in ("weak", "unknown", "")]
        if weak:
            checks.append(f"{name}: bet filter " + ", ".join(weak))
    for key, _ in over:
        if key not in matched:
            raise ValueError(f"--set: no bet matches '{key}'")
    mix = OrderedDict()
    tot_now = sum(b["people_now"] for b in bets)
    tot_next = sum(b["people_next"] for b in bets)
    for stage in STAGES + sorted({b["stage"] for b in bets} - set(STAGES)):
        group = [b for b in bets if b["stage"] == stage]
        if not group:
            continue
        pn, px = sum(b["people_now"] for b in group), sum(b["people_next"] for b in group)
        mix[stage] = OrderedDict(bets=len(group), people_now=pn, share_now=round(pn / tot_now, 4) if tot_now else None,
                                 people_next=px, share_next=round(px / tot_next, 4) if tot_next else None,
                                 spend_now=sum(b["spend_now"] for b in group), spend_next=sum(b["spend_next"] for b in group))
    result = OrderedDict(total_people_now=tot_now, total_people_next=tot_next, capacity=capacity, mix=mix, bets=bets)
    if capacity is not None:
        gap = tot_next - capacity
        result["over_capacity_by"] = gap
        if gap > 0:
            checks.insert(0, f"Next year needs {tot_next:g} people but capacity is {capacity:g}: {gap:g} over. Choose what not to fund.")
    result["checks"] = checks
    return result


def to_markdown(r: dict) -> str:
    def pct(x):
        return "" if x is None else f"{x:.0%}"
    lines = ["# Portfolio mix", "",
             f"People now: {r['total_people_now']:g} · next year: {r['total_people_next']:g}"
             + (f" · capacity: {r['capacity']:g}" if r["capacity"] is not None else ""), "",
             "| Stage | Bets | People now | Share now | People next | Share next | Spend now | Spend next |",
             "|---|---|---|---|---|---|---|---|"]
    for stage, m in r["mix"].items():
        lines.append(f"| {stage} | {m['bets']} | {m['people_now']:g} | {pct(m['share_now'])} | {m['people_next']:g} | "
                     f"{pct(m['share_next'])} | {m['spend_now']:g} | {m['spend_next']:g} |")
    lines += ["", "| Bet | Stage | People now | People next | Change |", "|---|---|---|---|---|"]
    for b in r["bets"]:
        lines.append(f"| {b['bet']} | {b['stage']} | {b['people_now']:g} | {b['people_next']:g} | {b['change']:+g} |")
    if r["checks"]:
        lines += ["", "## Checks", ""] + [f"- {c}" for c in r["checks"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--people-now", required=True)
    parser.add_argument("--people-next", required=True)
    parser.add_argument("--spend-now")
    parser.add_argument("--spend-next")
    parser.add_argument("--capacity", type=float)
    parser.add_argument("--set", action="append", default=[], dest="overrides")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or "bet" not in rows[0] or "stage" not in rows[0]:
            raise ValueError("the register needs 'bet' and 'stage' columns and at least one row")
        res = analyze(rows, args.people_now, args.people_next, args.spend_now, args.spend_next, args.capacity, args.overrides)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't analyze: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_markdown(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
