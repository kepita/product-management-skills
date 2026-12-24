#!/usr/bin/env python3
"""Deterministic checks for product and technology due diligence.

Commands
  licences       Classify open-source licences in a dependency list (CSV with package, version,
                 licence and optionally used_in). Risk levels:
                   high     strong or network copyleft (AGPL, SSPL, GPL), and anything "modified"
                            or "network-facing" under those
                   medium   weak copyleft (LGPL, MPL, EPL, CDDL, EUPL) and unknown or missing licences
                   low      permissive (MIT, Apache, BSD, ISC, Unlicense, Zlib)
                 The risk depends on how the code is used and distributed: this is a screen for
                 the legal review, not legal advice.
                   licences dependencies.csv
  concentration  Customer revenue concentration (CSV with a customer column and a revenue column):
                 total, customer count, share of the largest 1, 5 and 10, the Herfindahl index,
                 and, with --end-column and --as-of, the share of revenue up for renewal within
                 --months.
                   concentration customers.csv --value arr_eur [--name customer]
                       [--end-column contract_end --as-of 2026-12-23 --months 6]
Exit 1 if the file can't be read or a column is missing. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import OrderedDict
from datetime import date
from pathlib import Path

HIGH = re.compile(r"\b(AGPL|SSPL|GPL)\b", re.I)
WEAK = re.compile(r"\b(LGPL|MPL|EPL|CDDL|EUPL|OSL)\b", re.I)
PERMISSIVE = re.compile(r"\b(MIT|APACHE|BSD|ISC|UNLICENSE|ZLIB|0BSD|CC0)\b", re.I)


def classify(licence: str, used_in: str = "") -> tuple[str, str]:
    lic = (licence or "").strip()
    if not lic or lic.upper() in ("UNKNOWN", "NOASSERTION", "NONE", "?"):
        return "medium", "licence unknown: find it before relying on the package"
    if re.search(r"\bLGPL\b", lic, re.I) or WEAK.search(lic):
        return "medium", "weak copyleft: obligations for modified files or linking"
    if HIGH.search(lic):
        note = "strong copyleft"
        if re.search(r"AGPL|SSPL", lic, re.I):
            note = "network copyleft: offering it as a service can oblige you to publish your source"
        if re.search(r"modif|fork|network", used_in or "", re.I):
            note += "; used modified or network-facing"
        return "high", note
    if PERMISSIVE.search(lic):
        return "low", "permissive"
    return "medium", "unrecognized licence: review it"


def licences(rows) -> OrderedDict:
    out = []
    for r in rows:
        risk, note = classify(r.get("licence", ""), r.get("used_in", ""))
        out.append(OrderedDict(package=r.get("package", ""), version=r.get("version", ""), licence=r.get("licence", ""),
                               used_in=r.get("used_in", ""), risk=risk, note=note))
    order = {"high": 0, "medium": 1, "low": 2}
    out.sort(key=lambda x: (order[x["risk"]], x["package"]))
    counts = OrderedDict((k, sum(1 for x in out if x["risk"] == k)) for k in ("high", "medium", "low"))
    return OrderedDict(packages=len(out), counts=counts, items=out)


def licences_md(r) -> str:
    c = r["counts"]
    lines = ["# Licence screen", "", f"{r['packages']} packages: {c['high']} high, {c['medium']} medium, {c['low']} low risk. "
             "A screen for legal review, not legal advice.", "",
             "| Risk | Package | Version | Licence | Used in | Note |", "|---|---|---|---|---|---|"]
    for x in r["items"]:
        risk = f"**{x['risk']}**" if x["risk"] == "high" else x["risk"]
        lines.append(f"| {risk} | {x['package']} | {x['version']} | {x['licence']} | {x['used_in']} | {x['note']} |")
    return "\n".join(lines) + "\n"


def concentration(rows, value, name="customer", end_col=None, as_of=None, months=6) -> OrderedDict:
    items = []
    for r in rows:
        text = str(r[value]).strip().replace(",", "")
        items.append((r.get(name, ""), float(text) if text else 0.0, r.get(end_col, "") if end_col else ""))
    items.sort(key=lambda x: -x[1])
    total = sum(v for _, v, _ in items)
    if total <= 0:
        raise ValueError("total revenue is zero")
    share = lambda n: round(sum(v for _, v, _ in items[:n]) / total, 4)  # noqa: E731
    hhi = round(sum((v / total * 100) ** 2 for _, v, _ in items), 0)
    out = OrderedDict(total=total, customers=len(items), top1=share(1), top5=share(5), top10=share(10), hhi=hhi,
                      largest=OrderedDict((n, round(v / total, 4)) for n, v, _ in items[:5]), flags=[])
    if out["top1"] > 0.2:
        out["flags"].append(f"Largest customer is {out['top1']:.0%} of revenue (above 20%)")
    if out["top5"] > 0.5:
        out["flags"].append(f"Top 5 customers are {out['top5']:.0%} of revenue (above 50%)")
    if end_col and as_of:
        limit = as_of.year * 12 + as_of.month + months
        due = []
        for n, v, e in items:
            if not e:
                continue
            try:
                d = date.fromisoformat(e.strip()[:10])
            except ValueError:
                raise ValueError(f"{n}: contract end '{e}' isn't a valid date (YYYY-MM-DD)")
            if d >= as_of and d.year * 12 + d.month <= limit:
                due.append((n, v, e))
        out["renewing_within_months"] = months
        out["renewing_share"] = round(sum(v for _, v, _ in due) / total, 4)
        out["renewing"] = [OrderedDict(customer=n, share=round(v / total, 4), contract_end=e) for n, v, e in due[:10]]
    return out


def concentration_md(r) -> str:
    lines = ["# Customer concentration", "",
             f"{r['customers']} customers, total {r['total']:,.0f}. Largest 1: {r['top1']:.0%} · top 5: {r['top5']:.0%} · "
             f"top 10: {r['top10']:.0%} · Herfindahl index: {r['hhi']:,.0f} (0–10,000; above 2,500 is highly concentrated).", "",
             "| Customer | Share |", "|---|---|"] + [f"| {n} | {s:.1%} |" for n, s in r["largest"].items()]
    if "renewing_share" in r:
        lines += ["", f"Revenue with contracts ending within {r['renewing_within_months']} months: {r['renewing_share']:.0%}.", "",
                  "| Customer | Share | Contract end |", "|---|---|---|"] + [f"| {x['customer']} | {x['share']:.1%} | {x['contract_end']} |" for x in r["renewing"]]
    if r["flags"]:
        lines += ["", "## Flags", ""] + [f"- {f}" for f in r["flags"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    li = sub.add_parser("licences")
    li.add_argument("path", type=Path)
    co = sub.add_parser("concentration")
    co.add_argument("path", type=Path)
    co.add_argument("--value", required=True)
    co.add_argument("--name", default="customer")
    co.add_argument("--end-column")
    co.add_argument("--as-of", type=date.fromisoformat)
    co.add_argument("--months", type=int, default=6)
    for p in (li, co):
        p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows:
            raise ValueError("no rows")
        if args.command == "licences":
            if "licence" not in rows[0]:
                raise ValueError("the CSV needs a 'licence' column")
            res, md = licences(rows), licences_md
        else:
            if args.value not in rows[0]:
                raise ValueError(f"column '{args.value}' not in the file")
            res, md = concentration(rows, args.value, args.name, args.end_column, args.as_of, args.months), concentration_md
    except (OSError, ValueError, KeyError) as exc:
        sys.stderr.write(f"Can't check: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
