#!/usr/bin/env python3
"""Turn user stories into a Jira-importable CSV, after checking them.

Shared by the user-stories and story-mapping skills: the source lives in shared/scripts/
and is copied into each skill that declares it (tools/pmskills.py sync). Standard library
only; it writes files and never contacts Jira. Import the CSV in Jira yourself, after
review (Jira: Settings → System → External system import → CSV, or the project's import).

Input: JSON, either a list of items or {"defaults": {...}, "items": [...]}. Item fields:
  summary (required), type (Story, Task, Bug, Spike; default Story),
  as_a, i_want, so_that (the user-story sentence), description,
  acceptance_criteria (list of strings, ideally "Given … when … then …"),
  epic (an epic or parent key such as KST-170), labels (list), points (number),
  fix_version, priority, notes
"defaults" can set type, epic, labels, fix_version and priority for all items.

Checks (errors stop the export unless --force; warnings are reported):
  errors    missing summary; summary over 255 characters; duplicate summary;
            a Story without acceptance criteria; points that aren't a number
  warnings  acceptance criteria not in Given/When/Then form; no "As a …" sentence for a
            Story; points not on the usual scale (0, 0.5, 1, 2, 3, 5, 8, 13, 20, 40, 100);
            more than 8 points (consider splitting); epic key that doesn't look like ABC-123;
            near-duplicate summaries

  python scripts/jira_csv.py stories.json --out stories.csv
  python scripts/jira_csv.py stories.json --out stories.csv --parent-column Parent --preview stories.md
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

SCALE = {0, 0.5, 1, 2, 3, 5, 8, 13, 20, 40, 100}
GWT_RE = re.compile(r"^\s*given\b.+\bwhen\b.+\bthen\b", re.I | re.S)
KEY_RE = re.compile(r"^[A-Z][A-Z0-9]+-\d+$")


def load(path: Path) -> tuple[dict, list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return {}, data
    return data.get("defaults", {}) or {}, data.get("items", []) or []


def merged(item: dict, defaults: dict) -> dict:
    out = {**defaults, **{k: v for k, v in item.items() if v not in (None, "", [])}}
    out["labels"] = sorted(set((defaults.get("labels") or []) + (item.get("labels") or [])))
    out["type"] = out.get("type") or "Story"
    return out


def check(items: list[dict]) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    seen: dict[str, int] = {}
    for i, it in enumerate(items, 1):
        where = f"item {i} ({(it.get('summary') or '?')[:50]})"
        summary = (it.get("summary") or "").strip()
        if not summary:
            errors.append(f"{where}: summary is missing")
        elif len(summary) > 255:
            errors.append(f"{where}: summary is {len(summary)} characters (Jira allows 255)")
        key = summary.lower()
        if key and key in seen:
            errors.append(f"{where}: duplicate summary (same as item {seen[key]})")
        seen.setdefault(key, i)
        ac = it.get("acceptance_criteria") or []
        if it["type"].lower() == "story":
            if not ac:
                errors.append(f"{where}: a Story needs acceptance criteria")
            if not (it.get("as_a") and it.get("i_want")) and "as a" not in (it.get("description") or "").lower():
                warnings.append(f"{where}: no 'As a …, I want …' sentence")
        for n, criterion in enumerate(ac, 1):
            if not GWT_RE.search(str(criterion)):
                warnings.append(f"{where}: acceptance criterion {n} isn't in Given/When/Then form")
        points = it.get("points")
        if points not in (None, ""):
            try:
                value = float(points)
            except (TypeError, ValueError):
                errors.append(f"{where}: points must be a number, got {points!r}")
            else:
                if value not in SCALE:
                    warnings.append(f"{where}: {points} points isn't on the usual scale")
                if value > 8:
                    warnings.append(f"{where}: {points} points; consider splitting the story")
        epic = it.get("epic")
        if epic and not KEY_RE.match(str(epic)):
            warnings.append(f"{where}: epic '{epic}' doesn't look like a Jira key (e.g. KST-170)")
    summaries = [(i, (it.get("summary") or "").lower()) for i, it in enumerate(items, 1)]
    for a in range(len(summaries)):
        for b in range(a + 1, len(summaries)):
            (ia, sa), (ib, sb) = summaries[a], summaries[b]
            if sa and sb and sa != sb and SequenceMatcher(None, sa, sb).ratio() >= 0.9:
                warnings.append(f"items {ia} and {ib}: near-duplicate summaries")
    return errors, warnings


def description(it: dict) -> str:
    parts = []
    if it.get("as_a") and it.get("i_want"):
        sentence = f"As {it['as_a']}, I want {it['i_want']}"
        if it.get("so_that"):
            sentence += f", so that {it['so_that']}"
        parts.append(sentence.rstrip(".") + ".")
    if it.get("description"):
        parts.append(str(it["description"]).strip())
    if it.get("acceptance_criteria"):
        parts.append("Acceptance criteria:\n" + "\n".join(f"* {c}" for c in it["acceptance_criteria"]))
    if it.get("notes"):
        parts.append("Notes: " + str(it["notes"]).strip())
    return "\n\n".join(parts)


def write_csv(items: list[dict], out: Path, parent_column: str = "Epic Link") -> None:
    max_labels = max((len(it["labels"]) for it in items), default=0)
    header = ["Summary", "Issue Type", "Description", parent_column] + ["Labels"] * max_labels + \
             ["Story Points", "Fix Version/s", "Priority"]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        for it in items:
            labels = it["labels"] + [""] * (max_labels - len(it["labels"]))
            points = it.get("points")
            writer.writerow([it.get("summary", "").strip(), it["type"], description(it), it.get("epic", "")] + labels +
                            ["" if points in (None, "") else points, it.get("fix_version", ""), it.get("priority", "")])


def preview(items: list[dict]) -> str:
    lines = ["# Stories", ""]
    for i, it in enumerate(items, 1):
        lines.append(f"## {i}. {it.get('summary', '')}")
        meta = [it["type"]] + ([f"epic {it['epic']}"] if it.get("epic") else []) + \
               ([f"{it['points']} points"] if it.get("points") not in (None, "") else ["points: [TBD]"])
        lines.append("*" + " · ".join(str(m) for m in meta) + "*")
        lines.append("")
        lines.append(description(it).replace("\n* ", "\n- "))
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path, help="stories JSON")
    parser.add_argument("--out", type=Path, help="CSV file to write")
    parser.add_argument("--parent-column", default="Epic Link", choices=["Epic Link", "Parent"],
                        help="'Epic Link' for company-managed projects, 'Parent' for team-managed ones")
    parser.add_argument("--preview", type=Path, help="also write a Markdown preview (e.g. for Confluence)")
    parser.add_argument("--force", action="store_true", help="write the CSV even when there are errors")
    args = parser.parse_args(argv)
    try:
        defaults, raw = load(args.path)
    except (OSError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"Can't read the stories: {exc}\n")
        return 2
    items = [merged(it, defaults) for it in raw]
    errors, warnings = check(items)
    print(f"{len(items)} item(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    if errors and not args.force:
        print("Fix the errors (or use --force) before exporting.")
        return 1
    if args.out:
        write_csv(items, args.out, args.parent_column)
        print(f"Wrote {args.out} for Jira's CSV import. Review it, then import it yourself.")
    if args.preview:
        args.preview.write_text(preview(items), encoding="utf-8")
        print(f"Wrote {args.preview}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
