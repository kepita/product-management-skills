#!/usr/bin/env python3
"""Rank candidates with RICE, ICE or WSJF, and show how stable the ranking is.

Input: a CSV with one row per candidate. Default column names (change with flags):
  key, item, reach_accounts_per_quarter, impact, confidence_pct, effort_person_months,
  business_value, time_criticality, risk_reduction, job_size

Methods
  rice   reach × impact × confidence ÷ effort  (Intercom's RICE)
  ice    impact × confidence × ease, with ease = 1 ÷ effort, rescaled 1–10
  wsjf   cost of delay ÷ job size, with cost of delay = business value + time criticality +
         risk reduction (SAFe's WSJF)

  python scripts/prioritize.py candidates.csv --method rice [--method wsjf]
      [--sensitivity 0.2] [--format json]

Items missing an input are listed separately, not ranked with a guessed value.
--sensitivity varies each item's own uncertain inputs (confidence and effort for RICE and ICE;
job size for WSJF) by ± that share and reports the best and worst rank it could reach, so a
ranking that flips on small changes is visible. With two methods, a comparison shows where
they disagree. The report ends with the inputs behind the scores, so a reader can challenge them.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import OrderedDict
from pathlib import Path

COLS = dict(key="key", item="item", reach="reach_accounts_per_quarter", impact="impact", confidence="confidence_pct",
            effort="effort_person_months", bv="business_value", tc="time_criticality", rr="risk_reduction", size="job_size")
NEEDS = {"rice": ["reach", "impact", "confidence", "effort"], "ice": ["impact", "confidence", "effort"], "wsjf": ["bv", "tc", "rr", "size"]}


LABELS = dict(reach="Reach", impact="Impact", confidence="Confidence %", effort="Effort", bv="Business value",
              tc="Time criticality", rr="Risk reduction", size="Job size")


def num(v):
    t = str(v or "").strip().rstrip("%")
    return float(t) if t else None


def score(method: str, x: dict) -> float:
    if method == "rice":
        return x["reach"] * x["impact"] * (x["confidence"] / 100) / x["effort"]
    if method == "ice":
        return x["impact"] * (x["confidence"] / 10) * (10 / max(x["effort"], 0.1))
    return (x["bv"] + x["tc"] + x["rr"]) / x["size"]


def rank(method: str, items: list[dict], sens: float = 0.0) -> OrderedDict:
    ok = [i for i in items if all(i[c] is not None for c in NEEDS[method])]
    missing = [f"{i['key']} {i['item']}: missing " + ", ".join(COLS[c] for c in NEEDS[method] if i[c] is None)
               for i in items if i not in ok]
    for i in ok:
        i[f"{method}_score"] = score(method, i)
    ordered = sorted(ok, key=lambda i: -i[f"{method}_score"])
    rows = []
    for pos, i in enumerate(ordered, 1):
        row = OrderedDict(rank=pos, key=i["key"], item=i["item"], score=round(i[f"{method}_score"], 2))
        if sens:
            others = [o[f"{method}_score"] for o in ordered if o is not i]
            variants = []
            for f in (1 - sens, 1 + sens):
                v = dict(i)
                if method in ("rice", "ice"):
                    lo = dict(v, confidence=min(100, v["confidence"] * f), effort=v["effort"] / f)  # better case when f > 1
                    variants.append(score(method, lo))
                else:
                    variants.append(score(method, dict(v, size=v["size"] / f)))
            best, worst = max(variants), min(variants)
            row["best_rank"] = 1 + sum(1 for s in others if s > best)
            row["worst_rank"] = 1 + sum(1 for s in others if s > worst)
        rows.append(row)
    return OrderedDict(method=method, ranked=rows, not_ranked=missing)


def load(path: Path, cols: dict) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("no rows")
    if cols["key"] not in rows[0]:
        raise ValueError(f"column '{cols['key']}' not in the file")
    out = []
    for r in rows:
        d = dict(key=r.get(cols["key"], "").strip(), item=r.get(cols["item"], "").strip(),
                 depends_on=(r.get("depends_on") or "").strip(), note=(r.get("note") or "").strip())
        for k in ("reach", "impact", "confidence", "effort", "bv", "tc", "rr", "size"):
            d[k] = num(r.get(cols[k]))
        for k in ("effort", "size"):
            if d[k] is not None and d[k] <= 0:
                raise ValueError(f"{d['key']}: {cols[k]} must be positive")
        out.append(d)
    return out


def to_md(results, items) -> str:
    lines = ["# Prioritization", ""]
    for r in results:
        lines += [f"## {r['method'].upper()}", ""]
        sens = r["ranked"] and "best_rank" in r["ranked"][0]
        lines += ["| Rank | Key | Item | Score |" + (" Rank range |" if sens else ""), "|---|---|---|---|" + ("---|" if sens else "")]
        for x in r["ranked"]:
            rr = f" {x['best_rank']}–{x['worst_rank']} |" if sens else ""
            lines.append(f"| {x['rank']} | {x['key']} | {x['item']} | {x['score']} |{rr}")
        if r["not_ranked"]:
            lines += ["", "**Not ranked (missing inputs):**"] + [f"- {m}" for m in r["not_ranked"]]
        lines.append("")
    if len(results) == 2:
        a, b = results
        pa = {x["key"]: x["rank"] for x in a["ranked"]}
        pb = {x["key"]: x["rank"] for x in b["ranked"]}
        diffs = sorted(((abs(pa[k] - pb[k]), k) for k in pa if k in pb), reverse=True)
        lines += [f"## Where {a['method'].upper()} and {b['method'].upper()} disagree", "",
                  f"| Key | {a['method'].upper()} rank | {b['method'].upper()} rank |", "|---|---|---|"]
        for d, k in diffs[:6]:
            if d >= 3:
                lines.append(f"| {k} | {pa[k]} | {pb[k]} |")
        lines.append("")
    used = [c for c in LABELS if any(c in NEEDS[r["method"]] for r in results)]
    lines += ["## Inputs behind the scores", "", "| Key | " + " | ".join(LABELS[c] for c in used) + " |",
              "|---|" + "---|" * len(used)]
    for i in items:
        lines.append(f"| {i['key']} | " + " | ".join("missing" if i[c] is None else f"{i[c]:g}" for c in used) + " |")
    lines.append("")
    deps = [f"{i['key']}: depends on {i['depends_on']}" for i in items if i["depends_on"]]
    if deps:
        lines += ["## Dependencies (check before committing)", ""] + [f"- {d}" for d in deps]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--method", action="append", choices=["rice", "ice", "wsjf"])
    parser.add_argument("--sensitivity", type=float, default=0.2)
    for k, v in COLS.items():
        parser.add_argument(f"--col-{k}", default=v)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    cols = {k: getattr(args, f"col_{k}") for k in COLS}
    try:
        items = load(args.path, cols)
        results = [rank(m, [dict(i) for i in items], args.sensitivity) for m in (args.method or ["rice"])]
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't rank: {exc}\n")
        return 1
    print(json.dumps(results, indent=2) if args.format == "json" else to_md(results, items), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
