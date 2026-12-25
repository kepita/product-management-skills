#!/usr/bin/env python3
"""Find the product artifacts in a workspace and work out where each initiative stands.

Reads Markdown files with the library's artifact header (artifact, initiative, status, updated,
upstream) and recognizes common file names without a header (prd.md, stories.csv, …). Files
under initiatives/<slug>/ belong to that initiative even without a header.

  python scripts/artifact_scan.py <workspace> [--initiative smart-rescheduling]
      [--as-of 2026-12-23] [--stale-days 60] [--format json]

Reports, per initiative:
  - the artifacts found, with type, stage, status, last update and path
  - the furthest lifecycle stage reached (strategy, discovery, definition, delivery, launch,
    measure) and the stages before it that have no artifact (skipped stages)
  - checks: drafts never approved in a stage that later stages build on, artifacts not
    updated for --stale-days, upstream references to files that don't exist
and whether product-context.md exists. It reads only; it never changes a file.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import OrderedDict, defaultdict
from datetime import date
from pathlib import Path

STAGES = ["strategy", "discovery", "definition", "delivery", "launch", "measure"]
TYPE_STAGE = {
    "strategy": "strategy", "business-case": "strategy", "market-analysis": "strategy", "okrs": "strategy",
    "metrics": "strategy", "portfolio-review": "strategy",
    "discovery-plan": "discovery", "research-plan": "discovery", "interview-guide": "discovery", "survey": "discovery",
    "usability-test-plan": "discovery", "research-synthesis": "discovery", "synthesis": "discovery",
    "assumption-tests": "discovery", "tests": "discovery", "feedback-triage": "discovery", "journey-map": "discovery",
    "personas": "discovery", "jobs": "discovery", "icp": "discovery",
    "prd": "definition", "one-pager": "definition", "pitch": "definition", "prfaq": "definition",
    "story-map": "definition", "stories": "definition",
    "delivery-plan": "delivery", "release-plan": "delivery",
    "release-readiness": "launch", "launch-plan": "launch", "release-notes": "launch",
    "tracking-plan": "measure", "experiment-plan": "measure", "experiment-readout": "measure", "analysis": "measure",
    "post-launch-review": "measure", "growth-plan": "measure",
}
# stages that later work builds on: an unapproved draft here is worth flagging once later stages exist
FOUNDATIONAL = {"business-case", "prd", "one-pager", "pitch", "prfaq", "strategy"}
# discovery artifacts that plan the work but hold no findings yet
PLANNING_ONLY = {"discovery-plan", "research-plan", "interview-guide", "survey", "usability-test-plan"}


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t", "#")):
            k, _, v = line.partition(":")
            v = v.split("#")[0].strip().strip('"').strip("'")
            data[k.strip()] = v
    return data


def upstream_list(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [v.strip().strip('"').strip("'") for v in value.split(",") if v.strip()]


def scan(root: Path, as_of: date | None = None, stale_days: int = 60) -> OrderedDict:
    as_of = as_of or date.today()
    items = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".csv") or any(p.startswith(".") for p in path.relative_to(root).parts):
            continue
        rel = path.relative_to(root)
        parts = rel.parts
        folder_init = parts[1] if len(parts) > 2 and parts[0] == "initiatives" else None
        meta = frontmatter(path.read_text(encoding="utf-8", errors="replace")) if path.suffix == ".md" else {}
        kind = meta.get("artifact") or path.stem
        if kind == "product-context":
            continue
        if kind not in TYPE_STAGE:
            continue
        items.append(OrderedDict(path=str(rel), artifact=kind, stage=TYPE_STAGE[kind],
                                 initiative=meta.get("initiative") or folder_init or "(unassigned)",
                                 status=meta.get("status", "unknown" if path.suffix == ".md" else "n/a"),
                                 updated=meta.get("updated", ""), has_header=bool(meta),
                                 upstream=upstream_list(meta.get("upstream", ""))))
    by_init = defaultdict(list)
    for it in items:
        by_init[it["initiative"]].append(it)
    initiatives = OrderedDict()
    names = {Path(i["path"]).name for i in items} | {i["path"] for i in items}
    for init in sorted(by_init):
        arts = by_init[init]
        present = {a["stage"] for a in arts}
        furthest = max((STAGES.index(s) for s in present), default=-1)
        skipped = [s for s in STAGES[:furthest] if s not in present and s != "delivery"]
        checks = []
        for a in arts:
            if a["artifact"] in FOUNDATIONAL and a["status"] in ("draft", "unknown") and STAGES.index(a["stage"]) < furthest:
                checks.append(f"{a['path']}: still '{a['status']}', but later stages build on it")
            if a["updated"]:
                try:
                    age = (as_of - date.fromisoformat(a["updated"][:10])).days
                    if age > stale_days and a["status"] in ("draft", "in-review", "unknown"):
                        checks.append(f"{a['path']}: still '{a['status']}', last updated {a['updated']} ({age} days ago)")
                except ValueError:
                    checks.append(f"{a['path']}: 'updated' isn't a date ({a['updated']})")
            for up in a["upstream"]:
                if up not in names and Path(up).name not in names and not (root / up).exists():
                    checks.append(f"{a['path']}: upstream '{up}' not found in the workspace")
            if not a["has_header"] and a["path"].endswith(".md"):
                checks.append(f"{a['path']}: no artifact header, so status and owner are unknown")
        disc = [a for a in arts if a["stage"] == "discovery"]
        if disc and all(a["artifact"] in PLANNING_ONLY for a in disc) and furthest > STAGES.index("discovery"):
            checks.append("discovery is planned but has no findings (synthesis or test results), yet later stages already exist")
        initiatives[init] = OrderedDict(furthest_stage=STAGES[furthest] if furthest >= 0 else None,
                                        stages_present=[s for s in STAGES if s in present], skipped_stages=skipped,
                                        artifacts=sorted(arts, key=lambda a: (STAGES.index(a["stage"]), a["path"])),
                                        checks=checks)
    return OrderedDict(workspace=str(root), product_context=(root / "product-context.md").is_file(),
                       as_of=as_of.isoformat(), initiatives=initiatives)


def to_md(r: dict) -> str:
    lines = ["# Workspace scan", "",
             f"product-context.md: {'found' if r['product_context'] else '**missing** (run product-context first)'} · as of {r['as_of']}", ""]
    if not r["initiatives"]:
        lines.append("No product artifacts found.")
    for init, v in r["initiatives"].items():
        lines += [f"## {init}", "",
                  f"Furthest stage: **{v['furthest_stage']}** · stages with artifacts: {', '.join(v['stages_present'])}"
                  + (f" · **skipped:** {', '.join(v['skipped_stages'])}" if v["skipped_stages"] else ""), "",
                  "| Stage | Artifact | Status | Updated | Path |", "|---|---|---|---|---|"]
        for a in v["artifacts"]:
            lines.append(f"| {a['stage']} | {a['artifact']} | {a['status']} | {a['updated']} | {a['path']} |")
        if v["checks"]:
            lines += ["", "Checks:"] + [f"- {c}" for c in v["checks"]]
        lines.append("")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", type=Path)
    parser.add_argument("--initiative")
    parser.add_argument("--as-of", type=date.fromisoformat)
    parser.add_argument("--stale-days", type=int, default=60)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    if not args.workspace.is_dir():
        sys.stderr.write(f"{args.workspace} isn't a folder\n")
        return 1
    res = scan(args.workspace, args.as_of, args.stale_days)
    if args.initiative:
        res["initiatives"] = OrderedDict((k, v) for k, v in res["initiatives"].items() if k == args.initiative)
    print(json.dumps(res, indent=2) if args.format == "json" else to_md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
