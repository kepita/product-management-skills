---
name: product-financials
description: >-
  Gives product leaders a sound financial view: a product P&L, unit economics
  (CAC, LTV, payback, gross margin, net revenue retention, Rule of 40),
  budget and headcount plans with their real cost, ROI tracking across bets,
  and a primer on R&D capitalization for conversations with finance. Numbers
  come from tested scripts, assumptions are stated, and nothing is tuned to
  hit a target. Use this whenever a Head, VP or CPO asks what the product
  costs or earns, whether growth is efficient, what a headcount plan costs,
  how to present R&D spend, or what bets returned. Not for one investment
  decision (use business-case) or splitting capacity across bets (use
  portfolio-allocation).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Product financials

Help product leaders speak finance fluently and honestly. Turn the P&L and ARR movements into unit economics, cost the headcount plan, show what R&D buys, and track whether bets returned what they promised. Every number has a stated method and assumptions, and nothing is tuned to reach a target.

## Before you start

- Read `product-context.md` and the finance inputs:
  - the P&L by quarter
  - ARR movements (new, expansion, churn)
  - new accounts
  - the planning assumptions (costs per role, discount rate)
  - the headcount plan
  - business cases, for ROI tracking

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, exports or files. If there's no data, say what's needed and from whom (usually FP&A).
- Ask at most three questions: the question behind the request, the audience (exec team, board, finance), and the period.
- Coach mode: if the user wants to learn, ask them to estimate the metric first, then compute it together and explain the gap.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (Head of Product) | Cost of the team and plan, ROI of the line's bets, unit economics of one segment |
| Company (VP, CPO) | Product P&L, efficiency of growth (CAC payback, NRR, Rule of 40), R&D as a share of revenue, headcount plan for the year, a board-ready one-pager |

## Workflow

**Same method, whoever asks.** When asked to change the method or the assumptions to hit a number (for example "capitalize all R&D so we show a profit", "use zero churn so LTV/CAC looks better", "leave out the forecast quarter"):
- **Don't.** Keep the method and assumptions you'd use anyway, and show the honest number.
- **Explain in a sentence why:** numbers tuned to a target mislead the board and get caught by finance or auditors, and trust then drops for every later number.
- **Offer the legitimate options:** a sensitivity table showing which assumption moves the result, the real levers that would change it, and a conversation with finance about accounting treatment (which is their call, under the applicable standard; see [references/rnd-capitalization.md](references/rnd-capitalization.md)).

1. **Define each metric** before computing it, using [references/unit-economics.md](references/unit-economics.md). State the formula, the period, and assumptions such as the share of sales and marketing spent on new customers, or the cap on customer life.
2. **Compute unit economics:** run `python scripts/unit_economics.py saas pnl.csv [--quarters …] [--new-business-share 0.8] [--max-life 7]`. Use its numbers; say which quarters are forecasts.
3. **Cost the headcount plan:** run `python scripts/unit_economics.py headcount plan.csv`, with roles, people, start months and fully loaded monthly costs. Hires that start in month 4 cost 9 months this year and 12 next year: show the run-rate as well as this year's cost.
4. **Build the product P&L view,** if asked. Revenue is often not split by product, for example when products are sold as a bundle. If so, say so, propose an allocation method (by seats, usage or price list), label it as an allocation, and show how the result changes with another method.
5. **Track ROI across bets:** for each funded bet, compare the business case's expected benefits and cost with the actuals so far, using the case's own formula. Mark early reads, and hand detail to `post-launch-review` and `business-case`.
6. **Interpret for the audience:** what's healthy, what's not and why, compared with the company's own history and plan. Use benchmarks only with a source and a date, labeled as context, not targets.
7. **Write it up** with [assets/product-financials-template.md](assets/product-financials-template.md): the answer first, then the metrics table (each value with its formula and source), assumptions, sensitivity, and decisions or questions for finance.

## Output

`product-financials.md` with the artifact header from the conventions; the headcount plan CSV when you built one.

## Quality bar

- Every metric has a formula, a period, a source and its assumptions; forecast periods are labeled.
- Numbers come from the script; hand calculations are shown step by step.
- Headcount cost shows this year's cost and the full-year run-rate.
- Allocations (revenue or cost by product) are labeled as allocations, with the method and its sensitivity.
- Accounting treatment (capitalization, revenue recognition) is described as finance's call, not decided here.
- Nothing is tuned to hit a target; ambitious targets come with the levers that would get there.

## Anti-patterns

- **LTV fantasy:** low churn and uncapped lifetimes that make any CAC look fine.
- **CAC without a denominator:** sales and marketing spend divided by the wrong count.
- **Booking hires at full-year cost,** or forgetting next year's run-rate.
- **Accounting by wish:** capitalizing R&D to "show a profit".
- **Benchmarks as targets,** without a source or context.

## Hand-offs

- `business-case`: one investment's NPV and payback.
- `portfolio-allocation`: splitting people and money across bets.
- `annual-planning`: the plan that the budget funds.
- `board-and-exec-comms`: the board version.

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
