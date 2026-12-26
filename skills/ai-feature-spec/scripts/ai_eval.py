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
            res = score(rows, args.min_pass, args.max_latency_p95, zero)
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
    print(f"# Evaluation results\n\n{res['passed']} of {res['cases']} cases passed ({res['pass_rate']:.0%}); bar {res['min_pass']:.0%}.\n")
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
