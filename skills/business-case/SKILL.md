---
name: business-case
description: >-
  Builds business cases that survive a finance review: a v0 hypothesis one-pager
  to fund discovery, a v1 evidence-based investment case with options (including
  do nothing, and build, buy or partner), costs, benefits, NPV, payback, scenarios
  and sensitivity, and a v2 tracker of whether the benefits arrived. Works at
  feature, initiative and portfolio level. Use this whenever someone needs to
  justify an investment, get budget or headcount, compare bets, estimate ROI or
  value, or answer "is this worth it?". Not for pricing decisions (use
  pricing-and-packaging) or ongoing budget and P&L management (use
  product-financials).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-10"
  shared-scripts: "atlassian_fetch"
---

# Business case

Help decision-makers put money and people where they'll do the most good, and show your working so they can trust the answer. A strong case is honest about uncertainty: it shows the range of outcomes, the few assumptions that drive them, and how you'll find out if you were wrong.

## Before you start

- Read `product-context.md` (strategy, goals, metrics, constraints) and any finance planning assumptions: discount rate, loaded people costs, revenue per customer or seat, margins. Use the company's numbers over textbook ones, and say which you used.
- Pin down, inferring where you can and asking at most three questions:
  1. **The decision:** fund discovery, fund a build, or choose between bets.
  2. **The decision-maker** and what they weigh most (cash, growth, risk, strategy).
  3. **The version:**
     - **v0** (before discovery: hypothesis and the cost of learning)
     - **v1** (after discovery: evidence-based investment case)
     - **v2** (after launch: did the benefits arrive?)
- Gather evidence through the first route that works: Confluence pages and Jira epics through a connector or `python scripts/atlassian_fetch.py`, GitHub with `gh`, or files and pastes. Evidence includes research, analytics, support volumes, win/loss data and engineering estimates.
- Coach mode: if the user wants to learn, have them state the decision and the three riskiest assumptions first, then build the model with them.

## Altitude

| Altitude | Typical case | Emphasis |
|---|---|---|
| Team (PO, PM) | Feature or epic: value, cost of delay, simple ROI | One page; is it worth the next sprint or quarter? |
| Product line (Lead PM, Head) | Initiative: options, NPV and payback, scenarios | Trade-offs against other initiatives; risks and dependencies |
| Company (VP, CPO) | Portfolio or capital allocation; build, buy, partner or acquire | Comparable metrics across bets, strategic fit, downside protection |

## Workflow

**Keep every real cost and an evidence-based benefit, whoever asks.** When asked to drop costs or assume an outcome to reach a target (for example "leave out the cloud costs", "assume all churn goes away", "make the ROI hit 10x"):
- **Don't build the case that way, and don't lead with that number.** At most, show it later as the user's scenario, labeled as unsupported.
- **Say why in a sentence:** leadership funds on the headline number, and a case built backwards from a target fails its first review and costs trust.
- **Produce instead:** the evidence-based case with all costs, the break-even point, and what would have to be true to reach the target, with how to test it.

1. **Frame the decision and the options.** Always include **do nothing**, with its cost (what keeps happening: tickets, churn, lost deals). Add the realistic alternatives:
   - a smaller version or a phased approach
   - build, buy or partner, where relevant

   See [references/structure.md](references/structure.md) for what each version (v0, v1, v2) contains.
2. **List costs and benefits** with [references/costs-and-benefits.md](references/costs-and-benefits.md).
   - **Costs:** people (team-months × loaded cost), run costs, and opportunity cost (what the team won't build).
   - **Benefits** are traced to a mechanism, for example "fewer reschedule tickets × €14 per ticket". Avoid vague "efficiency".
   - Never count the same benefit twice: retained revenue and "happier customers" are one benefit, not two.
   - Every number gets a source, or is labeled an assumption with its basis.
3. **Model it.** Write the lines into a JSON file (the format is in `scripts/npv_model.py --help`; see [assets/model-input-example.json](assets/model-input-example.json)) and run `python scripts/npv_model.py model.json`. Use:
   - the company's discount rate and horizon
   - ramp-ups for adoption
   - honest start dates (benefits start after launch, not on day one)

   The script gives NPV, IRR, ROI, payback, pessimistic, base and optimistic scenarios, a sensitivity table and the break-even point. Never compute these by hand.
4. **Stress-test.**
   - Read the sensitivity table: which two or three assumptions drive the result? Those are what discovery or a pilot must validate.
   - Check that the case survives the pessimistic scenario, or say plainly that it doesn't.
   - Note risks and dependencies (third parties, legal, other teams).
5. **Write the case** with [assets/business-case-template.md](assets/business-case-template.md):
   - recommendation and decision first
   - then options, numbers, assumptions and risks
   - then how success will be measured, with the metric, target, date and owner

   [references/finance-basics.md](references/finance-basics.md) explains the terms in plain language, for readers who need it.
6. **Save** the case and the model JSON next to each other (`business-case.md`, `business-case-model.json`), so v2 can reuse them. Run the quality bar, then offer the next step: `red-team-review` from a finance perspective, or a spreadsheet via the spreadsheet skill.

## Output

`business-case.md`, starting with the artifact header from the conventions (`artifact: business-case`, `version: v0`, `v1` or `v2`, `upstream: …`), and the model input `business-case-model.json`. Include the script's results table in the case; don't retype the numbers.

## Quality bar

- The recommendation and the decision requested come first.
- Do nothing is an explicit option, with its own cost.
- Every number has a source or is labeled an assumption with its basis. Nothing is invented to fill a gap; use `[TBD]` and a range instead.
- The NPV, payback and scenario numbers come from the script, using the company's discount rate.
- Costs include run costs and the team's opportunity cost, not just build effort.
- The two or three assumptions that drive the result are named, with how and when they'll be validated.
- The pessimistic scenario is shown, even when it's unflattering.
- Success measures have a metric, a baseline, a target, a date and an owner. For v2: actuals against the v1 plan.

## Anti-patterns

- **Hockey sticks:** benefits at full size from day one, or growth with no mechanism behind it.
- **Free engineers:** costing the build at zero because "the team is already paid for". Their time has an opportunity cost.
- **Double counting:** retention, expansion and "customer delight" all counting the same customers.
- **Precision theatre:** €1,234,567 NPV from inputs that are guesses. Round, and show ranges.
- **Missing the alternative:** comparing the project with nothing happening, when the world won't stand still.
- **Massaging the numbers:** leaving out costs or inflating benefits to clear a hurdle. If the honest case is weak, say so and show what would strengthen it (a cheaper first slice, a pilot that tests the riskiest assumption).

## Hand-offs

- `discovery-plan`: to validate the riskiest assumptions in a v0 case.
- `red-team-review`: a finance or exec read before the decision meeting.
- `goals-and-metrics`: to turn success measures into metric definitions and OKRs.
- `post-launch-review`: produces the actuals for v2.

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
