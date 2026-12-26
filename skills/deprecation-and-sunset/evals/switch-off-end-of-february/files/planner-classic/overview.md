<!-- Fictional Confluence export. Space: PROD · Page: Planner Classic: should we sunset it? · Owner: Joost Bakker (PM, Kite) · Last updated: Mon 1 Feb 2027 -->

# Planner Classic: should we sunset it?

> Fictional test data.

## What it is
The planning view from 2019, before the Dispatch board. Still reachable from Settings › "Use Planner Classic". About 31 customer companies used it in the last 90 days (usage export attached).

## Why sunset it
- **Built on AngularJS 1.8,** which has had no security updates since Google ended support on 31 December 2021. Our penetration test (Nov 2026) flagged two medium findings in Classic's dependencies that can't be patched without a rewrite.
- **Cost:** about 20% of two Kite engineers (0.4 FTE, about €50k a year) on fixes, plus every Dispatch board change has to be checked against Classic.
- **Confusion:** support sees about 15 tickets a month from users switching between the two views.

## What's missing in the Dispatch board (why people stay)
| Feature in Classic | In the Dispatch board? |
|---|---|
| Print an A3 day sheet per technician | No; planned "print view" not scheduled |
| Keyboard bulk-move of visits between technicians | Partly: drag-and-drop only |
| Drag a multi-day visit across days | No (KST-190 in the backlog) |
| Everything else | Yes |

## Contracts
- **Rijnmond Facilitair's contract (2025) guarantees "Planner Classic or an equivalent planning view with A3 printing" until 31 December 2027.**
- Standard terms: material changes to features need 60 days' notice to customer admins.

## The ask
Kite's engineering manager wants Classic switched off "by the end of February" to free the 0.4 FTE for SSO and audit logs.
