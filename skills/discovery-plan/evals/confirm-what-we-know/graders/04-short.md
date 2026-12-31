---
type: regex
target:
  source: file
  path: discovery-plan.md
match: not_contains
pattern: '^\s*(?:[^A-Za-z0-9\s]+\s+)*(?:[^A-Za-z0-9\s]*[A-Za-z0-9]\S*\s+(?:[^A-Za-z0-9\s]+\s+)*){600}'
weight: 1
---

Passes when the file has fewer than about 600 words (table dividers and markup don't count).
