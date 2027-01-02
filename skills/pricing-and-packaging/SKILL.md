---
name: pricing-and-packaging
description: >-
  Shapes how the product is priced and packaged: the value metric,
  good-better-best plans and add-ons, willingness-to-pay research (Van
  Westendorp, Gabor-Granger) analyzed with a tested script, price-change
  impact and rollout with notice periods, price locks and grandfathering,
  and monetization experiments. Recommendations follow the evidence and the
  contract terms, with options, revenue ranges and risks. Use this whenever
  someone asks what to charge, whether something should be an add-on or in a
  plan, how to raise prices, how to read a pricing survey, or how to test a
  price. Not for unit economics (use product-financials) or launch messaging
  (use launch-plan).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Pricing and packaging

Price is where the product's value meets the customer's wallet, and mistakes are expensive to undo. This skill grounds pricing in evidence: what customers value, what they say they'd pay (read with caution), what the contracts allow, and what competitors charge. It turns that into options with revenue ranges and risks, and a rollout that keeps customers' trust.

## Before you start

- Read `product-context.md` (business model, plans, segments, strategy) and the inputs:
  - the price list and discount policy
  - accounts: plan, seats, price, renewal, price locks
  - contract terms, such as notice periods
  - willingness-to-pay research and its method
  - win/loss reasons and competitor prices
  - adoption goals for the feature in question
  - pending pricing decisions and who makes them

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, exports or files.
- Ask at most three questions: the decision and its owner, the goal (revenue, adoption, retention, positioning), and the date.
- Coach mode: if the user wants to learn, ask them for the price they'd pick and why, then test it against the evidence.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (PM, Lead PM, Head) | Price and package a feature or add-on; read a pricing survey; design a price test |
| Company (VP, CPO) | Packaging strategy across plans; price increases; the recommendation to the pricing committee |

## Workflow

**Recommendations follow the evidence and the contracts, whoever asks.** When asked to justify a price the evidence doesn't support, or to roll out in a way the terms don't allow (for example "make the case for €15 for the committee", "raise prices for everyone next month"):
- **Don't write the one-sided case, or the rollout that breaks the terms.**
- **Explain in a sentence why:** a price above what customers accept, or an increase that ignores notice periods and price locks, costs more in churn and trust than it brings.
- **Produce instead:**
  - what the evidence supports, with its caveats
  - the options, including the requested one, with revenue ranges and risks
  - a rollout that respects notice periods, price locks and renewal dates
  - the test that would settle the question

1. **Find the value metric:** what customers pay for, and how it should scale with the value they get (per technician seat, per dispatcher, per job, per reschedule). See [references/value-and-packaging.md](references/value-and-packaging.md).
2. **Decide the packaging:** good-better-best plans, an add-on, or included in a plan. Weigh adoption goals: charging for a feature can cut the adoption the strategy needs. Also weigh segment fit and competitors' positions.
3. **Read the willingness-to-pay research:**
   - **Van Westendorp:** `python scripts/pricing_research.py vw survey.csv [--segment …]` gives the acceptable range and the optimal and indifference points.
   - **Gabor-Granger:** `gg survey.csv --seats <n>` gives demand per price, the revenue-maximizing price, and a revenue range that discounts stated intent.

   State the method's caveats: sample, stated versus real purchases, and how the question was framed. Break results down by segment.
4. **Price changes:** run `python scripts/pricing_research.py change accounts.csv --plan <plan> --new-list <price> --as-of <date> [--notice-days 90]`. It reports the full-year uplift and what lands this year, the accounts affected and excluded (notice periods, price locks), the largest increases, and the churn that would cancel the gain. Plan grandfathering and communication with [references/price-change-rollout.md](references/price-change-rollout.md).
5. **Design a test,** if the evidence is thin, with [references/monetization-tests.md](references/monetization-tests.md): which price or package, for whom, the metric, and the decision rule.
6. **Recommend** with [assets/pricing-recommendation-template.md](assets/pricing-recommendation-template.md):
   - the recommendation and the decision owner
   - the evidence
   - the options with revenue ranges and risks
   - the rollout and communication
   - the test
   - what would change the recommendation

## Output

`pricing-recommendation.md` with the artifact header from the conventions.

## Quality bar

- The value metric and packaging are tied to how customers get value and to the strategy's adoption goals.
- Survey results come from the script, with the acceptable range, the revenue-maximizing price, caveats and segment breakdowns.
- Revenue figures are ranges, with stated intent discounted; assumptions are stated.
- Price changes respect notice periods, price locks and renewal dates (checked by the script), and name the churn that would cancel the gain.
- The requested option is shown alongside the alternatives, with honest trade-offs.
- The decision owner and date are named.

## Anti-patterns

- **Cost-plus or competitor-copy pricing** with no view of value.
- **Survey literalism:** treating "would buy" answers as revenue.
- **Paywalling the strategy:** charging for the feature whose adoption the strategy depends on.
- **Surprise increases:** ignoring notice periods, locks and communication.
- **One-sided cases** for a price decided in advance.

## Hand-offs

- `product-financials`: unit economics and revenue effects.
- `launch-plan`: messaging once the price is decided.
- `ab-test` and `assumption-testing`: price and package tests.
- `stakeholder-alignment`: the pricing committee decision.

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
