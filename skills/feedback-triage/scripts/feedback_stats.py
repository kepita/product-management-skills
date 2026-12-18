#!/usr/bin/env python3
"""Aggregate tagged customer feedback into counts you can prioritize with.

Input: a CSV of feedback items with at least: id, text, and tags (several tags separated
by ";"). Optional columns used when present: date (YYYY-MM-DD), source, customer, segment,
arr_eur. Tagging is done beforehand (by you or Claude); this script only counts.

Per tag it reports: items, distinct customers, ARR of those customers (each customer
counted once, at its highest listed ARR), segments, sources, first and last date, a weekly
trend, and example item ids. It also lists untagged items, likely duplicates (very similar
texts) and items that contain contact details, which must be redacted before sharing.

  python scripts/feedback_stats.py feedback-tagged.csv
  python scripts/feedback_stats.py feedback-tagged.csv --format json --similarity 0.8

Standard library only; deterministic.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<![\w-])\+?\d[\d \-]{7,}\d(?![\w-])")


def read_items(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError("the CSV has no rows")
    for col in ("id", "text", "tags"):
        if col not in rows[0]:
            raise ValueError(f"missing column '{col}' (tag the items first)")
    items = []
    for row in rows:
        try:
            arr = float(row.get("arr_eur") or 0)
        except ValueError:
            arr = 0.0
        day = None
        if row.get("date"):
            try:
                day = date.fromisoformat(row["date"].strip()[:10])
            except ValueError:
                day = None
        items.append({
            "id": row["id"].strip(), "text": row["text"].strip(),
            "tags": [t.strip() for t in re.split(r"[;|]", row.get("tags") or "") if t.strip()],
            "date": day, "source": (row.get("source") or "").strip() or "unknown",
            "customer": (row.get("customer") or "").strip(), "segment": (row.get("segment") or "").strip() or "unknown",
            "arr": arr,
        })
    return items


def week_label(day: date) -> str:
    year, week, _ = day.isocalendar()
    return f"{year}-W{week:02d}"


def aggregate(items: list[dict], similarity: float = 0.75) -> dict:
    by_tag: dict[str, list[dict]] = defaultdict(list)
    for item in items:
        for tag in item["tags"]:
            by_tag[tag].append(item)
    tags = []
    for tag, group in by_tag.items():
        customers: dict[str, float] = {}
        for item in group:
            if item["customer"]:
                customers[item["customer"]] = max(customers.get(item["customer"], 0.0), item["arr"])
        dates = [i["date"] for i in group if i["date"]]
        tags.append(OrderedDict(
            tag=tag, items=len(group), customers=len(customers), arr_affected=round(sum(customers.values()), 2),
            segments=dict(Counter(i["segment"] for i in group).most_common()),
            sources=dict(Counter(i["source"] for i in group).most_common()),
            first=min(dates).isoformat() if dates else None, last=max(dates).isoformat() if dates else None,
            weekly=dict(sorted(Counter(week_label(d) for d in dates).items())),
            examples=[i["id"] for i in group[:5]],
        ))
    tags.sort(key=lambda t: (-t["items"], -t["arr_affected"], t["tag"]))

    duplicates = []
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            ratio = SequenceMatcher(None, a["text"].lower(), b["text"].lower()).ratio()
            if ratio >= similarity:
                duplicates.append({"items": [a["id"], b["id"]], "similarity": round(ratio, 2)})

    personal = [i["id"] for i in items if EMAIL_RE.search(i["text"]) or PHONE_RE.search(i["text"])]
    return OrderedDict(
        total_items=len(items),
        tagged_items=sum(1 for i in items if i["tags"]),
        untagged=[i["id"] for i in items if not i["tags"]],
        tags=tags, possible_duplicates=duplicates, contains_contact_details=personal,
    )


def to_markdown(res: dict) -> str:
    lines = ["# Feedback by tag", "",
             f"{res['total_items']} items, {res['tagged_items']} tagged. Each customer's ARR is counted once per tag.", "",
             "| Tag | Items | Customers | ARR affected | Segments | Sources | First → last | Examples |",
             "|---|---|---|---|---|---|---|---|"]
    for t in res["tags"]:
        seg = ", ".join(f"{k} {v}" for k, v in t["segments"].items())
        src = ", ".join(f"{k} {v}" for k, v in t["sources"].items())
        lines.append(f"| {t['tag']} | {t['items']} | {t['customers']} | €{t['arr_affected']:,.0f} | {seg} | {src} | "
                     f"{t['first'] or '?'} → {t['last'] or '?'} | {', '.join(t['examples'])} |")
    lines += ["", "## Weekly trend", ""]
    for t in res["tags"]:
        if t["weekly"]:
            lines.append(f"- {t['tag']}: " + ", ".join(f"{w}: {n}" for w, n in t["weekly"].items()))
    if res["untagged"]:
        lines += ["", "**Untagged items:** " + ", ".join(res["untagged"])]
    if res["possible_duplicates"]:
        lines += ["", "**Possible duplicates:** " + "; ".join(
            f"{d['items'][0]} and {d['items'][1]} ({d['similarity']:.0%})" for d in res["possible_duplicates"])]
    if res["contains_contact_details"]:
        lines += ["", "**Redact before sharing** (contain contact details): " + ", ".join(res["contains_contact_details"])]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path, help="tagged feedback CSV")
    parser.add_argument("--similarity", type=float, default=0.75, help="duplicate threshold, 0–1 (default 0.75)")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        res = aggregate(read_items(args.path), args.similarity)
    except (OSError, ValueError, csv.Error) as exc:
        sys.stderr.write(f"Can't read the feedback: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_markdown(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
