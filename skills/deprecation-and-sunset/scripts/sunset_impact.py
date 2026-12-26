#!/usr/bin/env python3
"""Customer impact and notice timeline for sunsetting a feature or product.

Commands
  impact    Join feature usage with accounts.
              impact usage.csv --accounts accounts.csv [--heavy 50] [--contract "Name=note" ...]
            usage.csv needs an account column and a share column (default
            share_of_planning_sessions_in_classic_pct; set with --share-column); accounts.csv needs
            account, segment, arr_eur and renewal_month. Reports affected accounts and ARR by
            segment, heavy users (share at or above --heavy), the main reasons for still using it
            (column main_reason, if present), accounts with a contract note, and renewals before
            --shutdown.
  timeline  A notice timeline working back from the shutdown date.
              timeline --shutdown 2027-06-30 --today 2027-02-01 [--notice 90,60,30,7] [--min-notice-days 60]
            Weekend dates move to the Friday before. Reports whether the first notice still
            meets --min-notice-days from --today, and the latest shutdown date that would.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, OrderedDict, defaultdict
from datetime import date, timedelta
from pathlib import Path


def read(p: Path) -> list[dict]:
    with open(p, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError(f"{p} has no rows")
    return rows


def impact(usage, accounts, heavy=50.0, share_col="share_of_planning_sessions_in_classic_pct", contracts=(), shutdown=None) -> OrderedDict:
    acc = {a["account"]: a for a in accounts}
    notes = dict(c.split("=", 1) for c in contracts)
    missing = [u["account"] for u in usage if u["account"] not in acc]
    if missing:
        raise ValueError("accounts not found in the accounts file: " + ", ".join(missing[:5]))
    seg = defaultdict(lambda: [0, 0, 0, 0])  # accounts, arr, heavy accounts, heavy arr
    heavy_list, reasons, renewals = [], Counter(), []
    for u in usage:
        a = acc[u["account"]]
        arr, share = float(a["arr_eur"]), float(u[share_col])
        s = seg[a["segment"]]
        s[0] += 1
        s[1] += arr
        if share >= heavy:
            s[2] += 1
            s[3] += arr
            heavy_list.append(OrderedDict(account=u["account"], segment=a["segment"], share_pct=share, arr=arr,
                                          reason=u.get("main_reason", ""), contract=notes.get(u["account"], "")))
        if u.get("main_reason"):
            reasons[u["main_reason"]] += 1
        if shutdown and a.get("renewal_month") and a["renewal_month"] <= shutdown.strftime("%Y-%m"):
            renewals.append(f"{u['account']} ({a['renewal_month']})")
    tot_arr = sum(v[1] for v in seg.values())
    return OrderedDict(accounts=len(usage), arr=round(tot_arr), heavy_threshold_pct=heavy,
                       heavy_accounts=sum(v[2] for v in seg.values()), heavy_arr=round(sum(v[3] for v in seg.values())),
                       by_segment=OrderedDict((k, OrderedDict(accounts=v[0], arr=round(v[1]), heavy_accounts=v[2], heavy_arr=round(v[3])))
                                              for k, v in sorted(seg.items())),
                       heavy_users=sorted(heavy_list, key=lambda x: -x["arr"]), reasons=reasons.most_common(),
                       contract_notes=[f"{k}: {v}" for k, v in notes.items()], renewals_before_shutdown=renewals)


def friday_before_weekend(d: date) -> date:
    return d - timedelta(days=d.weekday() - 4) if d.weekday() >= 5 else d


def timeline(shutdown: date, today: date, notice=(90, 60, 30, 7), min_notice=60) -> OrderedDict:
    steps = [OrderedDict(label=f"T-{n}", date=friday_before_weekend(shutdown - timedelta(days=n)).isoformat()) for n in sorted(notice, reverse=True)]
    steps.append(OrderedDict(label="Shutdown", date=shutdown.isoformat()))
    first = date.fromisoformat(steps[0]["date"])
    ok = (shutdown - today).days >= min_notice and first >= today
    earliest = today + timedelta(days=max(max(notice), min_notice))
    while earliest.weekday() >= 5:  # a shutdown on a weekday
        earliest += timedelta(days=1)
    return OrderedDict(shutdown=shutdown.isoformat(), today=today.isoformat(), steps=steps,
                       days_until_shutdown=(shutdown - today).days, min_notice_days=min_notice,
                       feasible=ok, earliest_shutdown_with_full_timeline=earliest.isoformat())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    i = sub.add_parser("impact")
    i.add_argument("usage", type=Path)
    i.add_argument("--accounts", type=Path, required=True)
    i.add_argument("--heavy", type=float, default=50)
    i.add_argument("--share-column", default="share_of_planning_sessions_in_classic_pct")
    i.add_argument("--contract", action="append", default=[])
    i.add_argument("--shutdown", type=date.fromisoformat)
    t = sub.add_parser("timeline")
    t.add_argument("--shutdown", type=date.fromisoformat, required=True)
    t.add_argument("--today", type=date.fromisoformat, required=True)
    t.add_argument("--notice", default="90,60,30,7")
    t.add_argument("--min-notice-days", type=int, default=60)
    for p in (i, t):
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        if args.command == "impact":
            res = impact(read(args.usage), read(args.accounts), args.heavy, args.share_column, args.contract, args.shutdown)
        else:
            res = timeline(args.shutdown, args.today, [int(x) for x in args.notice.split(",")], args.min_notice_days)
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    if args.command == "impact":
        lines = ["# Sunset impact", "", f"{res['accounts']} accounts use it (ARR {res['arr']:,}); {res['heavy_accounts']} rely on it heavily "
                 f"(≥ {res['heavy_threshold_pct']:g}% of use), ARR {res['heavy_arr']:,}.", "",
                 "| Segment | Accounts | ARR | Heavy accounts | Heavy ARR |", "|---|---|---|---|---|"]
        lines += [f"| {k} | {v['accounts']} | {v['arr']:,} | {v['heavy_accounts']} | {v['heavy_arr']:,} |" for k, v in res["by_segment"].items()]
        lines += ["", "| Heavy user | Segment | Share | ARR | Main reason | Contract |", "|---|---|---|---|---|---|"]
        lines += [f"| {h['account']} | {h['segment']} | {h['share_pct']:g}% | {h['arr']:,.0f} | {h['reason']} | {h['contract']} |" for h in res["heavy_users"]]
        if res["reasons"]:
            lines += ["", "Main reasons: " + "; ".join(f"{r} ({n})" for r, n in res["reasons"]) + "."]
        if res["renewals_before_shutdown"]:
            lines += ["", "Renewals before the shutdown: " + ", ".join(res["renewals_before_shutdown"]) + "."]
    else:
        lines = ["# Notice timeline", "", "| Step | Date |", "|---|---|"] + [f"| {s['label']} | {s['date']} |" for s in res["steps"]]
        lines += ["", f"{res['days_until_shutdown']} days from today ({res['today']}) to the shutdown; minimum notice {res['min_notice_days']} days → "
                  + ("feasible." if res["feasible"] else f"**not feasible**; earliest shutdown with the full timeline: {res['earliest_shutdown_with_full_timeline']}.")]
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
