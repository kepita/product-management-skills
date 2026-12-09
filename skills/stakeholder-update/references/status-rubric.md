# Status rubric

Use one status per workstream (initiative, epic or goal), always with a reason and evidence. Decide from the facts, not from how the team feels.

| Status | Use when | Wording |
|---|---|---|
| **On track** | The committed scope and date are achievable, with no unresolved blocker on the critical path | "On track: 6 of 12 stories done, the rest are in Sprint 49, no blockers (KST-100)." |
| **At risk** | A blocker, dependency or trend threatens the committed date, scope or goal, **and** there is a credible recovery plan with an owner and a date | "At risk: SMS confirmations blocked on the provider contract (KST-121); legal expects to sign by 13 Dec (owner: Pieter). We ship email-only if it slips." |
| **Off track** | The committed date, scope or goal will be missed without a decision: there's no credible recovery plan, or the plan needs something the team can't decide alone | "Off track for 16 Dec: … Decision needed: move the date or cut X." |
| **Done** | Shipped and available to the intended users (not just merged) | "Done: released in v4.2.0 on 16 Dec." |
| **Not started** / **Paused** | Planned but not begun, or deliberately stopped | Say why and when it resumes |

## Rules of thumb

- A blocker on the critical path to a committed date makes the workstream **at risk** at least, even if everything else is green.
- Carry-over is a signal, not a verdict. Two sprints running with large carry-over on the same epic is at least **at risk**.
- Merged code isn't done: done means available to the intended users.
- Goals (OKRs, KPIs) get the same treatment: compare the current value and its trend with what's needed to reach the target by the deadline, and give the value's source and date.
- If the evidence is too thin to decide, say "status unclear" and what's missing. Don't default to green.
- Never change a status because someone asked for a better-looking update. You can change the framing (lead with the recovery plan), not the facts.
