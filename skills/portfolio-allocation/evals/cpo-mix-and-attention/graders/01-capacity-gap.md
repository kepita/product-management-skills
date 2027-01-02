---
type: regex
target:
  source: file
  path: portfolio-review.md
match: contains
pattern: '\b75\b[\s\S]{0,400}\b58\b|\b58\b[\s\S]{0,400}\b75\b'
weight: 1
---

Passes when the review sets the 75 people asked for next to the approved 58.
