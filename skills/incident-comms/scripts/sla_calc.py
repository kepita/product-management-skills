#!/usr/bin/env python3
"""Availability and service credits for an incident, by the contract's own definition.

Input: a CSV with one row per minute (columns minute, error_rate; error_rate as a fraction or a
percentage). A minute counts as unavailable when the error rate is above --threshold for at
least --consecutive consecutive minutes (every minute of such a run counts).

  python scripts/sla_calc.py minutes.csv --threshold 0.05 --consecutive 5
      --month-minutes 44640 --sla 99.9 --credits "99.9=5,99.5=10,99.0=25" [--other-minutes 0]

Reports the unavailable windows, unavailable minutes (plus --other-minutes from earlier
incidents that month), monthly availability, whether the SLA was met, and the credit tier.
Also reports borderline minutes (above the threshold but in runs shorter than --consecutive),
which a customer might dispute. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path


def rate(v) -> float:
    t = str(v).strip()
    x = float(t.rstrip("%"))
    return x / 100 if t.endswith("%") or x > 1 else x


def analyze(rows, threshold=0.05, consecutive=5, month_minutes=44640, sla=99.9, credits=(), other=0) -> OrderedDict:
    mins = [(r[0], rate(r[1])) for r in rows]
    windows, short, run = [], [], []
    for m, e in mins + [("", 0.0)]:
        if e > threshold:
            run.append(m)
            continue
        if run:
            (windows if len(run) >= consecutive else short).append((run[0], run[-1], len(run)))
            run = []
    down = sum(w[2] for w in windows) + other
    avail = 100 * (1 - down / month_minutes)
    tier = 0
    for limit, pct in sorted(credits, key=lambda x: -x[0]):
        if avail < limit:
            tier = pct
    allowed = month_minutes * (1 - sla / 100)
    return OrderedDict(unavailable_windows=[OrderedDict(start=a, end=b, minutes=n) for a, b, n in windows],
                       unavailable_minutes=down, other_minutes_included=other,
                       borderline_minutes=sum(s[2] for s in short), borderline_runs=len(short),
                       month_minutes=month_minutes, availability_pct=round(avail, 4), sla_pct=sla,
                       allowed_minutes=round(allowed, 1), sla_met=avail >= sla, credit_pct=tier)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--minute-column", default=None)
    parser.add_argument("--rate-column", default=None)
    parser.add_argument("--threshold", type=float, default=0.05)
    parser.add_argument("--consecutive", type=int, default=5)
    parser.add_argument("--month-minutes", type=int, default=44640)
    parser.add_argument("--sla", type=float, default=99.9)
    parser.add_argument("--credits", default="")
    parser.add_argument("--other-minutes", type=int, default=0)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            cols = reader.fieldnames or []
            mc = args.minute_column or cols[0]
            rc = args.rate_column or next((c for c in cols if "error" in c.lower()), None)
            if rc is None:
                raise ValueError("no error-rate column found; use --rate-column")
            rows = [(r[mc], r[rc]) for r in reader]
        credits = [(float(a), float(b)) for a, b in (p.split("=") for p in args.credits.split(",") if p.strip())]
        res = analyze(rows, args.threshold, args.consecutive, args.month_minutes, args.sla, credits, args.other_minutes)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    lines = ["# SLA impact", "", f"Definition: error rate above {args.threshold:.0%} for at least {args.consecutive} consecutive minutes.", "",
             "| Unavailable window | Minutes |", "|---|---|"] + [f"| {w['start']} – {w['end']} | {w['minutes']} |" for w in res["unavailable_windows"]]
    lines += ["", f"Unavailable minutes this month: **{res['unavailable_minutes']}**" + (f" (including {res['other_minutes_included']} from earlier incidents)" if res["other_minutes_included"] else "")
              + f"; allowed under a {res['sla_pct']}% SLA: {res['allowed_minutes']}.",
              f"Monthly availability: **{res['availability_pct']:.3f}%** → SLA {'met' if res['sla_met'] else '**missed**'}; credit tier: **{res['credit_pct']:g}%**.",
              f"Borderline: {res['borderline_minutes']} minutes above the threshold in {res['borderline_runs']} runs shorter than {args.consecutive} minutes (not counted; may be disputed)."]
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
