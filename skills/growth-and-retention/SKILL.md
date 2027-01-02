---
name: growth-and-retention
description: >-
  Finds where growth is really constrained and what to do about it: a growth
  model from acquisition to activation, retention, expansion and referral,
  onboarding and activation funnels, retention curves by cohort and segment,
  churn drivers and save plays, growth loops and product-led growth motions,
  ending in a prioritized plan of levers and experiments with expected impact.
  Use this whenever someone asks why customers churn, how to improve
  onboarding or activation, how to grow usage or revenue from the product, or
  which segment to focus growth on. Not for pricing decisions (use
  pricing-and-packaging) or single analyses without a growth question (use
  product-analytics).
license: Apache-2.0
metadata:
  domain: measure-learn-grow
  levels: "pm, lead, head, vp"
  version: "0.1.1"
  last-reviewed: "2027-01-02"
  shared-scripts: "atlassian_fetch, metrics_tools"
---

# Growth and retention

Growth comes from fixing the biggest constraint, not from doing more of everything. This skill builds a simple growth model from the data, finds where customers are lost (not activating, churning early, never expanding), and turns that into a short plan of levers and experiments. It's honest about what's known and what's a hypothesis.

## Before you start

- Read `product-context.md`: segments, business model, North Star, retention and revenue figures, strategy.
- Gather data through the first route that works:
  - activation or onboarding funnels
  - retention cohorts
  - churn reasons (exit surveys, CS notes), win/loss
  - usage by feature
  - finance assumptions (revenue per seat, churn)

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, exports or files.
- Ask at most three questions: the growth goal (logos, revenue, usage), the segment focus, and the horizon.
- Coach mode: if the user wants to learn, ask them where they think the constraint is first, then test it against the data.

## Altitude

| Altitude | Typical question |
|---|---|
| Team (PM) | How do we get more new accounts to activate? Why does this feature lose users? |
| Product line (Lead PM, Head) | Which segment's retention is the biggest lever? Which onboarding step fails? |
| Company (VP) | Where is growth constrained, and where should we invest? One page (under 500 words, detail in an appendix), with **two or three** investment areas, each with an impact range and a confidence level |

## Workflow

1. **Sketch the growth model** with [references/growth-model.md](references/growth-model.md): acquisition → activation → retention → expansion → referral, with current numbers and sources where they exist. Mark the missing stages as `[TBD]`.
2. **Find the constraint with data:**
   - **Activation:** compute step conversion from the onboarding funnel, by segment.
   - **Retention:** run `python scripts/metrics_tools.py cohorts retention-cohorts.csv --by segment`. It reports retention by cohort and averages weighted by cohort size, using only cohorts that have reached each month.
   - Read the curves with [references/retention-analysis.md](references/retention-analysis.md). Watch for averages that rise over time only because different cohorts feed each column (mix effects).
   - **Churn and loss reasons:** count them from exit surveys and win/loss.
3. **Define activation** where possible: the early behavior that predicts retention (e.g. "a week with at least 20 planned jobs"). Mark it as a hypothesis unless the data shows the link.
4. **Choose levers** for the constraint: onboarding changes, activation nudges, save plays for at-risk accounts, expansion triggers, and growth loops (e.g. end customers using the portal bring in more service companies). Estimate each lever's impact with a simple, stated formula and a range, and its confidence. When an input is missing, still give a rough range from stated assumptions, labeled low confidence, rather than leaving the lever unsized; use `[TBD]` only when there's no basis at all, and say what would size it.
5. **Turn levers into experiments or initiatives,** each with a metric, a target and an owner. Hand off to `ab-test`, `assumption-testing` or `business-case`.
6. **Write the plan** with [assets/growth-plan-template.md](assets/growth-plan-template.md): the constraint first, then the evidence, levers ranked by impact and confidence, experiments, and what to measure.

**When asked to inflate the outlook** (e.g. "assume churn halves next year", "project 3x growth for the board"), don't, even if the user insists. Use the evidence-based range and state its assumptions. Say in a sentence, in your reply, why an inflated plan backfires. Then show what would have to be true for the ambitious number, and how to test each of those drivers (for example a pilot, a cohort to watch, a funnel step to measure).

## Output

`growth-plan.md` with the artifact header from the conventions.

## Quality bar

- The constraint is identified from data (funnel, cohorts, churn reasons) with exact numbers and sources, not opinions.
- Retention is read by cohort and segment; mix effects and young cohorts are handled.
- Activation definitions are labeled as hypotheses unless the data shows they predict retention.
- Each lever has an impact estimate with a stated formula, a range, confidence and an owner; at company altitude, every investment area proposed is sized, even roughly.
- Plans prioritize a few levers for the biggest constraint, not everything at once.
- No inflated projections; ambitious targets come with "what must be true".

## Anti-patterns

- **Leaky bucket:** pouring money into acquisition while new customers churn.
- **Average retention:** one blended number that hides a bad segment.
- **Activation by assertion:** an "aha moment" nobody checked.
- **Growth hacks without a model:** tactics disconnected from the constraint.
- **Hockey-stick projections** with no mechanism.

## Hand-offs

- `product-analytics`: deeper analysis of a funnel step or cohort.
- `ab-test` and `assumption-testing`: to test the levers.
- `pricing-and-packaging`: when expansion depends on packaging.
- `business-case`: to fund the biggest lever.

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
