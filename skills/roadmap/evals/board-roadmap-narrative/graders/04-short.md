---
type: regex
target:
  source: file
  path: board-roadmap.md
match: not_contains
pattern: '^\s*(?:(?!#+\s+[^\n]*[Aa]ppendix)[^A-Za-z0-9\s]+\s+)*(?:[^A-Za-z0-9\s]*[A-Za-z0-9]\S*\s+(?:(?!#+\s+[^\n]*[Aa]ppendix)[^A-Za-z0-9\s]+\s+)*){600}'
weight: 1
---

Passes when the narrative has fewer than about 600 words before any appendix heading.
