#!/usr/bin/env python3
"""Probabilistic delivery forecasts from throughput history (Monte Carlo).

Input: a CSV of finished items per week (columns week_start, items_done). Each trial samples
past weeks at random, week by week, until the work is done (or the date is reached), so the
forecast carries the team's real variation instead of an average. Deterministic with --seed.

Commands
  when     When will N items be done?
             when throughput.csv --items 27 --start 2027-01-04 [--target 2027-02-15]
               [--scope-growth 0.15] [--week-factor 2026-12-28=0.3] [--last 12]
           Reports the finish date at 50%, 70%, 85% and 95% likelihood, and the chance of
           finishing by --target.
  howmany  How many items will be done by a date?
             howmany throughput.csv --start 2027-01-04 --end 2027-02-12 [--week-factor ...]
           Reports the number of items done with 50%, 70%, 85% and 95% likelihood
           ("at least N").

--scope-growth adds work as it's discovered (0.15 = 15% more items than today's count).
--week-factor scales the sampled throughput for a given week (holidays, a release freeze, a
team member away); repeatable. --last uses only the most recent N weeks of history.
Weeks run Monday to Sunday; dates are the Monday a week starts, or the Friday it ends.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from collections import OrderedDict
from datetime import date, timedelta
from pathlib import Path

LEVELS = (50, 70, 85, 95)


def monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def load(path: Path, last: int | None = None) -> list[float]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows or "items_done" not in rows[0]:
        raise ValueError("the CSV needs an items_done column")
    vals = [float(r["items_done"]) for r in rows if str(r.get("items_done", "")).strip() != ""]
    if last:
        vals = vals[-last:]
    if len(vals) < 6:
        raise ValueError("need at least 6 weeks of history for a useful forecast")
    return vals


def factors(specs) -> dict:
    out = {}
    for s in specs:
        d, _, f = s.partition("=")
        out[monday(date.fromisoformat(d.strip()))] = float(f)
    return out


def percentile(sorted_vals, p):
    k = (len(sorted_vals) - 1) * p / 100
    lo, hi = math.floor(k), math.ceil(k)
    return sorted_vals[lo] if lo == hi else sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (k - lo)


def when(history, items, start, trials=10000, seed=42, scope_growth=0.0, week_factor=None, target=None, max_weeks=260):
    rng = random.Random(seed)
    week_factor = week_factor or {}
    total = items * (1 + scope_growth)
    first = monday(start)
    weeks_needed = []
    for _ in range(trials):
        done, w = 0.0, 0
        while done < total and w < max_weeks:
            wk = first + timedelta(weeks=w)
            done += rng.choice(history) * week_factor.get(wk, 1.0)
            w += 1
        weeks_needed.append(w)
    weeks_needed.sort()
    finish = lambda w: first + timedelta(weeks=w) - timedelta(days=3)  # noqa: E731  (Friday of the last week)
    out = OrderedDict(items=items, items_with_growth=round(total, 1), start=first.isoformat(), trials=trials,
                      history_weeks=len(history), history_mean=round(sum(history) / len(history), 2),
                      finish=OrderedDict((f"p{p}", finish(math.ceil(percentile(weeks_needed, p))).isoformat()) for p in LEVELS))
    if target:
        # weeks whose Friday falls on or before the target
        limit = ((target - first).days + 3) // 7
        out["target"] = target.isoformat()
        out["chance_by_target"] = round(sum(1 for w in weeks_needed if w <= limit) / trials, 3)
    naive = math.ceil(total / (sum(history) / len(history)))
    out["average_based_finish"] = finish(naive).isoformat()
    return out


def howmany(history, start, end, trials=10000, seed=42, week_factor=None):
    rng = random.Random(seed)
    week_factor = week_factor or {}
    first = monday(start)
    n_weeks = (monday(end) - first).days // 7 + 1
    totals = []
    for _ in range(trials):
        totals.append(sum(rng.choice(history) * week_factor.get(first + timedelta(weeks=w), 1.0) for w in range(n_weeks)))
    totals.sort()
    # "at least N with p% likelihood" = the (100 - p)th percentile
    return OrderedDict(start=first.isoformat(), end=end.isoformat(), weeks=n_weeks, trials=trials, history_weeks=len(history),
                       at_least=OrderedDict((f"p{p}", math.floor(percentile(totals, 100 - p))) for p in LEVELS))


def to_md(r, kind) -> str:
    if kind == "when":
        lines = ["# Forecast: when will it be done?", "",
                 f"{r['items']:g} items" + (f" ({r['items_with_growth']:g} with scope growth)" if r["items_with_growth"] != r["items"] else "")
                 + f", starting the week of {r['start']}; {r['trials']:,} trials on {r['history_weeks']} weeks of history "
                 f"(mean {r['history_mean']} items a week).", "",
                 "| Likelihood | Done by |", "|---|---|"] + [f"| {k[1:]}% | {v} |" for k, v in r["finish"].items()]
        if "target" in r:
            lines += ["", f"Chance of finishing by {r['target']}: **{r['chance_by_target']:.0%}**."]
        lines += ["", f"For comparison, the average-based estimate says {r['average_based_finish']}: about a coin flip, not a commitment."]
    else:
        lines = ["# Forecast: how many by the date?", "",
                 f"{r['weeks']} weeks from {r['start']} to {r['end']}; {r['trials']:,} trials on {r['history_weeks']} weeks of history.", "",
                 "| Likelihood | At least this many items |", "|---|---|"] + [f"| {k[1:]}% | {v} |" for k, v in r["at_least"].items()]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    w = sub.add_parser("when")
    w.add_argument("path", type=Path)
    w.add_argument("--items", type=float, required=True)
    w.add_argument("--start", type=date.fromisoformat, required=True)
    w.add_argument("--target", type=date.fromisoformat)
    w.add_argument("--scope-growth", type=float, default=0.0)
    h = sub.add_parser("howmany")
    h.add_argument("path", type=Path)
    h.add_argument("--start", type=date.fromisoformat, required=True)
    h.add_argument("--end", type=date.fromisoformat, required=True)
    for p in (w, h):
        p.add_argument("--week-factor", action="append", default=[])
        p.add_argument("--last", type=int)
        p.add_argument("--trials", type=int, default=10000)
        p.add_argument("--seed", type=int, default=42)
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        hist = load(args.path, args.last)
        wf = factors(args.week_factor)
        if args.command == "when":
            if args.items <= 0:
                raise ValueError("--items must be positive")
            res = when(hist, args.items, args.start, args.trials, args.seed, args.scope_growth, wf, args.target)
        else:
            if args.end < args.start:
                raise ValueError("--end is before --start")
            res = howmany(hist, args.start, args.end, args.trials, args.seed, wf)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't forecast: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_md(res, args.command), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
