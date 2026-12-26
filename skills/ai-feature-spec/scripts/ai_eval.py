#!/usr/bin/env python3
"""Cost budget and evaluation results for an AI feature.

Commands
  budget  Monthly cost of model calls.
            budget --calls-per-day 2000 --days 21 --input-tokens 6000 --output-tokens 400
                   --price-in 3 --price-out 15 [--users 1000]
          Prices are per million tokens. Reports cost per call, per day, per month and per
          user per month.
  score   Evaluation results against quality bars.
            score results.csv [--min-pass 0.9] [--max-latency-p95 8000]
                  [--zero-tolerance blamed_named_technician_wrongly,invented_cause]
          results.csv has one row per case: case, category, passed (yes/no), optional
          latency_ms, and any yes/no failure-mode columns. Reports the pass rate overall and
          by category against --min-pass, the latency p95 against its budget, and every case
          with a zero-tolerance failure. A verdict says which bars are met; it doesn't decide
          whether to ship.
            score results.csv --split-col set --judge-on set=held_out
          If some cases were used to tune the prompt or model, --judge-on applies the bars to
          the held-out cases only; --split-col reports the pass rate per split for context.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

YES = {"yes", "y", "true", "1"}


def budget(calls_per_day, days, tin, tout, price_in, price_out, users=None) -> OrderedDict:
    per_call = tin / 1e6 * price_in + tout / 1e6 * price_out
    month = per_call * calls_per_day * days
    return OrderedDict(cost_per_call=round(per_call, 5), calls_per_month=round(calls_per_day * days),
                       cost_per_day=round(per_call * calls_per_day, 2), cost_per_month=round(month, 2),
                       cost_per_user_per_month=round(month / users, 3) if users else None)


def p95(values):
    v = sorted(values)
    return v[max(0, math.ceil(0.95 * len(v)) - 1)] if v else None


def score(rows, min_pass=0.9, max_p95=None, zero=()) -> OrderedDict:
    n = len(rows)
    passed = sum(1 for r in rows if str(r.get("passed", "")).strip().lower() in YES)
    cats = defaultdict(lambda: [0, 0])
    for r in rows:
        c = cats[r.get("category", "all")]
        c[1] += 1
        c[0] += str(r.get("passed", "")).strip().lower() in YES
    lat = [float(r["latency_ms"]) for r in rows if str(r.get("latency_ms", "")).strip()]
    zt = OrderedDict()
    for col in zero:
        hits = [r["case"] for r in rows if str(r.get(col, "")).strip().lower() in YES]
        zt[col] = hits
    by_cat = OrderedDict((k, OrderedDict(passed=v[0], cases=v[1], rate=round(v[0] / v[1], 3), meets=v[0] / v[1] >= min_pass))
                         for k, v in sorted(cats.items()))
    lat_p95 = p95(lat)
    bars = OrderedDict(pass_rate=passed / n >= min_pass if n else False,
                       every_category=all(c["meets"] for c in by_cat.values()),
                       latency=(lat_p95 <= max_p95) if (max_p95 and lat_p95 is not None) else None,
                       zero_tolerance=all(not v for v in zt.values()))
    return OrderedDict(cases=n, passed=passed, pass_rate=round(passed / n, 3) if n else None, min_pass=min_pass,
                       by_category=by_cat, latency_p95_ms=lat_p95, latency_budget_ms=max_p95,
                       zero_tolerance_failures=zt, bars_met=bars,
                       verdict="all bars met" if all(v is not False for v in bars.values()) else
                       "not ready: " + ", ".join(k.replace("_", " ") for k, v in bars.items() if v is False))


def split_rates(rows, col) -> OrderedDict:
    out = OrderedDict()
    for r in rows:
        k = r.get(col, "")
        v = out.setdefault(k, [0, 0])
        v[1] += 1
        v[0] += str(r.get("passed", "")).strip().lower() in YES
    return OrderedDict((k, OrderedDict(passed=v[0], cases=v[1], rate=round(v[0] / v[1], 3))) for k, v in out.items())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("budget")
    for a in ("--calls-per-day", "--days", "--input-tokens", "--output-tokens", "--price-in", "--price-out"):
        b.add_argument(a, type=float, required=True)
    b.add_argument("--users", type=float)
    s = sub.add_parser("score")
    s.add_argument("path", type=Path)
    s.add_argument("--min-pass", type=float, default=0.9)
    s.add_argument("--max-latency-p95", type=float)
    s.add_argument("--zero-tolerance", default="")
    s.add_argument("--split-col", help="column that says which cases were used for tuning (for example set)")
    s.add_argument("--judge-on", help="apply the bars only to rows where COLUMN=VALUE, for example set=held_out")
    for p in (b, s):
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        if args.command == "budget":
            res = budget(args.calls_per_day, args.days, args.input_tokens, args.output_tokens, args.price_in, args.price_out, args.users)
        else:
            with open(args.path, newline="", encoding="utf-8-sig") as fh:
                rows = list(csv.DictReader(fh))
            if not rows or "passed" not in rows[0] or "case" not in rows[0]:
                raise ValueError("the CSV needs case and passed columns")
            zero = [z.strip() for z in args.zero_tolerance.split(",") if z.strip()]
            missing = [z for z in zero if z not in rows[0]]
            if missing:
                raise ValueError(f"zero-tolerance columns not in the file: {', '.join(missing)}")
            judged, split_col = rows, args.split_col
            if args.judge_on:
                col, _, val = args.judge_on.partition("=")
                if col not in rows[0] or not val:
                    raise ValueError("--judge-on needs COLUMN=VALUE with a column in the file")
                judged = [r for r in rows if r.get(col) == val]
                if not judged:
                    raise ValueError(f"no rows where {args.judge_on}")
                split_col = split_col or col
            if split_col and split_col not in rows[0]:
                raise ValueError(f"split column not in the file: {split_col}")
            res = score(judged, args.min_pass, args.max_latency_p95, zero)
            if args.judge_on:
                res["judged_on"] = args.judge_on
            if split_col:
                res["by_split"] = split_rates(rows, split_col)
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    if args.command == "budget":
        print("# Cost budget\n\n| Measure | Value |\n|---|---|")
        for k, v in res.items():
            if v is not None:
                print(f"| {k.replace('_', ' ')} | {v:,} |")
        return 0
    scope = f" (judged on {res['judged_on']})" if res.get("judged_on") else ""
    print(f"# Evaluation results\n\n{res['passed']} of {res['cases']} cases passed ({res['pass_rate']:.0%}){scope}; bar {res['min_pass']:.0%}.\n")
    if res.get("by_split"):
        print("| Split | Passed | Rate |\n|---|---|---|")
        for k, v in res["by_split"].items():
            print(f"| {k} | {v['passed']}/{v['cases']} | {v['rate']:.0%} |")
        if res.get("judged_on"):
            print("\nCases used for tuning say little about new data: the bars apply to the judged split only.")
        print()
    print("| Category | Passed | Rate | Meets bar |\n|---|---|---|---|")
    for k, v in res["by_category"].items():
        print(f"| {k} | {v['passed']}/{v['cases']} | {v['rate']:.0%} | {'yes' if v['meets'] else '**no**'} |")
    if res["latency_p95_ms"] is not None:
        print(f"\nLatency p95: {res['latency_p95_ms']:,.0f} ms" + (f" (budget {res['latency_budget_ms']:,.0f} ms)" if res["latency_budget_ms"] else "") + ".")
    for col, hits in res["zero_tolerance_failures"].items():
        print(f"\nZero tolerance, {col.replace('_', ' ')}: " + (", ".join(hits) if hits else "none") + ".")
    print(f"\n**Verdict:** {res['verdict']}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
