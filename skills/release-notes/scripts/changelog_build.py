#!/usr/bin/env python3
"""Build a release changelog draft from git history, merged pull requests and Jira.

Inputs (any combination; at least one of --git-log or --prs):
  --git-log FILE   output of: git log <from>..<to> --date=short --pretty='%h %ad %an %s'
                   Several repositories can share one file, each under a "## owner/repo" heading.
  --prs FILE       merged pull requests from: gh pr list --state merged --json
                   number,title,author,mergedAt,headRefName,labels,url,body
                   (a list, or an object keyed by "owner/repo")
  --jira FILE      Jira CSV export of the fix version (repeatable), to cross-check keys
  --key-pattern    regex for issue keys (default: [A-Z][A-Z0-9]+-\\d+)

  python scripts/changelog_build.py --git-log git-log.txt --prs prs.json --jira fixversion.csv [--format json]

It parses Conventional Commits (feat, fix, perf, refactor, docs, test, chore, ci, build, revert;
"!" or "BREAKING CHANGE" marks a breaking change), skips merge and release commits, links
issue keys, and reads pull requests for labels, flags ("behind the X flag", "flag stays off …")
and breaking-change notes. Output, per repository:
  - Breaking changes (with the pull request's migration note)
  - Added / Changed / Fixed / Security, for user-facing changes
  - Behind a flag: shipped but not switched on for everyone; don't announce as available
  - Internal: chores, CI, tests, docs, dependencies; not for customer notes
  - A SemVer suggestion: major for breaking changes, minor for features, patch for fixes
And checks across sources: keys that aren't in the Jira export, Jira items in the export
that are not Done but have commits, Done Jira items with no commit or pull request, and
commits without an issue key. This is a draft for a writer, not customer-ready text.
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

CC = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^)]*)\))?(?P<bang>!)?:\s*(?P<desc>.+)$")
LINE = re.compile(r"^(?P<sha>[0-9a-f]{6,40})\s+(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<rest>.+)$")
USER_TYPES = {"feat": "Added", "fix": "Fixed", "perf": "Changed", "revert": "Changed"}
INTERNAL = {"chore", "ci", "test", "docs", "build", "refactor", "style"}
NOT_FLAGS = {"the", "this", "that", "a", "feature"}
FLAG_RE = re.compile(r"(?:behind (?:the )?`?([a-z0-9_]+)`? flag|`?([a-z0-9_]+)`? flag (?:stays off|is off|off))", re.I)


def parse_git_log(text: str, key_re) -> list[dict]:
    repo, out = "(repository)", []
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            repo = line[3:].strip()
            continue
        m = LINE.match(line)
        if not m:
            continue
        rest = m.group("rest")
        # the author is everything before the subject; the subject starts at a known commit form
        sm = re.search(r"((?:[a-z]+(?:\([^)]*\))?!?:\s)|(?:Merge pull request #\d+)|(?:Merge branch))", rest)
        if sm:
            author, subject = rest[:sm.start()].strip(), rest[sm.start():].strip()
        else:
            parts = rest.split(" ", 2)
            author, subject = " ".join(parts[:2]), parts[2] if len(parts) > 2 else ""
        out.append(dict(repo=repo, sha=m.group("sha"), date=m.group("date"), author=author, subject=subject,
                        keys=sorted(set(key_re.findall(subject)))))
    return out


def load_prs(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return {"(repository)": data}
    return {k: v for k, v in data.items() if not k.startswith("_") and isinstance(v, list)}


def build(commits, prs, jira_rows, key_re) -> OrderedDict:
    jira = {}
    for r in jira_rows:
        k = (r.get("Issue key") or r.get("Key") or r.get("key") or "").strip()
        if k:
            jira[k] = dict(status=(r.get("Status") or "").strip(), summary=(r.get("Summary") or "").strip(),
                           type=(r.get("Issue Type") or "").strip())
    pr_by_key = defaultdict(list)
    for repo, items in prs.items():
        for p in items:
            labels = [l.get("name", "") for l in p.get("labels", [])]
            text = f"{p.get('title', '')}\n{p.get('body', '') or ''}"
            flags = sorted({a or b for a, b in FLAG_RE.findall(text)} - NOT_FLAGS)
            breaking = "breaking-change" in labels or "BREAKING CHANGE" in text
            note = ""
            if "BREAKING CHANGE" in text:
                note = text.split("BREAKING CHANGE", 1)[1].lstrip(": ").strip()
            info = dict(repo=repo, number=p.get("number"), title=p.get("title", ""), labels=labels, flags=flags,
                        breaking=breaking, breaking_note=note, body=(p.get("body") or "").strip())
            for k in sorted(set(key_re.findall(p.get("title", "") + " " + p.get("headRefName", "")))):
                pr_by_key[k].append(info)
    repos = OrderedDict()
    no_key, no_pr, seen_keys = [], [], set()
    for c in commits:
        subj = c["subject"]
        if subj.startswith("Merge ") or re.match(r"^chore\(release\)", subj):
            continue
        m = CC.match(subj)
        ctype = m.group("type") if m else "other"
        desc = (m.group("desc") if m else subj).strip()
        desc = key_re.sub("", desc).replace("()", "").strip(" ,;-")
        breaking = bool(m and m.group("bang"))
        linked = [p for k in c["keys"] for p in pr_by_key.get(k, []) if p["repo"] == c["repo"] or c["repo"] == "(repository)"]
        flags = sorted(({f for p in linked for f in p["flags"]} | {f for a, b in FLAG_RE.findall(subj) for f in (a or b,) if f}) - NOT_FLAGS)
        breaking = breaking or any(p["breaking"] for p in linked)
        entry = OrderedDict(type=ctype, scope=(m.group("scope") if m else "") or "", description=desc, keys=c["keys"],
                            sha=c["sha"], date=c["date"], prs=[p["number"] for p in linked], flags=flags, breaking=breaking,
                            breaking_note=next((p["breaking_note"] for p in linked if p["breaking_note"]), ""))
        if c["keys"]:
            seen_keys.update(c["keys"])
        elif ctype not in INTERNAL:
            no_key.append(f"{c['repo']} {c['sha']} {subj}")
        r = repos.setdefault(c["repo"], OrderedDict(breaking=[], Added=[], Changed=[], Fixed=[], Security=[], behind_flag=[], internal=[]))
        if c["keys"] and not linked and ctype not in INTERNAL:
            no_pr.append(f"{c['repo']} {c['sha']} {subj}")
        if breaking:
            r["breaking"].append(entry)
        elif ctype in INTERNAL or ctype == "other" and not c["keys"]:
            r["internal"].append(entry)
        elif flags:
            r["behind_flag"].append(entry)
        else:
            section = "Security" if re.search(r"security|vulnerab|cve-", subj, re.I) else USER_TYPES.get(ctype, "Changed")
            r[section].append(entry)
    for repo, r in repos.items():
        if r["breaking"]:
            bump = "major"
        elif r["Added"] or r["behind_flag"]:
            bump = "minor"
        elif r["Fixed"] or r["Changed"] or r["Security"]:
            bump = "patch"
        else:
            bump = "none"
        r["semver_bump"] = bump
    checks = []
    pr_keys = set(pr_by_key)
    all_keys = seen_keys | pr_keys
    if jira:
        for k in sorted(all_keys - set(jira)):
            checks.append(f"{k} is referenced in commits or pull requests but isn't in the Jira export")
        for k in sorted(all_keys & set(jira)):
            st = jira[k]["status"].lower()
            if st not in ("done", "closed", "resolved"):
                checks.append(f"{k} has commits or a pull request, but Jira says '{jira[k]['status']}'")
        for k, v in sorted(jira.items()):
            done = v["status"].lower() in ("done", "closed", "resolved")
            if done and v["type"].lower() not in ("epic",) and k not in all_keys:
                checks.append(f"{k} is Done in Jira but has no commit or pull request ({v['type']}: {v['summary']})")
            if not done and v["type"].lower() != "epic" and k not in all_keys:
                checks.append(f"{k} is in the Jira export but not Done ('{v['status']}') and has no commits: "
                              f"not in this release unless it lands ({v['type']}: {v['summary']})")
    for x in no_key:
        checks.append(f"commit without an issue key: {x}")
    for x in no_pr:
        checks.append(f"user-facing commit without a pull request: {x}")
    return OrderedDict(repositories=repos, checks=checks)


def fmt(e) -> str:
    keys = ", ".join(e["keys"])
    prs = ", ".join(f"#{n}" for n in e["prs"])
    ref = "; ".join(x for x in (keys, prs) if x)
    flag = f" [flag: {', '.join(e['flags'])}]" if e["flags"] else ""
    return f"- {e['description'][:1].upper() + e['description'][1:]}" + (f" ({ref})" if ref else "") + flag


def to_md(r) -> str:
    lines = ["# Changelog draft", "", "Draft for the release-notes writer: rewrite per audience; nothing here is customer-ready.", ""]
    for repo, s in r["repositories"].items():
        lines += [f"## {repo}", "", f"Suggested version bump: **{s['semver_bump']}**.", ""]
        if s["breaking"]:
            lines += ["### Breaking changes", ""]
            for e in s["breaking"]:
                lines.append(fmt(e))
                if e["breaking_note"]:
                    lines.append(f"  - Migration: {e['breaking_note']}")
            lines.append("")
        for sec in ("Added", "Changed", "Fixed", "Security"):
            if s[sec]:
                lines += [f"### {sec}", ""] + [fmt(e) for e in s[sec]] + [""]
        if s["behind_flag"]:
            lines += ["### Behind a flag (shipped, not on for everyone: don't announce as available)", ""] + [fmt(e) for e in s["behind_flag"]] + [""]
        if s["internal"]:
            lines += ["### Internal (not for customer notes)", ""] + [fmt(e) for e in s["internal"]] + [""]
    if r["checks"]:
        lines += ["## Checks", ""] + [f"- {c}" for c in r["checks"]]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--git-log", type=Path)
    parser.add_argument("--prs", type=Path)
    parser.add_argument("--jira", type=Path, action="append", default=[])
    parser.add_argument("--key-pattern", default=r"[A-Z][A-Z0-9]+-\d+")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args(argv)
    if not args.git_log and not args.prs:
        parser.error("give --git-log and/or --prs")
    key_re = re.compile(rf"\b{args.key_pattern}\b")
    try:
        commits = parse_git_log(args.git_log.read_text(encoding="utf-8"), key_re) if args.git_log else []
        prs = load_prs(args.prs) if args.prs else {}
        if not commits and prs:
            for repo, items in prs.items():
                for p in items:
                    commits.append(dict(repo=repo, sha=f"#{p.get('number')}", date=(p.get("mergedAt") or "")[:10], author="",
                                        subject=p.get("title", ""), keys=sorted(set(key_re.findall(p.get("title", ""))))))
        jira_rows = []
        for j in args.jira:
            with open(j, newline="", encoding="utf-8-sig") as fh:
                jira_rows += list(csv.DictReader(fh))
        res = build(commits, prs, jira_rows, key_re)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        sys.stderr.write(f"Can't build: {exc}\n")
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else to_md(res), end="" if args.format == "markdown" else "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
