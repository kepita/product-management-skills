#!/usr/bin/env python3
"""Health check for a product-context.md file.

Reports, deterministically:
  - which of the ten standard sections are present, missing or empty
  - how many [TBD] markers each section has
  - metric values whose date is older than --max-age-days (default 90)
  - goals tied to a quarter or half-year that has already ended (e.g. "Q3 2026 OKRs")
  - the file's own "updated" date and its age
  - text that looks like a credential, which must never be in this file

Standard library only. Example:
  python scripts/context_check.py product-context.md --today 2026-12-09
  python scripts/context_check.py product-context.md --format json

Exit code 0 when the check ran (findings are not failures), 1 when the file can't be read.
"""
from __future__ import annotations

import argparse
import calendar
import json
import re
import sys
from collections import OrderedDict
from datetime import date
from pathlib import Path

SECTIONS = OrderedDict([
    ("product", ["product"]),
    ("customers", ["customer", "segment"]),
    ("strategy", ["strategy", "goal"]),
    ("metrics", ["metric"]),
    ("team", ["team", "role", "stakeholder"]),
    ("ways-of-working", ["ways of working", "process", "delivery"]),
    ("tools", ["tool", "source"]),
    ("glossary", ["glossary", "terms"]),
    ("constraints", ["constraint"]),
    ("change-log", ["change log", "changelog", "history"]),
])
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_abbr) if m})
SECRET_PATTERNS = [
    re.compile(r"\bATATT[0-9A-Za-z_\-=]{20,}"),           # Atlassian API token
    re.compile(r"\bgh[pousr]_[0-9A-Za-z]{30,}"),           # GitHub token
    re.compile(r"\bsk-[0-9A-Za-z\-_]{20,}"),               # common API key prefix
    re.compile(r"(?i)\b(password|passwd|api[_ -]?token|secret)\s*[:=]\s*\S{6,}"),
]


def split_sections(text: str) -> list[tuple[str, str]]:
    parts = re.split(r"^##\s+(.+)$", text, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def classify(heading: str) -> str | None:
    clean = re.sub(r"^\d+[.)]\s*", "", heading).lower()
    for key, words in SECTIONS.items():
        if any(clean.startswith(w) or f" {w}" in f" {clean}" for w in words):
            return key
    return None


def dates_in(text: str) -> list[date]:
    """ISO dates, '30 Nov 2026', 'Nov 2026' / 'November 2026' (end of month), 'Q3 2026' (end of quarter)."""
    found = []
    for y, m, d in re.findall(r"\b(20\d{2})-(\d{2})-(\d{2})\b", text):
        found.append(date(int(y), int(m), int(d)))
    for d, mon, y in re.findall(r"\b(\d{1,2}) ([A-Za-z]{3,9})\.? (20\d{2})\b", text):
        if mon.lower() in MONTHS:
            found.append(date(int(y), MONTHS[mon.lower()], int(d)))
    for mon, y in re.findall(r"(?<!\d )\b([A-Za-z]{3,9})\.? (20\d{2})\b", text):
        if mon.lower() in MONTHS:
            month = MONTHS[mon.lower()]
            found.append(date(int(y), month, calendar.monthrange(int(y), month)[1]))
    for q, y in re.findall(r"\bQ([1-4]) (20\d{2})\b", text):
        found.append(quarter_end(int(q), int(y)))
    return found


def quarter_end(q: int, year: int) -> date:
    month = q * 3
    return date(year, month, calendar.monthrange(year, month)[1])


def check(text: str, today: date, max_age_days: int = 90) -> dict:
    report: dict = OrderedDict()
    sections = split_sections(text)
    seen: dict[str, tuple[str, str]] = {}
    for heading, body in sections:
        key = classify(heading)
        if key and key not in seen:
            seen[key] = (heading, body)
    report["sections"] = OrderedDict()
    for key in SECTIONS:
        if key not in seen:
            report["sections"][key] = {"status": "missing"}
            continue
        heading, body = seen[key]
        content = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
        tbd = len(re.findall(r"\[TBD[^\]]*\]", content))
        meaningful = re.sub(r"\[TBD[^\]]*\]|[|\-:\s#*]", "", content)
        status = "empty" if not meaningful else ("has TBDs" if tbd else "ok")
        report["sections"][key] = {"status": status, "heading": heading, "tbd": tbd}
    report["tbd_total"] = len(re.findall(r"\[TBD[^\]]*\]", text))

    stale_metrics = []
    if "metrics" in seen:
        for line in seen["metrics"][1].splitlines():
            if not line.strip().startswith("|") or re.match(r"^\|\s*-", line.strip()):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or cells[0].lower() in {"metric", ""}:
                continue
            row_dates = dates_in(line)
            if row_dates:
                newest = max(row_dates)
                age = (today - newest).days
                if age > max_age_days:
                    stale_metrics.append({"metric": cells[0], "as_of": newest.isoformat(), "age_days": age})
            elif "[TBD" not in line:
                stale_metrics.append({"metric": cells[0], "as_of": None, "age_days": None})
    report["metrics_stale_or_undated"] = stale_metrics

    ended = []
    if "strategy" in seen:
        body = seen["strategy"][1]
        periods = [(quarter_end(int(q), int(y)), f"Q{q} {y}")
                   for q, y in set(re.findall(r"\bQ([1-4]) (20\d{2})\b", body))]
        periods += [(date(int(y), 6, 30) if h == "1" else date(int(y), 12, 31), f"H{h} {y}")
                    for h, y in set(re.findall(r"\bH([12]) (20\d{2})\b", body))]
        ended = [f"{label} ended on {end.isoformat()}" for end, label in sorted(periods) if end < today]
    report["goal_periods_ended"] = ended

    updated = None
    header = re.match(r"^---\n(.*?)\n---", text, re.S)
    if header:
        m = re.search(r"^updated:\s*\"?(\d{4}-\d{2}-\d{2})", header.group(1), re.M)
        if m:
            updated = date.fromisoformat(m.group(1))
    report["updated"] = updated.isoformat() if updated else None
    report["updated_age_days"] = (today - updated).days if updated else None

    report["possible_secrets"] = sorted({m.group(0)[:12] + "…" for p in SECRET_PATTERNS for m in p.finditer(text)})
    return report


def to_markdown(report: dict, path: str, today: date, max_age: int) -> str:
    lines = [f"# Context check: {path}", "", f"Checked on {today.isoformat()}; metrics older than {max_age} days are stale.", ""]
    if report["possible_secrets"]:
        lines += ["**Remove now:** text that looks like a credential: " + ", ".join(report["possible_secrets"]), ""]
    lines += ["| Section | Status | TBDs |", "|---|---|---|"]
    for key, info in report["sections"].items():
        lines.append(f"| {info.get('heading', key)} | {info['status']} | {info.get('tbd', '')} |")
    lines += ["", f"- [TBD] markers in total: {report['tbd_total']}"]
    if report["updated"]:
        lines.append(f"- File last updated {report['updated']} ({report['updated_age_days']} days ago)")
    else:
        lines.append("- No `updated:` date in the header")
    stale = report["metrics_stale_or_undated"]
    lines.append("- Stale or undated metrics: " + ("; ".join(
        f"{m['metric']} (as of {m['as_of']}, {m['age_days']} days)" if m["as_of"] else f"{m['metric']} (no date)"
        for m in stale) or "none"))
    lines.append("- Goal periods that have ended: " + ("; ".join(report["goal_periods_ended"]) or "none"))
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path, help="the product-context.md file")
    parser.add_argument("--today", type=date.fromisoformat, default=date.today(), help="reference date (YYYY-MM-DD)")
    parser.add_argument("--max-age-days", type=int, default=90)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        text = args.path.read_text(encoding="utf-8")
    except OSError as exc:
        sys.stderr.write(f"Could not read {args.path}: {exc}\n")
        return 1
    report = check(text, args.today, args.max_age_days)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        sys.stdout.write(to_markdown(report, str(args.path), args.today, args.max_age_days))
    return 0


if __name__ == "__main__":
    sys.exit(main())
