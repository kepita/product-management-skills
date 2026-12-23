#!/usr/bin/env python3
"""Deterministic product-metrics helpers: funnels, retention and before/after comparisons.

Shared by the post-launch-review, product-analytics and growth-and-retention skills: the
source lives in shared/scripts/ and is copied into each skill that declares it
(tools/pmskills.py sync). Standard library only; reads CSV, writes Markdown or JSON.

Commands
  funnel     Distinct ids that reach each step, in order, from an event log.
             --step takes an event name, optionally with a filter: "portal_page_viewed:page=slot_picker".
               funnel events.csv --id visit_id --step RescheduleLinkClicked \\
                 --step "portal_page_viewed:page=slot_picker" --step reschedule_confirmed [--by customer_company]
  cohorts    Retention rates from an aggregated cohort table (cohort, [segment], accounts, active_m3, …):
             rate per cohort, and averages per segment weighted by accounts, using only cohorts
             that have reached each month.
               cohorts retention-cohorts.csv [--by segment]
  retention  A monthly retention matrix from raw activity (one row per id and active date).
               retention activity.csv --id account_id --date active_date [--cohort-date signup_date]
  compare    Before versus after a launch date in a weekly (or daily) metrics table, with optional
             targets such as "connectivity_tickets=-50%" or "crash_free_sessions_pct>=99.0".
               compare weekly.csv --date week_start --launch 2026-11-18 --metric connectivity_tickets \\
                 --target "connectivity_tickets=-50%" [--exclude-launch-period]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import OrderedDict, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError(f"{path} has no rows")
    return rows


def parse_time(value: str) -> datetime:
    value = value.strip()
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except ValueError:
        return datetime.combine(date.fromisoformat(value[:10]), datetime.min.time())


def num(value) -> float | None:
    text = str(value).strip().replace("%", "").replace(",", "")
    if text == "":
        return None
    try:
        return float(text)
    except ValueError:
        return None


# --------------------------------------------------------------------------- funnel

def parse_step(spec: str) -> tuple[str, dict]:
    name, _, filt = spec.partition(":")
    filters = dict(part.split("=", 1) for part in filt.split(",") if "=" in part)
    return name.strip(), {k.strip(): v.strip() for k, v in filters.items()}


def funnel(rows, id_col, steps, event_col="event", time_col="timestamp", by=None) -> dict:
    parsed = [parse_step(s) for s in steps]
    groups: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        groups[row.get(by, "") if by else "all"].append(row)
    result = OrderedDict()
    for group, items in sorted(groups.items()):
        by_id: dict[str, list[tuple[datetime, dict]]] = defaultdict(list)
        for row in items:
            by_id[row[id_col]].append((parse_time(row[time_col]) if row.get(time_col) else datetime.min, row))
        counts = [0] * len(parsed)
        for events in by_id.values():
            events.sort(key=lambda e: e[0])
            position, after = 0, datetime.min
            for k, (name, filters) in enumerate(parsed):
                hit = next((t for t, r in events if t >= after and r.get(event_col) == name
                            and all(r.get(f) == v for f, v in filters.items())), None)
                if hit is None:
                    break
                counts[k] += 1
                after = hit
        steps_out = []
        for k, (spec, n) in enumerate(zip(steps, counts)):
            prev = counts[k - 1] if k else None
            steps_out.append(OrderedDict(step=spec, ids=n,
                                         from_previous=None if not prev else round(n / prev, 4),
                                         from_first=None if not counts[0] else round(n / counts[0], 4)))
        result[group] = steps_out
    return result


def funnel_md(res: dict) -> str:
    lines = ["# Funnel", "", "Distinct ids reaching each step in order (later steps must happen after earlier ones).", ""]
    for group, steps in res.items():
        if group != "all":
            lines += [f"## {group}", ""]
        lines += ["| Step | Ids | From previous | From first |", "|---|---|---|---|"]
        for s in steps:
            fp = "" if s["from_previous"] is None else f"{s['from_previous']:.1%}"
            ff = "" if s["from_first"] is None else f"{s['from_first']:.1%}"
            lines.append(f"| {s['step']} | {s['ids']} | {fp} | {ff} |")
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- cohorts (aggregated)

def cohorts(rows, by=None) -> dict:
    period_cols = [c for c in rows[0] if re.match(r"^active_m\d+$", c)]
    period_cols.sort(key=lambda c: int(c.split("_m")[1]))
    per_cohort = []
    totals: dict[str, dict[str, list[float]]] = defaultdict(lambda: {c: [0.0, 0.0] for c in period_cols})
    for row in rows:
        n = num(row.get("accounts"))
        if not n:
            continue
        group = row.get(by, "") if by else "all"
        rates = OrderedDict()
        for c in period_cols:
            v = num(row.get(c))
            if v is None:
                rates[c] = None
                continue
            rates[c] = round(v / n, 4)
            totals[group][c][0] += v
            totals[group][c][1] += n
        per_cohort.append(OrderedDict(cohort=row.get("cohort", ""), group=group, accounts=int(n), rates=rates))
    weighted = OrderedDict()
    for group, cols in sorted(totals.items()):
        weighted[group] = OrderedDict((c, None if cols[c][1] == 0 else round(cols[c][0] / cols[c][1], 4)) for c in period_cols)
    return OrderedDict(periods=period_cols, cohorts=per_cohort, weighted=weighted)


def cohorts_md(res: dict) -> str:
    cols = res["periods"]
    lines = ["# Retention by cohort", "", "Weighted averages use only cohorts that have reached each month.", "",
             "| Group | " + " | ".join(c.replace("active_", "") for c in cols) + " |",
             "|---|" + "---|" * len(cols)]
    for group, rates in res["weighted"].items():
        lines.append(f"| **{group}** (weighted) | " + " | ".join("" if r is None else f"{r:.0%}" for r in rates.values()) + " |")
    lines += ["", "| Cohort | Group | Accounts | " + " | ".join(c.replace("active_", "") for c in cols) + " |",
              "|---|---|---|" + "---|" * len(cols)]
    for c in res["cohorts"]:
        lines.append(f"| {c['cohort']} | {c['group']} | {c['accounts']} | " +
                     " | ".join("" if r is None else f"{r:.0%}" for r in c["rates"].values()) + " |")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- retention (raw activity)

def month_index(d: date) -> int:
    return d.year * 12 + d.month - 1


def retention(rows, id_col, date_col, cohort_col=None) -> dict:
    first: dict[str, date] = {}
    active: dict[str, set[int]] = defaultdict(set)
    for row in rows:
        d = parse_time(row[date_col]).date()
        key = row[id_col]
        c = parse_time(row[cohort_col]).date() if cohort_col and row.get(cohort_col) else d
        first[key] = min(first.get(key, c), c)
        active[key].add(month_index(d))
    matrix: dict[str, dict] = OrderedDict()
    by_cohort: dict[int, list[str]] = defaultdict(list)
    for key, c in first.items():
        by_cohort[month_index(c)].append(key)
    last = max(m for s in active.values() for m in s)
    for cm in sorted(by_cohort):
        ids = by_cohort[cm]
        label = f"{cm // 12}-{cm % 12 + 1:02d}"
        row = OrderedDict(size=len(ids))
        for offset in range(0, last - cm + 1):
            row[f"m{offset}"] = round(sum(1 for i in ids if cm + offset in active[i]) / len(ids), 4)
        matrix[label] = row
    return matrix


def retention_md(res: dict) -> str:
    width = max((len(r) - 1 for r in res.values()), default=0)
    lines = ["# Monthly retention (share of the cohort active in each month)", "",
             "| Cohort | Size | " + " | ".join(f"m{i}" for i in range(width)) + " |", "|---|---|" + "---|" * width]
    for label, row in res.items():
        cells = [f"{row[f'm{i}']:.0%}" if f"m{i}" in row else "" for i in range(width)]
        lines.append(f"| {label} | {row['size']} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- compare (before / after)

TARGET_RE = re.compile(r"^(\w+)\s*(=|>=|<=)\s*([+-]?\d+(?:\.\d+)?)(%?)$")


def compare(rows, date_col, launch: date, metrics, targets=(), exclude_launch_period=False, period_days=7) -> dict:
    before, after = defaultdict(list), defaultdict(list)
    weeks_before = weeks_after = 0
    for row in rows:
        d = parse_time(row[date_col]).date()
        in_launch_period = d <= launch < d + timedelta(days=period_days)
        if in_launch_period and exclude_launch_period:
            continue
        side = after if (d >= launch or in_launch_period) else before
        if side is after:
            weeks_after += 1
        else:
            weeks_before += 1
        for m in metrics:
            v = num(row.get(m))
            if v is not None:
                side[m].append(v)
    out = OrderedDict(launch=launch.isoformat(), periods_before=weeks_before, periods_after=weeks_after,
                      excluded_launch_period=exclude_launch_period, metrics=OrderedDict(), targets=[])
    for m in metrics:
        b = sum(before[m]) / len(before[m]) if before[m] else None
        a = sum(after[m]) / len(after[m]) if after[m] else None
        change = None if (a is None or b is None) else a - b
        pct = None if (change is None or not b) else change / b
        latest = after[m][-1] if after[m] else None
        out["metrics"][m] = OrderedDict(before_mean=None if b is None else round(b, 4), after_mean=None if a is None else round(a, 4),
                                        change=None if change is None else round(change, 4),
                                        change_pct=None if pct is None else round(pct, 4),
                                        latest=latest, n_before=len(before[m]), n_after=len(after[m]))
    for spec in targets:
        match = TARGET_RE.match(spec.replace(" ", ""))
        if not match:
            raise ValueError(f"target '{spec}' must look like metric=-50% or metric>=99.0")
        m, op, value, pct = match.groups()
        info = out["metrics"].get(m)
        if not info or info["after_mean"] is None:
            out["targets"].append(OrderedDict(target=spec, status="no data"))
            continue
        value = float(value)
        if pct:
            goal = info["before_mean"] * (1 + value / 100)
            actual_pct = info["change_pct"]
            met_mean = (info["after_mean"] <= goal) if value < 0 else (info["after_mean"] >= goal)
            met_latest = (info["latest"] <= goal) if value < 0 else (info["latest"] >= goal)
            out["targets"].append(OrderedDict(target=spec, goal_value=round(goal, 4), after_mean=info["after_mean"],
                                              latest=info["latest"], change_pct=actual_pct,
                                              met_on_average=met_mean, met_latest_period=met_latest))
        else:
            check = (lambda x: x >= value) if op == ">=" else (lambda x: x <= value) if op == "<=" else (lambda x: x == value)
            out["targets"].append(OrderedDict(target=spec, goal_value=value, after_mean=info["after_mean"], latest=info["latest"],
                                              met_on_average=check(info["after_mean"]), met_latest_period=check(info["latest"])))
    out["warning"] = (f"Only {weeks_after} period(s) after launch: treat as an early read, not a verdict."
                      if weeks_after < 4 else "")
    return out


def compare_md(res: dict) -> str:
    lines = ["# Before and after", "",
             f"Launch {res['launch']}: {res['periods_before']} period(s) before, {res['periods_after']} after"
             + (" (launch period excluded)" if res["excluded_launch_period"] else " (launch period counted as after)") + ".", ""]
    if res["warning"]:
        lines += [f"**{res['warning']}**", ""]
    lines += ["| Metric | Before (mean) | After (mean) | Change | Change % | Latest |", "|---|---|---|---|---|---|"]
    for m, i in res["metrics"].items():
        pct = "" if i["change_pct"] is None else f"{i['change_pct']:+.1%}"
        lines.append(f"| {m} | {i['before_mean']} | {i['after_mean']} | {i['change']} | {pct} | {i['latest']} |")
    if res["targets"]:
        lines += ["", "| Target | Goal | After (mean) | Latest | Met on average | Met in latest period |", "|---|---|---|---|---|---|"]
        for t in res["targets"]:
            if t.get("status") == "no data":
                lines.append(f"| {t['target']} | | | | no data | no data |")
                continue
            yes = lambda b: "yes" if b else "no"  # noqa: E731
            lines.append(f"| {t['target']} | {t['goal_value']} | {t['after_mean']} | {t['latest']} | "
                         f"{yes(t['met_on_average'])} | {yes(t['met_latest_period'])} |")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    f = sub.add_parser("funnel")
    f.add_argument("path", type=Path)
    f.add_argument("--id", required=True)
    f.add_argument("--step", action="append", required=True)
    f.add_argument("--event-column", default="event")
    f.add_argument("--time-column", default="timestamp")
    f.add_argument("--by")
    c = sub.add_parser("cohorts")
    c.add_argument("path", type=Path)
    c.add_argument("--by")
    r = sub.add_parser("retention")
    r.add_argument("path", type=Path)
    r.add_argument("--id", required=True)
    r.add_argument("--date", required=True)
    r.add_argument("--cohort-date")
    p = sub.add_parser("compare")
    p.add_argument("path", type=Path)
    p.add_argument("--date", required=True)
    p.add_argument("--launch", required=True, type=date.fromisoformat)
    p.add_argument("--metric", action="append", required=True)
    p.add_argument("--target", action="append", default=[])
    p.add_argument("--exclude-launch-period", action="store_true")
    p.add_argument("--period-days", type=int, default=7)
    for s in (f, c, r, p):
        s.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        rows = read_csv(args.path)
        if args.command == "funnel":
            res, md = funnel(rows, args.id, args.step, args.event_column, args.time_column, args.by), funnel_md
        elif args.command == "cohorts":
            res, md = cohorts(rows, args.by), cohorts_md
        elif args.command == "retention":
            res, md = retention(rows, args.id, args.date, args.cohort_date), retention_md
        else:
            res, md = compare(rows, args.date, args.launch, args.metric, args.target, args.exclude_launch_period,
                              args.period_days), compare_md
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    print(json.dumps(res, indent=2, default=str) if args.format == "json" else md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
