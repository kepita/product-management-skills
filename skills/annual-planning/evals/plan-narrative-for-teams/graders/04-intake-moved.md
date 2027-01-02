---
type: regex
target:
  source: file
  path: annual-plan.md
match: contains
pattern: '(beta|intake)[^\n]{0,160}April'
flags: i
weight: 1
---

Passes when the narrative says that the guided intake beta is in, or moves to, April.
