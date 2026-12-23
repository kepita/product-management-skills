# Review method

## Early read versus verdict
- **Early read:** less than the target's deadline, or fewer than about four comparable periods after launch. Report the direction and pace, not success or failure.
- **Verdict:** the deadline has passed and the data covers enough periods to smooth out noise.

## Before and after
- Use comparable periods (same weekdays, same season if possible).
- Exclude or flag the launch week when the launch happened mid-week.
- Show the latest value next to the average after launch: a trend that's still improving matters.

## Attribution checklist
| Possible cause | Check |
|---|---|
| Other releases in the period | Release notes, GitHub releases, Jira fix versions |
| Seasonality or calendar | Same period last year, holidays, weather |
| Mix changes | New customers, segments or regions in the data |
| Measurement changes | Tracking or definition changes, new data sources |
| External events | Outages, competitor moves, price changes |

State your confidence: **high** (clear change at launch, no other plausible cause, consistent across segments), **medium**, or **low**.

## Guardrails
A breached guardrail needs an owner and a fix date, even if the goal is met. Look for new problems the launch introduced (e.g. sync conflicts, crashes).
