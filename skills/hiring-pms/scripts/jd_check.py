#!/usr/bin/env python3
"""Screen a job ad for wording that excludes or discourages candidates for reasons unrelated
to the job, and suggest neutral alternatives.

  python scripts/jd_check.py job-ad.md [--format json]

Flags phrases in these categories: age-coded ("young", "digital native", "recent graduate"),
gender-coded or exclusionary jargon ("rockstar", "ninja", "aggressive"), language origin
("native speaker" instead of a level of proficiency), credential proxies ("top university",
"degree required" without a reason), hard year counts ("8+ years", which screen on time rather
than skills), vague fit ("culture fit"), and always-on availability ("work hard, play hard",
"available evenings", "24/7"). It's a screen for review, not legal advice: context matters, and
some flags will be fine on reflection. Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

RULES = [
    ("age-coded", r"\byoung\b|\byouthful\b|digital natives?|recent grad(uate)?s?|\bfresh\b graduates?|energetic", "Can discourage older candidates and may breach age-discrimination law", "Describe the work and pace instead (for example 'you'll ship every four weeks')"),
    ("gendered or exclusionary jargon", r"\brock ?stars?\b|\bninjas?\b|\bgurus?\b|\bwizards?\b|aggressive|dominant|\bhe\b|\bhis\b|\bguys?\b", "Coded language puts off many qualified people", "Use plain role names and neutral verbs ('product manager', 'drive', 'lead')"),
    ("language origin", r"native (english|dutch|german|portuguese)?\s*speakers?|mother tongue", "Origin isn't proficiency; this can discriminate by national origin", "State the level needed (for example 'fluent professional English, C1')"),
    ("credential proxy", r"top (tier )?universit(y|ies)|ivy league|(computer science|cs) degree", "Screens on background rather than skills", "Say what the degree stands for, or drop it ('comfortable discussing technical trade-offs with engineers')"),
    ("hard year count", r"\b\d{1,2}\s*\+?\s*years?\b", "Years are a proxy for skills and can screen out strong candidates", "Describe the experience in outcomes ('has owned a mobile product through several releases')"),
    ("vague fit", r"culture fit|fit (in )?with our (young )?team", "Invites bias toward people like the interviewers", "Name the values and behaviors you need ('works openly with engineers and designers')"),
    ("always-on availability", r"work[- ]hard[-, ]+play[- ]hard|available (in the )?evenings|24/7|always on", "Excludes carers and people with health conditions; may conflict with working-time rules", "Describe real on-call or release duties, how often, and how they're compensated"),
]


def check(text: str) -> list[OrderedDict]:
    out = []
    for cat, pattern, why, instead in RULES:
        for m in re.finditer(pattern, text, re.I):
            line = text.count("\n", 0, m.start()) + 1
            out.append(OrderedDict(category=cat, phrase=m.group(0), line=line, why=why, instead=instead))
    return sorted(out, key=lambda x: (x["line"], x["category"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    try:
        text = args.path.read_text(encoding="utf-8")
    except OSError as exc:
        sys.stderr.write(f"Can't read: {exc}\n")
        return 1
    flags = check(text)
    if args.format == "json":
        print(json.dumps(flags, indent=2))
        return 0
    print(f"# Job ad screen: {args.path.name}\n\n{len(flags)} flag(s). A screen for review, not legal advice.\n")
    if flags:
        print("| Line | Phrase | Category | Why | Instead |\n|---|---|---|---|---|")
        for f in flags:
            print(f"| {f['line']} | {f['phrase']} | {f['category']} | {f['why']} | {f['instead']} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
