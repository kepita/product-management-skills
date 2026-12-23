#!/usr/bin/env python3
"""Lint a product-analytics tracking plan.

Input: a CSV with columns event, trigger, properties (separated by ";"), owner, metric, status.
Extra columns are kept and ignored.

Errors
  - event names that don't follow the convention (default: snake_case object_action, e.g.
    reschedule_confirmed; set another with --pattern)
  - the same event name defined twice with different triggers (two meanings, one name)
  - properties that look like personal data (email, phone, name, address, IP, …), which
    shouldn't be sent to analytics; use an internal id instead
  - missing trigger or owner
Warnings
  - live events not linked to any metric (tracked "just in case")
  - required properties missing (--require customer_company_id, repeatable)
  - planned events (listed, so the plan shows what isn't measured yet)

  python scripts/tracking_plan_lint.py tracking-plan.csv --require customer_company_id

Exit code 1 if there are errors (or warnings with --strict), 2 if the file can't be read.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

DEFAULT_PATTERN = r"^[a-z][a-z0-9]*(_[a-z0-9]+)+$"
PII_RE = re.compile(r"(^|_)(e?mail|phone|mobile|name|first_name|last_name|full_name|address|street|postcode|zip|ip|ip_address|"
                    r"birth|dob|iban|ssn|bsn|passport)($|_)", re.I)


def lint(rows: list[dict], pattern: str = DEFAULT_PATTERN, required=()) -> tuple[list[str], list[str], dict]:
    errors, warnings = [], []
    naming = re.compile(pattern)
    triggers: dict[str, set[str]] = defaultdict(set)
    stats = {"events": 0, "live": 0, "planned": 0}
    for i, row in enumerate(rows, 2):
        name = (row.get("event") or "").strip()
        where = f"line {i} ({name or '?'})"
        stats["events"] += 1
        status = (row.get("status") or "").strip().lower()
        if status.startswith("planned"):
            stats["planned"] += 1
            warnings.append(f"{where}: planned, not tracked yet ({row.get('status')})")
        else:
            stats["live"] += 1
        if not name:
            errors.append(f"{where}: event name is missing")
            continue
        if not naming.match(name):
            errors.append(f"{where}: name doesn't follow the convention ({pattern}); e.g. "
                          f"'{re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()}'")
        trig = (row.get("trigger") or "").strip()
        if not trig:
            errors.append(f"{where}: trigger is missing (when exactly does it fire?)")
        triggers[name].add(trig.lower())
        if not (row.get("owner") or "").strip():
            errors.append(f"{where}: owner is missing")
        props = [p.strip() for p in (row.get("properties") or "").split(";") if p.strip()]
        for prop in props:
            if PII_RE.search(prop):
                errors.append(f"{where}: property '{prop}' looks like personal data; send an internal id instead")
        for req in required:
            if req not in props:
                warnings.append(f"{where}: required property '{req}' is missing")
        if not (row.get("metric") or "").strip() and not status.startswith("planned"):
            warnings.append(f"{where}: not linked to any metric")
    for name, trigs in triggers.items():
        if len(trigs) > 1:
            errors.append(f"event '{name}' is defined {len(trigs)} times with different triggers; give each meaning its own name")
    return errors, warnings, stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--pattern", default=DEFAULT_PATTERN, help="regex for event names")
    parser.add_argument("--require", action="append", default=[], help="property every event must have")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    except OSError as exc:
        sys.stderr.write(f"Can't read {args.path}: {exc}\n")
        return 2
    if not rows or "event" not in rows[0]:
        sys.stderr.write("The CSV needs at least an 'event' column and one row.\n")
        return 2
    errors, warnings, stats = lint(rows, args.pattern, args.require)
    print(f"# Tracking plan lint: {args.path.name}\n")
    print(f"{stats['events']} event definitions ({stats['live']} live, {stats['planned']} planned): "
          f"{len(errors)} error(s), {len(warnings)} warning(s).\n")
    for e in errors:
        print(f"- ERROR {e}")
    for w in warnings:
        print(f"- WARNING {w}")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
