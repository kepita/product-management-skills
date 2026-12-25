#!/usr/bin/env python3
"""Willingness-to-pay analysis and price-change impact, computed the same way every time.

Commands
  vw       Van Westendorp price sensitivity from survey answers (columns too_cheap, cheap,
           expensive, too_expensive: the price each respondent gave for each question).
             vw survey.csv [--segment Mid-market] [--step 0.5]
           Reports the four intersections: the point of marginal cheapness (PMC), the optimal
           price point (OPP), the indifference price point (IPP) and the point of marginal
           expensiveness (PME). The acceptable range runs from PMC to PME.
  gg       Gabor-Granger demand from yes/no answers per price (columns buy_at_<price>).
             gg survey.csv [--segment …] [--seats 6000] [--intent-discount 0.5]
           Reports the share who'd buy at each price and a revenue index (price × share).
           With --seats, an annual revenue range; stated intent is discounted (default: half
           of those who say yes actually buy), because surveys overstate purchases.
  change   Impact of a list-price change on existing accounts (columns account, segment, plan,
           seats, list_price, discount, price_per_seat_month, arr_eur, renewal_month,
           price_locked_until).
             change accounts.csv --plan Pro --new-list 229 --as-of 2027-01-04 [--notice-days 90]
           Discounts are kept. Accounts get the new price at their first renewal that is at
           least --notice-days away and after any price lock. Reports the full-year uplift, how
           much lands in the current year, accounts affected and excluded, the largest
           increases, and the churn that would cancel the uplift.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict, defaultdict
from datetime import date, timedelta
from pathlib import Path


def read(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("no rows")
    return rows


def f(v) -> float:
    return float(str(v).strip().rstrip("%").replace(",", ""))


def crossing(grid, a, b):
    """First price where curve a - curve b changes sign, by linear interpolation."""
    for k in range(1, len(grid)):
        d0, d1 = a[k - 1] - b[k - 1], a[k] - b[k]
        if d0 == 0:
            return grid[k - 1]
        if d0 * d1 < 0 or d1 == 0:
            t = d0 / (d0 - d1)
            return round(grid[k - 1] + t * (grid[k] - grid[k - 1]), 2)
    return None


def van_westendorp(rows, step=0.5) -> OrderedDict:
    vals = {k: [f(r[k]) for r in rows] for k in ("too_cheap", "cheap", "expensive", "too_expensive")}
    n = len(rows)
    lo, hi = 0.0, max(vals["too_expensive"]) + step
    grid = [round(lo + i * step, 4) for i in range(int((hi - lo) / step) + 1)]
    share = lambda xs, p, below: sum(1 for x in xs if (x >= p if below else x <= p)) / n  # noqa: E731
    too_cheap = [share(vals["too_cheap"], p, True) for p in grid]
    cheap = [share(vals["cheap"], p, True) for p in grid]
    expensive = [share(vals["expensive"], p, False) for p in grid]
    too_exp = [share(vals["too_expensive"], p, False) for p in grid]
    not_cheap = [1 - c for c in cheap]
    not_exp = [1 - e for e in expensive]
    return OrderedDict(respondents=n,
                       pmc=crossing(grid, too_cheap, not_cheap), opp=crossing(grid, too_cheap, too_exp),
                       ipp=crossing(grid, cheap, expensive), pme=crossing(grid, too_exp, not_exp),
                       medians=OrderedDict((k, sorted(v)[n // 2]) for k, v in vals.items()))


def gabor_granger(rows, seats=None, intent_discount=0.5) -> OrderedDict:
    prices = sorted(float(c.split("_")[-1]) for c in rows[0] if c.startswith("buy_at_"))
    if not prices:
        raise ValueError("no buy_at_<price> columns")
    n = len(rows)
    out = []
    for p in prices:
        col = f"buy_at_{p:g}"
        s = sum(1 for r in rows if str(r[col]).strip().lower() in ("yes", "y", "1", "true")) / n
        row = OrderedDict(price=p, share_yes=round(s, 3), revenue_index=round(p * s, 2))
        if seats:
            row["annual_revenue_low"] = round(seats * p * 12 * s * intent_discount)
            row["annual_revenue_high"] = round(seats * p * 12 * s)
        out.append(row)
    best = max(out, key=lambda r: r["revenue_index"])
    return OrderedDict(respondents=n, prices=out, revenue_maximizing_price=best["price"],
                       intent_discount=intent_discount if seats else None)


def months_add(d: date, m: int) -> date:
    y, mo = divmod(d.month - 1 + m, 12)
    return date(d.year + y, mo + 1, 1)


def price_change(rows, plan, new_list, as_of, notice_days=90) -> OrderedDict:
    earliest = as_of + timedelta(days=notice_days)
    year_end = date(as_of.year, 12, 31)
    affected, excluded = [], []
    for r in rows:
        if r["plan"] != plan:
            continue
        seats = f(r["seats"])
        disc = f(r["discount"]) / 100 if "%" in str(r["discount"]) or f(r["discount"]) > 1 else f(r["discount"])
        old = f(r["price_per_seat_month"])
        new = round(f(new_list) * (1 - disc), 2)
        y, m = (int(x) for x in r["renewal_month"].split("-")[:2])
        renew = date(y, m, 1)
        while renew < earliest:
            renew = months_add(renew, 12)
        lock = (r.get("price_locked_until") or "").strip()
        if lock:
            lock_d = date.fromisoformat(lock)
            while renew <= lock_d:
                renew = months_add(renew, 12)
        uplift = (new - old) * seats * 12
        months_this_year = max(0, (year_end.year - renew.year) * 12 + 12 - renew.month + 1) if renew.year == as_of.year else 0
        item = OrderedDict(account=r["account"], segment=r["segment"], seats=seats, old_price=old, new_price=new,
                           increase_pct=round((new - old) / old, 4) if old else None, annual_uplift=round(uplift),
                           effective=renew.isoformat(), uplift_this_year=round(uplift * months_this_year / 12),
                           locked_until=lock or None, arr=f(r["arr_eur"]))
        (affected if renew.year == as_of.year else excluded).append(item)
    allx = affected + excluded
    full = sum(i["annual_uplift"] for i in allx)
    plan_arr = sum(i["arr"] for i in allx)
    this_year = sum(i["uplift_this_year"] for i in affected)
    by_seg = defaultdict(lambda: [0, 0.0])
    for i in allx:
        by_seg[i["segment"]][0] += 1
        by_seg[i["segment"]][1] += i["annual_uplift"]
    return OrderedDict(plan=plan, new_list=f(new_list), as_of=as_of.isoformat(), notice_days=notice_days,
                       accounts=len(allx), plan_arr=round(plan_arr), full_year_uplift=round(full),
                       uplift_pct=round(full / plan_arr, 4) if plan_arr else None,
                       accounts_changing_this_year=len(affected), uplift_this_year=round(this_year),
                       accounts_not_until_next_year=len(excluded),
                       locked_accounts=sum(1 for i in allx if i["locked_until"]),
                       churn_break_even_arr_share=round(full / (plan_arr + full), 4) if plan_arr else None,
                       by_segment={k: OrderedDict(accounts=v[0], annual_uplift=round(v[1])) for k, v in by_seg.items()},
                       largest_increases=sorted(allx, key=lambda i: -i["annual_uplift"])[:5])


def vw_md(r) -> str:
    return ("# Van Westendorp price sensitivity\n\n"
            f"{r['respondents']} respondents.\n\n| Point | Price |\n|---|---|\n"
            f"| Point of marginal cheapness (PMC) | {r['pmc']} |\n| Optimal price point (OPP) | {r['opp']} |\n"
            f"| Indifference price point (IPP) | {r['ipp']} |\n| Point of marginal expensiveness (PME) | {r['pme']} |\n\n"
            f"Acceptable range: **{r['pmc']} to {r['pme']}**. Medians: " + ", ".join(f"{k} {v:g}" for k, v in r["medians"].items()) + ".\n")


def gg_md(r) -> str:
    rev = "annual_revenue_low" in r["prices"][0]
    lines = ["# Gabor-Granger demand", "", f"{r['respondents']} respondents.", "",
             "| Price | Would buy | Revenue index |" + (" Annual revenue (discounted intent – stated intent) |" if rev else ""),
             "|---|---|---|" + ("---|" if rev else "")]
    for p in r["prices"]:
        extra = f" {p['annual_revenue_low']:,} – {p['annual_revenue_high']:,} |" if rev else ""
        lines.append(f"| {p['price']:g} | {p['share_yes']:.0%} | {p['revenue_index']} |{extra}")
    lines += ["", f"Revenue-maximizing price among those tested: **{r['revenue_maximizing_price']:g}**. Stated intent overstates real purchases."]
    return "\n".join(lines) + "\n"


def change_md(r) -> str:
    lines = ["# Price change impact", "",
             f"{r['plan']} to {r['new_list']:g} list, as of {r['as_of']}, with {r['notice_days']} days' notice; discounts kept.", "",
             "| Measure | Value |", "|---|---|",
             f"| Accounts on the plan | {r['accounts']} (ARR {r['plan_arr']:,}) |",
             f"| Full-year uplift once everyone has renewed | {r['full_year_uplift']:,} ({r['uplift_pct']:.1%}) |",
             f"| Accounts changing this year | {r['accounts_changing_this_year']} |",
             f"| Uplift landing this year | {r['uplift_this_year']:,} |",
             f"| Accounts not until next year (notice period or price lock) | {r['accounts_not_until_next_year']} |",
             f"| Accounts with a price lock | {r['locked_accounts']} |",
             f"| Churn that would cancel the uplift (share of the plan's ARR) | {r['churn_break_even_arr_share']:.1%} |", "",
             "| Largest increases | Seats | Old → new price | Annual uplift | Effective |", "|---|---|---|---|---|"]
    for i in r["largest_increases"]:
        lines.append(f"| {i['account']} | {i['seats']:g} | {i['old_price']:g} → {i['new_price']:g} | {i['annual_uplift']:,} | {i['effective']} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("vw"); v.add_argument("path", type=Path); v.add_argument("--segment"); v.add_argument("--step", type=float, default=0.5)
    g = sub.add_parser("gg"); g.add_argument("path", type=Path); g.add_argument("--segment"); g.add_argument("--seats", type=float)
    g.add_argument("--intent-discount", type=float, default=0.5)
    c = sub.add_parser("change"); c.add_argument("path", type=Path); c.add_argument("--plan", required=True)
    c.add_argument("--new-list", type=float, required=True); c.add_argument("--as-of", type=date.fromisoformat, required=True)
    c.add_argument("--notice-days", type=int, default=90)
    for p in (v, g, c):
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        rows = read(args.path)
        if getattr(args, "segment", None):
            rows = [r for r in rows if r.get("segment") == args.segment]
            if not rows:
                raise ValueError(f"no rows for segment '{args.segment}'")
        if args.command == "vw":
            res, md = van_westendorp(rows, args.step), vw_md
        elif args.command == "gg":
            res, md = gabor_granger(rows, args.seats, args.intent_discount), gg_md
        else:
            res, md = price_change(rows, args.plan, args.new_list, args.as_of, args.notice_days), change_md
            if not res["accounts"]:
                raise ValueError(f"no accounts on plan '{args.plan}'")
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    print(json.dumps(res, indent=2, default=str) if args.format == "json" else md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
