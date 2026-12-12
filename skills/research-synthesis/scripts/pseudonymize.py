#!/usr/bin/env python3
"""Pseudonymize interview transcripts before synthesis or sharing.

Replaces, in every transcript:
  - the participant's full name, first name and last name with their ID (P01, P02, ...)
  - the participant's company, and its short form, with "[P01's company]" (keep with --keep-companies)
  - email addresses with [email removed], phone numbers with [phone removed]
  - any extra names you list (--extra-names "Bram,Sanne") with [name removed]

Participants are read from a header line in each transcript:
  Participant: <Full Name>, <role>, <Company> (details)
or from --names-file, a CSV with columns: file, name, company, id.
IDs follow file order (P01, P02, ...) unless the file name starts with an ID (e.g. P03-...).

The mapping from IDs to real names is written to a separate CSV (--mapping). Keep that
file private: don't share it with the synthesis. Standard library only; no network.

  python scripts/pseudonymize.py interviews/ --out pseudonymized/ --mapping private/mapping.csv
  python scripts/pseudonymize.py interviews/*.md --out clean/ --mapping map.csv --extra-names "Bram,Sanne"
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<![\w-])(?:\+\d{1,3}[ \-]?)?\(?\d{1,4}\)?(?:[ \-]?\d{2,4}){2,4}(?![\w-])")
PARTICIPANT_RE = re.compile(r"Participant:\s*([^,\n]+),\s*([^,\n]+),\s*([^(·\n]+)")
ID_PREFIX_RE = re.compile(r"^(P\d{1,3})\b", re.I)
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}|\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}")


def collect_files(inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_dir():
            files += sorted(p for p in path.iterdir() if p.is_file() and p.suffix.lower() in {".md", ".txt"})
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(item)
    return files


def participants_from_headers(files: list[Path]) -> list[dict]:
    people = []
    used = set()
    for index, path in enumerate(files, 1):
        text = path.read_text(encoding="utf-8")
        match = PARTICIPANT_RE.search(text)
        prefix = ID_PREFIX_RE.match(path.name)
        pid = prefix.group(1).upper() if prefix else f"P{index:02d}"
        if pid in used:
            pid = f"P{index:02d}"
        used.add(pid)
        if match:
            people.append({"file": path.name, "name": match.group(1).strip(), "company": match.group(3).strip(), "id": pid})
        else:
            people.append({"file": path.name, "name": "", "company": "", "id": pid})
    return people


def participants_from_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return [{k: (row.get(k) or "").strip() for k in ("file", "name", "company", "id")} for row in csv.DictReader(fh)]


def name_variants(full: str) -> list[str]:
    parts = [p for p in full.split() if p]
    variants = [full]
    if parts:
        variants.append(parts[0])                       # first name
    if len(parts) > 1:
        last = " ".join(p for p in parts[1:])            # e.g. "de Vries", "El Idrissi"
        variants.append(last)
        if parts[-1] != last:
            variants.append(parts[-1])
    # Longest first, so the full name is replaced before its parts; ignore very short tokens.
    return sorted({v for v in variants if len(v) >= 3}, key=len, reverse=True)


def company_variants(company: str) -> list[str]:
    """The full name plus the short forms people use ("Van Dam" for "Van Dam Klimaattechniek")."""
    words = company.split()
    variants = [company]
    if len(words) >= 3:
        variants.append(" ".join(words[:2]))
    elif len(words) == 2 and len(words[0]) >= 5:
        variants.append(words[0])
    return sorted(set(variants), key=len, reverse=True)


def pseudonymize(text: str, people: list[dict], keep_companies: bool = False, extra_names=()) -> tuple[str, dict]:
    counts = {"names": 0, "companies": 0, "emails": 0, "phones": 0, "extra_names": 0}

    def sub(pattern: str, repl: str, value: str, key: str, flags=0) -> str:
        new, n = re.subn(pattern, repl, value, flags=flags)
        counts[key] += n
        return new

    text = sub(EMAIL_RE.pattern, "[email removed]", text, "emails")
    for person in people:
        if person["company"] and not keep_companies:
            for variant in company_variants(person["company"]):
                text = sub(rf"(?<!\w){re.escape(variant)}(?!\w)", f"[{person['id']}'s company]", text, "companies")
    for person in people:
        if not person["name"]:
            continue
        for variant in name_variants(person["name"]):
            text = sub(rf"(?<![\w@]){re.escape(variant)}(?!\w)", person["id"], text, "names")
    for name in extra_names:
        if name:
            text = sub(rf"(?<!\w){re.escape(name)}(?!\w)", "[name removed]", text, "extra_names")
    def phone(match: re.Match) -> str:
        value = match.group(0)
        digits = sum(ch.isdigit() for ch in value)
        if DATE_RE.fullmatch(value.strip()) or digits < 8:
            return value
        counts["phones"] += 1
        return "[phone removed]"

    text = PHONE_RE.sub(phone, text)
    return text, counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("inputs", nargs="+", help="transcript files or folders (.md, .txt)")
    parser.add_argument("--out", required=True, type=Path, help="folder for pseudonymized copies")
    parser.add_argument("--mapping", required=True, type=Path, help="private CSV with the ID-to-name mapping")
    parser.add_argument("--names-file", type=Path, help="CSV with file,name,company,id instead of header lines")
    parser.add_argument("--extra-names", default="", help="comma-separated names of other people to remove")
    parser.add_argument("--keep-companies", action="store_true", help="keep company names")
    args = parser.parse_args(argv)
    try:
        files = collect_files(args.inputs)
        people = participants_from_csv(args.names_file) if args.names_file else participants_from_headers(files)
    except (OSError, csv.Error) as exc:
        sys.stderr.write(f"Can't read the inputs: {exc}\n")
        return 1
    if not files:
        sys.stderr.write("No transcripts found (.md or .txt).\n")
        return 1
    missing = [p["file"] for p in people if not p["name"]]
    args.out.mkdir(parents=True, exist_ok=True)
    extra = [n.strip() for n in args.extra_names.split(",")]
    totals = {"names": 0, "companies": 0, "emails": 0, "phones": 0, "extra_names": 0}
    by_file = {p["file"]: p for p in people}
    for path in files:
        clean, counts = pseudonymize(path.read_text(encoding="utf-8"), people, args.keep_companies, extra)
        pid = by_file.get(path.name, {}).get("id", path.stem)
        rest = ID_PREFIX_RE.sub("", path.stem).strip("-_ ")
        target = args.out / f"{pid}{('-' + 'interview') if rest else ''}{path.suffix}"
        target.write_text(clean, encoding="utf-8")
        for key, n in counts.items():
            totals[key] += n
    args.mapping.parent.mkdir(parents=True, exist_ok=True)
    with open(args.mapping, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["id", "file", "name", "company"])
        writer.writeheader()
        for person in people:
            writer.writerow({k: person[k] for k in ("id", "file", "name", "company")})
    print(f"Pseudonymized {len(files)} transcript(s) into {args.out}: "
          + ", ".join(f"{n} {k.replace('_', ' ')}" for k, n in totals.items()) + ".")
    print(f"Mapping written to {args.mapping}. Keep it private and out of the synthesis.")
    if missing:
        print("No participant header found in: " + ", ".join(missing) + ". Add one or use --names-file.")
    print("Check the output for other people's names (e.g. colleagues, tenants) and rerun with --extra-names.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
