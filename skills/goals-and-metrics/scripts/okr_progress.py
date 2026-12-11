#!/usr/bin/env python3
"""OKR progress check: is each key result on track for its target?

For every key result it computes, deterministically:
  - progress: share of the way from baseline to target (works for metrics that should go down)
  - time elapsed: share of the period that had passed when the value was measured
  - status: done, on track, behind or off track (rule below)
  - the change still needed, and the rate per week needed from today to the end date
  - whether the measurement is stale (older than --stale-days, default 14)

Status rule (progress compared with time elapsed at the measurement date):
  done       progress >= 100%
  on track   progress >= elapsed - 10 points
  behind     progress >= elapsed - 30 points
  off track  otherwise
These assume roughly linear progress; say so when the KR has a known step change (e.g. a launch).

Input: CSV or JSON with one row per key result and these fields:
  objective, key_result, baseline, target, current, measured_at, start, end
  (dates as YYYY-MM-DD; numbers without units; "unit" is an optional extra column)

  python scripts/okr_progress.py krs.csv --today 2026-12-10
  python scripts/okr_progress.py krs.json --format json
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from datetime import date
from pathlib import Path

REQUIRED = ["objective", "key_result", "baseline", "target", "current", "measured_at", "start", "end"]


class InputError(ValueError):
    pass


def read_rows(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(text)
        rows = data if isinstance(data, list) else data.get("key_results", [])
    else:
        rows = list(csv.DictReader(text.splitlines()))
    for i, row in enumerate(rows, 1):
        missing = [f for f in REQUIRED if str(row.get(f, "")).strip() == ""]
        if missing:
            raise InputError(f"row {i} ({row.get('key_result', '?')}) is missing: {', '.join(missing)}")
    return rows


def assess(row: dict, today: date, stale_days: int = 14) -> dict:
    baseline, target, current = (float(row[k]) for k in ("baseline", "target", "current"))
    start, end, measured = (date.fromisoformat(str(row[k])) for k in ("start", "end", "measured_at"))
    if target == baseline:
        raise InputError(f"{row['key_result']}: target equals baseline")
    if end <= start:
        raise InputError(f"{row['key_result']}: end must be after start")
    progress = (current - baseline) / (target - baseline)
    elapsed = min(max((measured - start).days / (end - start).days, 0.0), 1.0)
    if progress >= 1:
        status = "done"
    elif progress >= elapsed - 0.10:
        status = "on track"
    elif progress >= elapsed - 0.30:
        status = "behind"
    else:
        status = "off track"
    remaining = target - current
    weeks_left = max((end - today).days, 0) / 7
    rate_needed = None if weeks_left == 0 or progress >= 1 else remaining / weeks_left
    rate_so_far = None
    weeks_done = (measured - start).days / 7
    if weeks_done > 0:
        rate_so_far = (current - baseline) / weeks_done
    return OrderedDict(
        objective=row["objective"], key_result=row["key_result"], unit=row.get("unit", ""),
        baseline=baseline, target=target, current=current, measured_at=measured.isoformat(),
        direction="decrease" if target < baseline else "increase",
        progress=round(progress, 3), elapsed_at_measurement=round(elapsed, 3), status=status,
        remaining_change=round(remaining, 3),
        rate_so_far_per_week=None if rate_so_far is None else round(rate_so_far, 3),
        rate_needed_per_week=None if rate_needed is None else round(rate_needed, 3),
        stale=(today - measured).days > stale_days, days_since_measurement=(today - measured).days,
    )


def fmt(value, unit=""):
    if value is None:
        return "n/a"
    text = f"{value:,.2f}".rstrip("0").rstrip(".")
    return f"{text}{unit}"


def to_markdown(results: list[dict], today: date) -> str:
    lines = [f"# OKR progress, as of {today.isoformat()}", "",
             "| Objective | Key result | Baseline → target | Current (date) | Progress | Period elapsed at that date | Status | Needed per week from today |",
             "|---|---|---|---|---|---|---|---|"]
    for r in results:
        u = r["unit"]
        stale = " ⚠ stale" if r["stale"] else ""
        lines.append(
            f"| {r['objective']} | {r['key_result']} | {fmt(r['baseline'], u)} → {fmt(r['target'], u)} | "
            f"{fmt(r['current'], u)} ({r['measured_at']}{stale}) | {r['progress']:.0%} | {r['elapsed_at_measurement']:.0%} | "
            f"**{r['status']}** | {fmt(r['rate_needed_per_week'], u)} (so far {fmt(r['rate_so_far_per_week'], u)}) |")
    lines += ["", "Status rule: done ≥ 100% progress; on track within 10 points of the time elapsed; behind within 30 points; "
              "off track beyond. Assumes roughly linear progress."]
    stale = [r["key_result"] for r in results if r["stale"]]
    if stale:
        lines.append("Stale measurements (refresh before reporting): " + "; ".join(stale))
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path, help="CSV or JSON with key results")
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--stale-days", type=int, default=14)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        results = [assess(r, args.today, args.stale_days) for r in read_rows(args.path)]
    except (OSError, json.JSONDecodeError, InputError, ValueError) as exc:
        sys.stderr.write(f"Can't assess the key results: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(results, indent=2))
    else:
        sys.stdout.write(to_markdown(results, args.today))
    return 0


if __name__ == "__main__":
    sys.exit(main())
