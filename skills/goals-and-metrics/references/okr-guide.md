# OKR guide

## Objectives
- Qualitative, directional and memorable: "Schedules recover from disruption without heroics."
- Tied to the strategy: say which choice or company goal it serves.
- One to three per team per period.

## Key results
- **Outcomes, not outputs.** They describe a change in behavior or results, not work done.
- **Measurable:** baseline, target, deadline and data source.
- **Ambitious but credible:** stretch targets are fine if the team says so (e.g. "70% achievement is a good result").
- **Owned:** one owner per key result.
- **Two to four per objective,** covering different angles (e.g. adoption, quality, business impact).

## Checklist for each key result
| Check | Fails when | Fix |
|---|---|---|
| Outcome | It's a launch, task or deliverable ("Ship suggestions v1") | Ask "so that what?" and measure that ("dispatcher minutes per reschedule from 7.5 to 4.0") |
| Baseline | No current value | Add the baseline with source and date, or `[TBD: baseline]` plus a first-month task to measure it |
| Target | Vague ("increase", "improve") | A number and a date |
| Measurable | No data source or definition | Name the source; link the metric definition |
| Leading enough | Only moves after the period ends (e.g. annual churn in a quarterly OKR) | Use a leading input (e.g. at-risk accounts, usage of the feature) |
| Gaming risk | Easy to hit by doing harm | Add a guardrail |
| Owner | Nobody named | Name one person |

## Good and bad examples
- ❌ "Launch customer self-service rescheduling." ✅ "30% of reschedules done by end customers in the portal (now 0%) by 31 Dec."
- ❌ "Increase NPS." ✅ "Dispatcher satisfaction with replanning from 3.1 to 4.0 out of 5 (quarterly survey, n ≥ 100)."
- ❌ "Do 10 customer interviews." That's a discovery task; it belongs in the plan, not the OKRs.
- ✅ Guardrail: "No-show rate does not rise above 6.1% while self-service grows."

## Check-in cadence
Weekly or bi-weekly, with values that have a date. Use `scripts/okr_progress.py` for status, then add the story: what moved it, what's next, what's at risk.
