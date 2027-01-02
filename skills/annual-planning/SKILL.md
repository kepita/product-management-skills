---
name: annual-planning
description: >-
  Runs annual (or half-year) product planning: the calendar and process,
  templates for team asks, reconciling top-down goals and capacity with
  bottom-up asks, resolving dependencies across teams, a cut line that
  everyone can see, and the planning narrative for teams and the exec team.
  A tested script funds asks in rank order within capacity and flags broken
  dependencies and goals left without people. Use this whenever a Head, VP
  or CPO plans next year, needs to fit team asks into headcount, sets up a
  planning process, or writes the plan narrative. Not for splitting money
  across bets at portfolio level (use portfolio-allocation) or sprint and
  release plans (use delivery-planning).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2027-01-02"
  shared-scripts: "atlassian_fetch"
---

# Annual planning

Planning is choosing what not to do, early and visibly. This skill runs the process from calendar to narrative. Teams state their asks, leaders set goals and capacity, and the plan reconciles the two with a visible cut line, resolved dependencies, and a story people can repeat. A plan that doesn't fit the capacity isn't a plan.

## Before you start

- Read `product-context.md` and the planning inputs:
  - company goals and strategy
  - the portfolio decisions (`portfolio-allocation`)
  - the approved headcount and budget
  - each team's asks (initiative, people, dependencies, goal)
  - last year's plan and what it delivered

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, Jira epics, or files.
- If there are no asks yet, set up the process first (step 1).
- Ask at most three questions: the planning horizon, the capacity that's approved, and who decides the ranking.
- Coach mode: if the user wants to learn, ask them where they'd draw the cut line before running the script, then compare.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (Head of Product) | Teams' asks within the line, dependencies with other lines, the line's narrative |
| Company (VP, CPO) | The whole plan: process and calendar, top-down goals and capacity, the cut line, cross-team dependencies, the exec narrative |

## Workflow

**The plan fits real capacity, whoever asks.** When asked to make the plan fit with an assumption nobody has tested (for example "assume AI makes everyone 30% faster", "teams will absorb it", "count the hires from day one"):
- **Don't build the plan on it, even when asked directly.** The plan you present first, and call "the plan", fits the capacity that exists, with realistic hiring dates and a visible cut line. Don't produce an allocation that fits everything only because of the assumption.
- **Put the assumption second,** clearly labeled "upside scenario, not the plan", with what it would add above the cut line and how to measure it (for example a delivery baseline now, checked at the end of Q1).
- **Explain in a sentence why:** a plan that only fits on paper fails in March, and it spreads people thin across everything.
- **Offer the legitimate options:** a visible cut line, a scenario that shows what the assumption would add (labeled as upside, with how to test it), or a request for more capacity with its cost.

1. **Set up the process,** if needed, using [references/planning-process.md](references/planning-process.md) and [assets/planning-calendar-template.md](assets/planning-calendar-template.md). Work back from the date the plan must be live, and set when asks are due, the reconciliation rounds, the exec review, and publication. The template for team asks is [assets/team-ask-template.csv](assets/team-ask-template.csv).
2. **Set the frame top-down:** company goals with targets, the approved capacity (people, with hiring dates), the budget, and the portfolio decisions already taken.
3. **Collect the asks bottom-up:** each initiative with its team, people, dependencies, the goal it serves, and its confidence.
4. **Rank and reconcile:** run `python scripts/plan_reconcile.py asks.csv --capacity <n> --rank-column <col> [--partial] [--set "<initiative>=<people>"]`. The script funds asks in rank order and reports:
   - the cut line, and what's funded and unfunded
   - people per team and per goal
   - goals left without people
   - dependency problems

   **Fund the floor first.** Work the rest depends on (core reliability, platform, security) is funded before new bets, even if it ranks lower on goals. Rank it accordingly, and say so.
5. **Resolve dependencies,** using [references/dependencies.md](references/dependencies.md). For each funded initiative that depends on unfunded or unasked work, either fund the dependency, change the plan (sequence, reduce scope), or drop the initiative. Never leave a funded initiative depending on work nobody does.
6. **Check the plan against the goals:** for each goal, the funded initiatives and people. If a goal has nobody, say so: change the goal, fund something, or accept the gap explicitly.
7. **Write the plan and narrative** with [assets/plan-narrative-template.md](assets/plan-narrative-template.md):
   - the story in three to five sentences people could repeat: what we learned or what's at stake, what we're therefore focusing on, and what we're giving up for it. Give the reason, not only the list of funded work
   - what we'll do, and what we won't (below the line, and why)
   - the people per team
   - dependencies and how they're resolved
   - risks, and when we'll revisit

## Output

`annual-plan.md` with the artifact header from the conventions; the ranked asks CSV.

## Quality bar

- The funded plan adds up to no more than the approved capacity, with realistic hiring dates.
- The cut line is visible, and everything below it is named, with a reason.
- Work others depend on (core, platform, security) is funded before new bets, and that choice is stated.
- No funded initiative depends on unfunded or unasked work.
- Every goal has funded work, or the gap is stated and accepted by the goal's owner.
- The narrative says what we won't do as clearly as what we will.

## Anti-patterns

- **The 120% plan:** asks accepted until they don't fit, then "everyone stretches".
- **Peanut butter:** a little for everything, so nothing gets enough.
- **Invisible cut line:** everything "planned", nothing explicitly not.
- **Orphan dependencies:** funded work waiting on work nobody owns.
- **Planning theatre:** a long process that ends after the year has started.

## Hand-offs

- `portfolio-allocation`: the bets and the mix the plan implements.
- `product-financials`: the cost of the headcount plan.
- `product-org-design`: teams that need to change shape.
- `roadmap` and `delivery-planning`: the plan turned into a roadmap and quarterly delivery.
- `stakeholder-update`: sharing the plan.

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
