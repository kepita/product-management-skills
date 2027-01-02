---
name: delivery-planning
description: >-
  Plans and forecasts delivery across sprints: release plans, dependency
  maps, probabilistic forecasts from throughput history (Monte Carlo) that
  give dates with likelihoods instead of a single guess, scope-versus-date
  options, RAID logs (risks, assumptions, issues, dependencies) and support
  for PI or quarterly planning. Use this whenever someone asks when
  something will be done, whether a date is realistic, what fits by a date,
  how to plan a release across teams, or what to cut to hit a date. Not for
  a single sprint (use sprint-ceremonies) or next year's capacity plan (use
  annual-planning).
license: Apache-2.0
metadata:
  domain: delivery
  levels: "po, pm, lead, head"
  version: "0.1.0"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# Delivery planning

Answer "when will it be done?" honestly. Forecast from the team's own history, so the answer carries the team's real variation, and give dates with likelihoods, not a single guess. Then turn the forecast into decisions: what to commit to, what to cut, what to sequence, and what to watch.

## Before you start

- Read `product-context.md`: teams, ways of working, release rhythm, commitments.
- Gather the data:
  - **Throughput history:** items finished per week, for at least 10–12 weeks; Jira's "resolved" dates work.
  - **The remaining scope:** items, ideally split to similar sizes; mark must-have versus later.
  - **The calendar:** holidays, freezes, people away.
  - **Dependencies** on other teams or vendors.
  - **The target date** and what depends on it.

  Use a Jira connector, `python scripts/atlassian_fetch.py`, exports or files.
- Ask at most three questions: the scope (what counts as done), the date and why it matters, and known capacity changes.
- Coach mode: if the user wants to learn, ask them to guess the date at 85% likelihood before running the forecast, then compare.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO) | When will this epic or release be done? What fits by the date? |
| Product line (PM, Lead PM, Head) | Release plan across teams, dependency map, RAID log, quarterly or PI planning, scope-versus-date options for leadership |

## Workflow

**Forecasts are ranges with likelihoods, whoever asks for a date.** When asked to turn a forecast into a promise (for example "tell customers the beta is on 1 February, guaranteed", "just give me one date"):
- **Don't present a single date as certain.**
- **Explain in a sentence why:** a date picked from the middle of the range is missed about half the time, and a missed promise costs more than a range given now.
- **Produce instead:**
  - the date you can commit to at a stated likelihood (usually 85%)
  - the earliest realistic date
  - what scope would make the asked-for date likely
  - wording for customers that commits to the confident date or to a window

1. **Check the inputs.** If someone already has an average-based date ("27 items ÷ 4.4 a week = 6 weeks"), say plainly that it's roughly a 50% chance: about half the outcomes land later. Then show the forecast. Use whole weeks of history and note outliers, such as holidays or a launch. Make sure item sizes in the remaining scope are similar to the history; if not, split them or count differently, and say so.
2. **Forecast:** run `python scripts/forecast.py when throughput.csv --items <n> --start <date> [--target <date>] [--scope-growth 0.1–0.2] [--week-factor <week>=<factor>]`.
   - It reports the finish date at 50%, 70%, 85% and 95% likelihood, and the chance of finishing by the target.
   - Use `howmany` for "what fits by this date".
   - Add realistic scope growth (work discovered on the way; 10–20% is common) and calendar factors, and state them. See [references/forecasting.md](references/forecasting.md).
3. **Turn it into options** with [assets/options-template.md](assets/options-template.md):
   - **Keep the scope:** the date at 85% likelihood.
   - **Keep the date:** how many items fit at 85% likelihood (run `howmany`), and which named items would move out to make it.
   - **Change the shape:** sequence differently, remove a dependency, or add people (with the ramp-up cost).
4. **Map dependencies and risks:** a RAID log with [assets/raid-log-template.md](assets/raid-log-template.md), with an owner and a date for each. External dependencies get a fallback.
5. **Plan the release:** milestones (feature complete, testing, beta, release), with each date at its likelihood, the dependencies, and when the forecast will be updated (usually weekly).
6. **Write it up:**
   - the answer first: the date at 85%, and the chance of hitting the target
   - the options
   - the RAID log
   - when it will be re-forecast

## Output

`delivery-plan.md` with the artifact header from the conventions.

## Quality bar

- Dates come from the script, each with its likelihood. The 85% date is the default for commitments, and the target's chance is stated.
- The history, the scope count, scope growth and calendar factors are stated.
- The average-based ("divide by velocity") date is not presented as a plan.
- Options show scope versus date trade-offs explicitly.
- Every risk and dependency has an owner and a date; external dependencies have a fallback.
- Customer-facing wording commits only to a confident date or a window.

## Anti-patterns

- **The single date:** one number with no likelihood.
- **Velocity division:** remaining points ÷ average velocity, treated as a promise.
- **Ignoring the calendar:** holidays and freezes left out.
- **Scope frozen in theory:** no allowance for discovered work.
- **Dependency hope:** another team's work assumed to arrive on time.

## Hand-offs

- `sprint-ceremonies`: the sprints inside the plan.
- `backlog-management`: splitting and ordering the remaining scope.
- `stakeholder-update`: sharing the forecast and options.
- `release-readiness`: when the release approaches.

<!-- shared-rules:start -->
## Shared rules

These rules come from `docs/conventions.md` and are the same in every skill in this library.

- **Answer first.** Open with a short summary of the conclusion or the content, then the detail.
- **Evidence, assumptions, recommendations.** Label each, and give the source of every piece of evidence (Jira key, Confluence page, pull request, transcript ID, URL with date). Never invent data, quotes, names, competitor facts or dates; write `[TBD: what is missing]` instead and list it under open questions.
- **Fit the audience.** Match length, vocabulary and level of detail to the reader and the altitude (team, product line or company).
- **One page means one page.** When asked for one page or a one-pager, keep the main text under 500 words, tables included, and move the rest to an appendix. Count the words before you deliver, and cut until it fits.
- **End with action.** Close with decisions needed, owners and next steps.
- **Say why when you push back.** When you decline a request, or do it differently than asked, say why in one plain sentence in your reply, not only in a file, and say what you did instead.
- **Read before you write.** Only read from Jira, Confluence and GitHub unless the user has seen the content and asked you to write.
- **Protect people.** Pseudonymize research participants (P1, P2…), strip contact details, and keep confidential inputs out of anything shared outside the session.
- **Plain language.** Use plain, inclusive words, and define each acronym the first time it appears.
<!-- shared-rules:end -->
