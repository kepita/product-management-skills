#!/usr/bin/env python3
"""Check that every quote in a synthesis really appears in the source material.

Finds quoted passages in a document (text between "…" or “…” with at least --min-words
words) and looks each one up in the sources (transcripts, notes, ticket exports), ignoring
case, punctuation, quote styles and line breaks. A quote shortened with "..." or "…" passes
when every part appears, in order, in one source.

  python scripts/quote_check.py synthesis.md --sources interviews/
  python scripts/quote_check.py synthesis.md --sources p01.md p02.md --strict

Exit code 0 when the check ran (1 with --strict if any quote is not found; 2 for input errors).
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

QUOTE_RE = re.compile(r"[\"“”]([^\"“”\n]{3,}?)[\"“”]")
ELLIPSIS_RE = re.compile(r"\s*(?:\.\.\.|…|\[\.\.\.\]|\[…\])\s*")


def normalize(text: str) -> str:
    text = text.lower().replace("’", "'").replace("‘", "'")
    text = re.sub(r"[^\w\s']", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def collect_sources(items: list[str]) -> dict[str, str]:
    sources: dict[str, str] = {}
    for item in items:
        path = Path(item)
        paths = sorted(p for p in path.rglob("*") if p.is_file()) if path.is_dir() else [path]
        for p in paths:
            if p.suffix.lower() in {".md", ".txt", ".csv", ".json"}:
                sources[str(p)] = normalize(p.read_text(encoding="utf-8", errors="replace"))
    return sources


def find_quotes(text: str, min_words: int) -> list[str]:
    quotes = []
    for match in QUOTE_RE.finditer(text):
        quote = match.group(1).strip()
        if len(normalize(quote).split()) >= min_words:
            quotes.append(quote)
    return list(dict.fromkeys(quotes))


def locate(quote: str, sources: dict[str, str]) -> str | None:
    parts = [normalize(p) for p in ELLIPSIS_RE.split(quote) if normalize(p)]
    if not parts:
        return None
    for name, text in sources.items():
        position = 0
        for part in parts:
            index = text.find(part, position)
            if index < 0:
                break
            position = index + len(part)
        else:
            return name
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("document", type=Path, help="the synthesis (or any document) to check")
    parser.add_argument("--sources", nargs="+", required=True, help="source files or folders")
    parser.add_argument("--min-words", type=int, default=4, help="ignore shorter quoted phrases (default 4)")
    parser.add_argument("--strict", action="store_true", help="exit 1 if any quote is not found")
    args = parser.parse_args(argv)
    try:
        doc = args.document.read_text(encoding="utf-8")
        sources = collect_sources(args.sources)
    except OSError as exc:
        sys.stderr.write(f"Can't read the inputs: {exc}\n")
        return 2
    if not sources:
        sys.stderr.write("No source files found (.md, .txt, .csv, .json).\n")
        return 2
    quotes = find_quotes(doc, args.min_words)
    missing = []
    print(f"# Quote check: {args.document.name}\n")
    print(f"{len(quotes)} quote(s) checked against {len(sources)} source file(s).\n")
    for quote in quotes:
        where = locate(quote, sources)
        if where:
            print(f"- FOUND in {Path(where).name}: \"{quote}\"")
        else:
            missing.append(quote)
            print(f"- NOT FOUND: \"{quote}\"")
    if missing:
        print(f"\n{len(missing)} quote(s) not found. Fix them (quote exactly, or paraphrase without quotation marks) before sharing.")
    return 1 if (missing and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
