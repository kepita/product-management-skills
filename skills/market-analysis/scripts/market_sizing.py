#!/usr/bin/env python3
"""Bottom-up market sizing (TAM, SAM, SOM) with low, base and high cases.

Input: a CSV with one row per segment (e.g. region × company size):
  segment, customers, units_per_customer, price_per_unit_per_year,
  serviceable_share, obtainable_share, source

  - customers: number of companies (or households, users) in the segment
  - units_per_customer: what you charge for (seats, sites, vehicles); use 1 for per-company pricing
  - price_per_unit_per_year: your realistic annual price per unit
  - serviceable_share: share of TAM you can serve today (product fit, language, channel), 0–1
  - obtainable_share: share of SAM you can realistically win in the horizon, 0–1
  - source: where the numbers come from (required for credibility; empty sources are listed)

Any numeric cell can hold a range as "low|base|high" (e.g. "0.40|0.46|0.52"); a single number
is used for all three cases. Formulas:
  TAM = customers × units_per_customer × price_per_unit_per_year
  SAM = TAM × serviceable_share
  SOM = SAM × obtainable_share

Optional top-down cross-check: --top-down-total (market spend) and --top-down-share (share
relevant to you) give a top-down figure to compare with the bottom-up TAM.

  python scripts/market_sizing.py segments.csv --currency EUR
  python scripts/market_sizing.py segments.csv --top-down-total 1100000000 --top-down-share 0.22
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path

NUMERIC = ["customers", "units_per_customer", "price_per_unit_per_year", "serviceable_share", "obtainable_share"]
CASES = ["low", "base", "high"]


class InputError(ValueError):
    pass


def parse_range(value: str, field: str, segment: str) -> tuple[float, float, float]:
    text = str(value).strip().replace(",", "")
    if not text:
        raise InputError(f"{segment}: {field} is empty")
    parts = text.split("|")
    try:
        nums = [float(p) for p in parts]
    except ValueError:
        raise InputError(f"{segment}: {field} must be a number or low|base|high, got '{value}'") from None
    if len(nums) == 1:
        nums = nums * 3
    if len(nums) != 3:
        raise InputError(f"{segment}: {field} needs one value or three (low|base|high)")
    if not nums[0] <= nums[1] <= nums[2]:
        raise InputError(f"{segment}: {field} must be ordered low <= base <= high")
    if field.endswith("_share") and not all(0 <= n <= 1 for n in nums):
        raise InputError(f"{segment}: {field} must be between 0 and 1")
    return tuple(nums)


def size(rows: list[dict]) -> dict:
    segments = []
    totals = {case: {"tam": 0.0, "sam": 0.0, "som": 0.0, "units": 0.0} for case in CASES}
    missing_sources = []
    for row in rows:
        name = (row.get("segment") or "").strip() or "unnamed"
        values = {f: parse_range(row.get(f, ""), f, name) for f in NUMERIC}
        seg = OrderedDict(segment=name, source=(row.get("source") or "").strip())
        if not seg["source"]:
            missing_sources.append(name)
        for i, case in enumerate(CASES):
            units = values["customers"][i] * values["units_per_customer"][i]
            tam = units * values["price_per_unit_per_year"][i]
            sam = tam * values["serviceable_share"][i]
            som = sam * values["obtainable_share"][i]
            seg[case] = OrderedDict(units=round(units, 2), tam=round(tam, 2), sam=round(sam, 2), som=round(som, 2))
            for key, val in (("tam", tam), ("sam", sam), ("som", som), ("units", units)):
                totals[case][key] += val
        segments.append(seg)
    return OrderedDict(segments=segments,
                       totals={c: {k: round(v, 2) for k, v in t.items()} for c, t in totals.items()},
                       missing_sources=missing_sources)


def short(value: float, currency: str) -> str:
    for limit, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "k")):
        if abs(value) >= limit:
            return f"{currency} {value / limit:,.1f}{suffix}"
    return f"{currency} {value:,.0f}"


def to_markdown(res: dict, currency: str, top_down: float | None) -> str:
    lines = ["# Market sizing (bottom-up)", "",
             "TAM = customers × units per customer × price per unit per year · SAM = TAM × serviceable share · "
             "SOM = SAM × obtainable share", "",
             "| Segment | Units (base) | TAM (low / base / high) | SAM (base) | SOM (base) | Source |",
             "|---|---|---|---|---|---|"]
    for s in res["segments"]:
        lines.append(f"| {s['segment']} | {s['base']['units']:,.0f} | {short(s['low']['tam'], currency)} / "
                     f"{short(s['base']['tam'], currency)} / {short(s['high']['tam'], currency)} | "
                     f"{short(s['base']['sam'], currency)} | {short(s['base']['som'], currency)} | {s['source'] or '**no source**'} |")
    t = res["totals"]
    lines += ["", "| Total | Low | Base | High |", "|---|---|---|---|"]
    for key, label in (("units", "Units"), ("tam", "TAM"), ("sam", "SAM"), ("som", "SOM")):
        cells = [f"{t[c][key]:,.0f}" if key == "units" else short(t[c][key], currency) for c in CASES]
        lines.append(f"| {label} | {' | '.join(cells)} |")
    if top_down is not None:
        ratio = t["base"]["tam"] / top_down if top_down else float("nan")
        lines += ["", f"Top-down cross-check: {short(top_down, currency)}. Bottom-up base TAM is {ratio:.1f}× the top-down figure. "
                  "A big gap usually means the two measure different things (e.g. potential at your price versus current spend, "
                  "or different segment definitions). Explain it before using either number."]
    if res["missing_sources"]:
        lines += ["", "**Segments without a source:** " + ", ".join(res["missing_sources"])]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path, help="segments CSV")
    parser.add_argument("--currency", default="EUR")
    parser.add_argument("--top-down-total", type=float, help="total market spend for a top-down cross-check")
    parser.add_argument("--top-down-share", type=float, default=1.0, help="share of that spend relevant to you (0–1)")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        rows = list(csv.DictReader(args.path.read_text(encoding="utf-8-sig").splitlines()))
        if not rows:
            raise InputError("the CSV has no segments")
        res = size(rows)
    except (OSError, InputError) as exc:
        sys.stderr.write(f"Can't size the market: {exc}\n")
        return 1
    top_down = None if args.top_down_total is None else args.top_down_total * args.top_down_share
    if args.format == "json":
        if top_down is not None:
            res["top_down"] = round(top_down, 2)
        print(json.dumps(res, indent=2))
    else:
        sys.stdout.write(to_markdown(res, args.currency, top_down))
    return 0


if __name__ == "__main__":
    sys.exit(main())
