#!/usr/bin/env python3
"""Check a PRD (or one-pager, Shape Up pitch, PR/FAQ) for completeness.

Reports, deterministically:
  - required sections for the chosen format that are missing (by heading)
  - success metrics without a baseline or a target (in the metrics table)
  - requirements without an ID or a priority, and duplicate requirement IDs
  - open questions without an owner
  - a one-pager of more than 500 words before any appendix (front matter and table rules don't count)
  - [TBD] markers, and the artifact header (status, owner, updated)

Formats and their required sections:
  prd        problem, goals, non-goals, success metrics, users, requirements,
             non-functional, rollout, risks or dependencies, open questions
  one-pager  problem, goals, non-goals, success metrics, solution or scope, open questions
  pitch      problem, appetite, solution, rabbit holes, no-gos
  prfaq      press release, faq

  python scripts/prd_check.py prd.md
  python scripts/prd_check.py one-pager.md --format one-pager --strict

Exit code 0 when the check ran (1 with --strict if something required is missing, 2 if the
file can't be read). Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

SECTION_WORDS = OrderedDict([
    ("problem", ["problem", "why"]),
    ("goals", ["goal"]),
    ("non-goals", ["non-goal", "out of scope", "not doing"]),
    ("success metrics", ["success metric", "metrics", "measure", "kpi"]),
    ("users", ["user", "persona", "who"]),
    ("requirements", ["requirement", "user stor", "scope", "functional"]),
    ("non-functional", ["non-functional", "nfr", "quality attribute"]),
    ("rollout", ["rollout", "release", "launch plan"]),
    ("risks or dependencies", ["risk", "dependenc"]),
    ("open questions", ["open question", "questions"]),
    ("solution or scope", ["solution", "scope", "proposal", "approach"]),
    ("appetite", ["appetite"]),
    ("solution", ["solution"]),
    ("rabbit holes", ["rabbit hole"]),
    ("no-gos", ["no-go", "no go"]),
    ("press release", ["press release"]),
    ("faq", ["faq", "frequently asked"]),
])
FORMATS = {
    "prd": ["problem", "goals", "non-goals", "success metrics", "users", "requirements", "non-functional",
            "rollout", "risks or dependencies", "open questions"],
    "one-pager": ["problem", "goals", "non-goals", "success metrics", "solution or scope", "open questions"],
    "pitch": ["problem", "appetite", "solution", "rabbit holes", "no-gos"],
    "prfaq": ["press release", "faq"],
}


ONE_PAGER_WORDS = 500


def word_count(text: str) -> int:
    """Words before any appendix heading, without the front matter; a word holds a letter or a digit."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    body = re.split(r"^#{1,4}\s+.*appendix.*$", body, maxsplit=1, flags=re.M | re.I)[0]
    return sum(1 for w in body.split() if re.search(r"[^\W_]", w))


def headings(text: str) -> list[tuple[str, int]]:
    return [(m.group(2).strip(), m.start()) for m in re.finditer(r"^(#{2,4})\s+(.+)$", text, re.M)]


def section_matches(heading: str, key: str) -> bool:
    h = heading.lower()
    words = SECTION_WORDS[key]
    if key == "goals" and ("non-goal" in h or "no-go" in h):
        return False
    if key == "requirements" and "non-functional" in h:
        return False
    if key == "solution" and "rabbit" in h:
        return False
    return any(w in h for w in words)


def section_body(text: str, start: int, all_heads: list[tuple[str, int]]) -> str:
    following = [pos for _, pos in all_heads if pos > start]
    end = min(following) if following else len(text)
    return text[start:end]


def table_rows(body: str) -> tuple[list[str], list[list[str]]]:
    rows = [line.strip() for line in body.splitlines() if line.strip().startswith("|")]
    rows = [r for r in rows if not re.match(r"^\|\s*:?-{2,}", r)]
    if not rows:
        return [], []
    split = lambda r: [c.strip() for c in r.strip("|").split("|")]  # noqa: E731
    return [h.lower() for h in split(rows[0])], [split(r) for r in rows[1:]]


def col(header: list[str], *names: str) -> int | None:
    for i, h in enumerate(header):
        if any(n in h for n in names):
            return i
    return None


def check(text: str, fmt: str = "prd") -> dict:
    heads = headings(text)
    found = {}
    for key in FORMATS[fmt]:
        for title, pos in heads:
            if section_matches(title, key):
                found[key] = (title, pos)
                break
    report: dict = OrderedDict(format=fmt, missing_sections=[k for k in FORMATS[fmt] if k not in found])

    issues = []
    if "success metrics" in found:
        header, rows = table_rows(section_body(text, found["success metrics"][1], heads))
        b, t = col(header, "baseline", "current", "now"), col(header, "target", "goal")
        if not rows:
            issues.append("success metrics: no table with baseline and target")
        for row in rows:
            name = row[0] if row else "?"
            if b is None or b >= len(row) or not row[b]:
                issues.append(f"success metric '{name}': no baseline (write [TBD: …] if unknown)")
            if t is None or t >= len(row) or not row[t] or not re.search(r"\d", row[t]):
                issues.append(f"success metric '{name}': no numeric target")
    if "requirements" in found and fmt in ("prd", "one-pager"):
        header, rows = table_rows(section_body(text, found["requirements"][1], heads))
        i_id, i_pri = col(header, "id"), col(header, "priority", "moscow")
        ids = []
        for row in rows:
            rid = row[i_id] if i_id is not None and i_id < len(row) else ""
            if not rid:
                issues.append(f"requirement '{(row[1] if len(row) > 1 else row[0])[:40]}': no ID")
            ids.append(rid)
            if i_pri is None or i_pri >= len(row) or not row[i_pri]:
                issues.append(f"requirement {rid or '?'}: no priority")
        dupes = sorted({r for r in ids if r and ids.count(r) > 1})
        if dupes:
            issues.append("duplicate requirement IDs: " + ", ".join(dupes))
    if "open questions" in found:
        header, rows = table_rows(section_body(text, found["open questions"][1], heads))
        o = col(header, "owner", "who")
        for row in rows:
            if o is None or o >= len(row) or not row[o] or "tbd" in row[o].lower():
                issues.append(f"open question '{row[0][:50]}': no owner")
    report["words"] = word_count(text)
    if fmt == "one-pager" and report["words"] > ONE_PAGER_WORDS:
        issues.append(f"length: {report['words']} words; a one-pager has at most {ONE_PAGER_WORDS} (cut, or move detail to an appendix)")
    report["issues"] = issues
    report["tbd"] = len(re.findall(r"\[TBD[^\]]*\]", text))
    header = re.match(r"^---\n(.*?)\n---", text, re.S)
    report["artifact_header"] = bool(header)
    report["header_missing_fields"] = [] if not header else [
        f for f in ("status", "owner", "updated") if not re.search(rf"^{f}:", header.group(1), re.M)]
    return report


def to_markdown(rep: dict, name: str) -> str:
    lines = [f"# PRD check: {name} (format: {rep['format']})", ""]
    lines.append("- Missing sections: " + (", ".join(rep["missing_sections"]) or "none"))
    lines.append(f"- [TBD] markers: {rep['tbd']}")
    lines.append(f"- Words (before any appendix): {rep['words']}")
    if not rep["artifact_header"]:
        lines.append("- No artifact header (--- status, owner, updated ---)")
    elif rep["header_missing_fields"]:
        lines.append("- Artifact header lacks: " + ", ".join(rep["header_missing_fields"]))
    if rep["issues"]:
        lines += ["", "## Issues", ""] + [f"- {i}" for i in rep["issues"]]
    else:
        lines.append("- No issues in metrics, requirements, open questions or length")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--format", choices=list(FORMATS), default="prd")
    parser.add_argument("--strict", action="store_true", help="exit 1 if sections are missing or issues found")
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = parser.parse_args(argv)
    try:
        text = args.path.read_text(encoding="utf-8")
    except OSError as exc:
        sys.stderr.write(f"Can't read {args.path}: {exc}\n")
        return 2
    rep = check(text, args.format)
    print(json.dumps(rep, indent=2) if args.json else to_markdown(rep, args.path.name), end="" if not args.json else "\n")
    return 1 if args.strict and (rep["missing_sections"] or rep["issues"]) else 0


if __name__ == "__main__":
    sys.exit(main())
