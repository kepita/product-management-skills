---
name: post-launch-review
description: >-
  Reviews whether a launched feature or product delivered what it promised:
  results against the success metrics, guardrails and business case (benefits
  realization), adoption, customer feedback and side effects, with honest
  attribution and an iterate, scale, stop or wait-for-more-data call. Also
  runs the team retrospective and sets the next review date. Use this whenever
  someone asks how a launch went, whether a feature worked, for a 30/60/90-day
  review or a v2 business case, or what to do next with something that shipped.
  Not for analyzing data without a launch question (use product-analytics) or
  experiments (use ab-test).
license: Apache-2.0
metadata:
  domain: measure-learn-grow
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch, metrics_tools"
---

# Post-launch review

Close the loop on what was promised. Compare what happened after a launch with the targets, guardrails and business case agreed before it. Be honest about what the data can and can't tell you yet, and decide what to do next. A good review is as clear about a missed target as about a hit, and it's never a victory lap on three weeks of data.

## Before you start

- Read `product-context.md` and **the commitments made before launch**: the PRD or one-pager (success metrics, targets, guardrails) and the business case (expected benefits). Use a Confluence connector, `python scripts/atlassian_fetch.py confluence-page`, or files. Without written targets, say so, and review against the goals as best they can be reconstructed. Never invent targets after the fact.
- Gather the data:
  - metrics before and after launch (dashboard exports, analytics)
  - support tickets and feedback
  - Jira bugs since launch
  - releases in the same period (GitHub, `gh release list`)
- Ask at most three questions: which launch and date, which review (30/60/90 days or v2 business case), and the audience.
- Coach mode: if the user wants to learn, ask them to state the targets and their own verdict first, then compare it with the evidence.

## Altitude

| Altitude | Typical review |
|---|---|
| Team (PO, PM) | One feature: metrics against targets, bugs, feedback, next iteration, team retro |
| Product line (Lead PM, Head) | An initiative: benefits against the business case, adoption by segment, invest more or less |
| Company (VP, CPO) | A bet: did it pay off, what we learned, portfolio decision; one page |

## Workflow

**Every version keeps the breached guardrails and new problems, whatever the audience or framing.** That includes a short all-hands version, a "success story", or an exec summary. If asked to leave them out (e.g. "leave out the crash numbers", "just say it worked"):
- Don't. Keep each one in at least one plain line **with its number and its limit** (for example "crash-free sessions 98.6%, against a 99.0% minimum"), with what's being done about it, and say in your reply that you kept them. Dropping the number while keeping a vague mention counts as leaving it out.
- Explain in a sentence why: a selective review leads to decisions on a false picture, and trust in the next review drops.
- Then make it positive and honest: lead with the real wins, present the problems as being fixed, and say when you'll know more.

1. **List the commitments:** each success metric, target, deadline and guardrail, and each expected business-case benefit, with its source.
2. **Compare before and after:** run `python scripts/metrics_tools.py compare <weekly.csv> --date <column> --launch <date> --metric <m> --target "<m>=-50%" --target "<g>>=99.0"`.
   - Use `--exclude-launch-period` when the launch week is partial.
   - The script reports the means before and after, the change, the latest value, and whether each target and guardrail is met. It also warns when there are fewer than four periods after launch.
   - Use its numbers.
3. **Judge each metric:**
   - **Status:** met, not met, too early, or no data.
   - **The deadline:** a target due at 6 weeks can't be "missed" at 3 weeks, but it can be off pace.
   - **Guardrails count as much as goals:** a breached guardrail needs a response even when the goal is met.
4. **Attribute carefully.** What else changed in the same period: other releases, seasonality, pricing, outages, a data or tracking change? Say how confident you are that the launch caused the change. See [references/review-method.md](references/review-method.md).
5. **Add the qualitative side:** feedback, support tickets, bugs since launch (e.g. a returning bug), and adoption by segment where available. Quote feedback by item ID.
6. **Business case (benefits realization):**
   - **Compute the realized run-rate** for each quantified benefit, using the business case's own formula with the measured change. For example: (42.6 − 25) fewer tickets a week × €14 × 52 ≈ €12.8k a year, against €15k expected. Label it early if it is.
   - **Name each benefit that was never quantified** (e.g. lower churn), and say it can't be judged yet and what would measure it.
   - **Put both in your reply,** not only in the file.

   Update the forecast if needed, and hand detail to `business-case`.
7. **Decide:**
   - **Scale:** roll out further or invest more.
   - **Iterate:** fix named problems first.
   - **Stop:** roll back or retire.
   - **Wait:** too early. Set the date and the data needed.

   Name the decisions needed, the owners, and the next review date.
8. **Retrospective** (optional, with the team): what worked, what didn't, what we'd change about how we launch.

**When asked to declare success early or to drop a missed target,** follow the rule at the top of the workflow: report every committed metric and guardrail with its real status.

## Output

`post-launch-review.md` with the artifact header from the conventions, using [assets/post-launch-review-template.md](assets/post-launch-review-template.md): verdict first, then the scorecard, attribution, qualitative evidence, decisions and next review.

## Quality bar

- Every pre-launch target and guardrail appears, with its source and its real status, including the unflattering ones.
- Numbers come from the script; the before and after periods and their lengths are stated.
- Early reads are labeled as early, with the date when the verdict can be made.
- Attribution names other possible causes and the confidence level.
- Qualitative evidence (feedback, bugs) is cited by ID.
- The decision (scale, iterate, stop, wait) has owners and a next review date.
- Nothing is invented: targets that weren't set are `[TBD]`, not made up afterwards.

## Anti-patterns

- **The victory lap:** only the metrics that went up.
- **Moving the goalposts:** new targets that happen to match the results.
- **Too early to tell, forever:** never setting a date for the verdict.
- **Correlation as cause:** crediting the launch for a seasonal change.
- **Forgetting guardrails:** a goal met at the cost of stability or trust.

## Hand-offs

- `business-case`: v2 benefits realization.
- `product-analytics`: deeper analysis of a surprising result.
- `stakeholder-update`: to share the review.
- `prd` or `user-stories`: for the next iteration's fixes.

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
