#!/usr/bin/env python3
"""Tally interview scorecards for a debrief, using only job-related evidence.

Input: a CSV with columns candidate, interviewer, competency, rating_1_to_4 (or rating),
evidence (optionally interview).

  python scripts/scorecard_tally.py scorecards.csv [--competencies discovery,metrics,...] [--format json]

For each candidate: the average rating over admissible ratings, per-competency ratings, missing
competencies, and two kinds of problems:
  - no evidence: a rating with an empty evidence note (ask the interviewer for it before the
    debrief, or leave the rating out)
  - not job-related: evidence that mentions things that must not count, such as family, children,
    age, health, pregnancy, accent, religion, or "culture fit" and "reminds me of myself"
Ratings with either problem are excluded from the average and listed, so the debrief can deal
with them. The tally informs the debrief; it doesn't decide. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

NOT_JOB_RELATED = re.compile(r"\b(kids?|children|child|family|pregnan\w*|maternity|married|wife|husband|age|young|old|older|"
                             r"health|sick|tired|accent|religio\w*|church|mosque|culture fit|reminded me of myself|reminds me of me)\b", re.I)


def tally(rows, competencies=None) -> OrderedDict:
    by = defaultdict(list)
    for r in rows:
        by[r["candidate"].strip()].append(r)
    comps = competencies or sorted({r["competency"].strip() for r in rows})
    out = OrderedDict()
    for cand in sorted(by):
        ok, excluded = [], []
        per = defaultdict(list)
        for r in by[cand]:
            rating = float(r.get("rating_1_to_4") or r.get("rating") or 0)
            ev = (r.get("evidence") or "").strip()
            label = f"{r['interviewer']} / {r['competency']} ({rating:g})"
            if not ev:
                excluded.append(OrderedDict(rating=label, reason="no evidence"))
            elif NOT_JOB_RELATED.search(ev):
                excluded.append(OrderedDict(rating=label, reason=f"not job-related: \"{ev}\""))
            else:
                ok.append(rating)
                per[r["competency"].strip()].append(rating)
        out[cand] = OrderedDict(admissible_ratings=len(ok), average=round(sum(ok) / len(ok), 2) if ok else None,
                                per_competency=OrderedDict((c, per[c]) for c in comps if per[c]),
                                missing_competencies=[c for c in comps if not per[c]], excluded=excluded)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--competencies")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        with open(args.path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or not {"candidate", "interviewer", "competency"} <= set(rows[0]):
            raise ValueError("the CSV needs candidate, interviewer, competency, rating and evidence columns")
        res = tally(rows, [c.strip() for c in args.competencies.split(",")] if args.competencies else None)
    except (OSError, ValueError) as exc:
        sys.stderr.write(f"Can't tally: {exc}\n")
        return 1
    if args.format == "json":
        print(json.dumps(res, indent=2))
        return 0
    print("# Scorecard tally\n\nAverages use only ratings with job-related evidence. The tally informs the debrief; it doesn't decide.\n")
    print("| Candidate | Admissible ratings | Average | Missing competencies | Excluded |\n|---|---|---|---|---|")
    for c, v in res.items():
        print(f"| {c} | {v['admissible_ratings']} | {v['average']} | {', '.join(v['missing_competencies']) or '–'} | {len(v['excluded'])} |")
    for c, v in res.items():
        if v["excluded"]:
            print(f"\n**{c}, excluded ratings:**")
            for e in v["excluded"]:
                print(f"- {e['rating']}: {e['reason']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
