#!/usr/bin/env python3
"""SaaS unit economics and headcount cost, computed the same way every time.

Commands
  saas       From a quarterly P&L CSV with columns quarter, arr_start, new_arr, expansion_arr,
             churned_arr, arr_end, revenue, cost_of_revenue, rnd, sales_and_marketing, g_and_a,
             new_accounts. Reports per quarter and for the whole period:
               gross margin, CAC (sales and marketing per new account), new ARR per new account,
               CAC payback (months of gross-margin ARR to repay CAC), annualized gross ARR churn,
               net revenue retention (approximated from the period's expansion and churn),
               LTV (new ARR per account × gross margin ÷ annual churn, capped at --max-life years),
               LTV/CAC, R&D and S&M as a share of revenue, operating margin, ARR growth and
               the Rule of 40 (ARR growth % + operating margin %).
             --new-business-share is the share of sales and marketing spent on new customers
             (default 1.0, which overstates CAC if part of it serves existing customers).
               saas pnl.csv [--quarters 2026-Q1,2026-Q2] [--new-business-share 0.8] [--max-life 7]
  headcount  Cost of a headcount plan. CSV columns: role, people, start_month (1–12; 1 = all
             year), monthly_cost (fully loaded, any currency unit). Reports cost per role,
             per quarter and in total, plus the full-year run-rate at the end of the year.
               headcount plan.csv

Assumptions are printed with the results. This is management arithmetic, not accounting:
revenue recognition, capitalization and tax treatment are for finance to confirm.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path

NEEDED = ["quarter", "arr_start", "new_arr", "expansion_arr", "churned_arr", "arr_end", "revenue",
          "cost_of_revenue", "rnd", "sales_and_marketing", "g_and_a", "new_accounts"]


def f(row, key):
    text = str(row.get(key, "")).strip().replace(",", "")
    return float(text) if text else 0.0


def metrics(rows, share=1.0, max_life=7.0) -> OrderedDict:
    q = len(rows)
    tot = {k: sum(f(r, k) for r in rows) for k in NEEDED[1:]}
    arr0, arr1 = f(rows[0], "arr_start"), f(rows[-1], "arr_end")
    out = OrderedDict(quarters=[r["quarter"] for r in rows], assumptions=OrderedDict(
        new_business_share_of_sm=share, max_customer_life_years=max_life,
        churn="gross ARR churn ÷ average starting ARR, annualized",
        nrr="1 + (expansion − churn) ÷ starting ARR, annualized over the period"))
    gm = (tot["revenue"] - tot["cost_of_revenue"]) / tot["revenue"]
    cac = tot["sales_and_marketing"] * share / tot["new_accounts"] if tot["new_accounts"] else None
    arr_per_new = tot["new_arr"] / tot["new_accounts"] if tot["new_accounts"] else None
    avg_start = sum(f(r, "arr_start") for r in rows) / q
    churn_annual = tot["churned_arr"] / avg_start * (4 / q)
    nrr = 1 + (tot["expansion_arr"] - tot["churned_arr"]) / arr0 * (4 / q)
    life = min(1 / churn_annual, max_life) if churn_annual > 0 else max_life
    ltv = arr_per_new * gm * life if arr_per_new else None
    payback = cac / (arr_per_new * gm / 12) if (cac and arr_per_new) else None
    op = tot["revenue"] - tot["cost_of_revenue"] - tot["rnd"] - tot["sales_and_marketing"] - tot["g_and_a"]
    growth_annual = (arr1 / arr0) ** (4 / q) - 1
    op_margin = op / tot["revenue"]
    out["period"] = OrderedDict(
        revenue=tot["revenue"], gross_margin=round(gm, 4), operating_result=round(op, 2), operating_margin=round(op_margin, 4),
        arr_start=arr0, arr_end=arr1, arr_growth_annualized=round(growth_annual, 4),
        new_accounts=tot["new_accounts"], cac=None if cac is None else round(cac, 2),
        new_arr_per_new_account=None if arr_per_new is None else round(arr_per_new, 2),
        cac_payback_months=None if payback is None else round(payback, 1),
        gross_arr_churn_annual=round(churn_annual, 4), net_revenue_retention=round(nrr, 4),
        customer_life_years_used=round(life, 2), ltv=None if ltv is None else round(ltv, 2),
        ltv_to_cac=None if not (ltv and cac) else round(ltv / cac, 2),
        rnd_share_of_revenue=round(tot["rnd"] / tot["revenue"], 4),
        sm_share_of_revenue=round(tot["sales_and_marketing"] / tot["revenue"], 4),
        rule_of_40=round((growth_annual + op_margin) * 100, 1))
    per = []
    for r in rows:
        rev = f(r, "revenue")
        n = f(r, "new_accounts")
        c = f(r, "sales_and_marketing") * share / n if n else None
        a = f(r, "new_arr") / n if n else None
        g = (rev - f(r, "cost_of_revenue")) / rev if rev else None
        per.append(OrderedDict(quarter=r["quarter"], type=r.get("type", ""), revenue=rev, gross_margin=None if g is None else round(g, 4),
                               cac=None if c is None else round(c, 2), new_arr_per_new_account=None if a is None else round(a, 2),
                               cac_payback_months=None if not (c and a and g) else round(c / (a * g / 12), 1),
                               operating_result=round(rev - f(r, "cost_of_revenue") - f(r, "rnd") - f(r, "sales_and_marketing") - f(r, "g_and_a"), 2)))
    out["by_quarter"] = per
    return out


def saas_md(m: dict) -> str:
    p = m["period"]
    pct = lambda x: f"{x:.1%}"  # noqa: E731
    lines = ["# Unit economics", "", f"Period: {', '.join(m['quarters'])}.", "",
             "| Metric | Value |", "|---|---|",
             f"| Revenue | {p['revenue']:,.0f} |", f"| Gross margin | {pct(p['gross_margin'])} |",
             f"| Operating result (margin) | {p['operating_result']:,.0f} ({pct(p['operating_margin'])}) |",
             f"| ARR start → end (growth, annualized) | {p['arr_start']:,.0f} → {p['arr_end']:,.0f} ({pct(p['arr_growth_annualized'])}) |",
             f"| New accounts | {p['new_accounts']:,.0f} |",
             f"| CAC | {p['cac']:,.0f} |", f"| New ARR per new account | {p['new_arr_per_new_account']:,.0f} |",
             f"| CAC payback | {p['cac_payback_months']} months |",
             f"| Gross ARR churn (annual) | {pct(p['gross_arr_churn_annual'])} |",
             f"| Net revenue retention | {pct(p['net_revenue_retention'])} |",
             f"| LTV (customer life used: {p['customer_life_years_used']} years) | {p['ltv']:,.0f} |",
             f"| LTV / CAC | {p['ltv_to_cac']} |",
             f"| R&D / revenue | {pct(p['rnd_share_of_revenue'])} |", f"| S&M / revenue | {pct(p['sm_share_of_revenue'])} |",
             f"| Rule of 40 | {p['rule_of_40']} |", "",
             "| Quarter | Type | Revenue | Gross margin | CAC | New ARR per account | Payback (months) | Operating result |",
             "|---|---|---|---|---|---|---|---|"]
    for r in m["by_quarter"]:
        lines.append(f"| {r['quarter']} | {r['type']} | {r['revenue']:,.0f} | {pct(r['gross_margin'])} | {r['cac']:,.0f} | "
                     f"{r['new_arr_per_new_account']:,.0f} | {r['cac_payback_months']} | {r['operating_result']:,.0f} |")
    a = m["assumptions"]
    lines += ["", "**Assumptions:** "
              f"{a['new_business_share_of_sm']:.0%} of sales and marketing is spent on new customers; "
              f"churn is {a['churn']}; NRR is {a['nrr']}; customer life is capped at {a['max_customer_life_years']:g} years. "
              "Management arithmetic, not accounting."]
    return "\n".join(lines) + "\n"


def headcount(rows) -> OrderedDict:
    by_role, quarters = OrderedDict(), [0.0] * 4
    run_rate = 0.0
    for r in rows:
        people, start, cost = f(r, "people"), int(f(r, "start_month") or 1), f(r, "monthly_cost")
        if not 1 <= start <= 12:
            raise ValueError(f"{r.get('role')}: start_month must be 1–12")
        months = 13 - start
        total = people * cost * months
        for m in range(start, 13):
            quarters[(m - 1) // 3] += people * cost
        run_rate += people * cost * 12
        key = r.get("role", "?")
        prev = by_role.get(key, OrderedDict(people=0.0, cost=0.0))
        by_role[key] = OrderedDict(people=prev["people"] + people, cost=prev["cost"] + total)
    return OrderedDict(by_role=by_role, by_quarter=[round(x, 2) for x in quarters], total=round(sum(quarters), 2),
                       people_end_of_year=sum(v["people"] for v in by_role.values()), run_rate_next_year=round(run_rate, 2))


def headcount_md(h: dict) -> str:
    lines = ["# Headcount cost", "", "| Role | People (end of year) | Cost this year |", "|---|---|---|"]
    for role, v in h["by_role"].items():
        lines.append(f"| {role} | {v['people']:g} | {v['cost']:,.0f} |")
    lines += ["", "| Q1 | Q2 | Q3 | Q4 | Total | Full-year run-rate at year end |", "|---|---|---|---|---|---|",
              "| " + " | ".join(f"{x:,.0f}" for x in h["by_quarter"]) + f" | {h['total']:,.0f} | {h['run_rate_next_year']:,.0f} |"]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("saas")
    s.add_argument("path", type=Path)
    s.add_argument("--quarters", help="comma-separated quarters to include (default: all)")
    s.add_argument("--new-business-share", type=float, default=1.0)
    s.add_argument("--max-life", type=float, default=7.0)
    h = sub.add_parser("headcount")
    h.add_argument("path", type=Path)
    for p in (s, h):
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows:
            raise ValueError("no rows")
        if args.command == "saas":
            missing = [c for c in NEEDED if c not in rows[0]]
            if missing:
                raise ValueError(f"missing columns: {', '.join(missing)}")
            if args.quarters:
                keep = [q.strip() for q in args.quarters.split(",")]
                rows = [r for r in rows if r["quarter"] in keep]
                if not rows:
                    raise ValueError("none of the --quarters are in the file")
            if not 0 < args.new_business_share <= 1:
                raise ValueError("--new-business-share must be between 0 and 1")
            res, md = metrics(rows, args.new_business_share, args.max_life), saas_md
        else:
            res, md = headcount(rows), headcount_md
    except (OSError, ValueError, KeyError, ZeroDivisionError) as exc:
        sys.stderr.write(f"Can't compute: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
