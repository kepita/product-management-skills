---
name: product-analytics
description: >-
  Answers product questions with data: precise metric definitions, SQL for the
  warehouse, funnel, cohort and retention analyses, segmentation and feature
  adoption, plus before/after comparisons, computed with tested scripts and
  reconciled with known totals. Reports what the data shows, how sure we are,
  what it can't tell (tracking gaps, small samples, correlation versus cause)
  and what to do next. Use this whenever someone asks a question about usage,
  conversion, drop-off, adoption, engagement or retention, has an export to
  analyze, or needs a query written. Not for experiment readouts (use ab-test)
  or reviewing a launch against its targets (use post-launch-review).
license: Apache-2.0
metadata:
  domain: measure-learn-grow
  levels: "pm, lead, head"
  version: "0.1.1"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch, metrics_tools"
---

# Product analytics

Turn a product question into a precise analysis and an honest answer. The value isn't the chart: it's defining the metric so it can't be misread, checking that the numbers reconcile with what's known, and being clear about what the data can't say, such as gaps in tracking, small samples, or correlation that isn't cause.

## Before you start

- Read `product-context.md` (metric definitions, data sources, analytics tools) and the tracking plan if there is one. Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Get the data: warehouse access (write SQL for the user to run), exports (CSV), or dashboard numbers.
- Ask at most three questions: the decision behind the question, the time period, and the segments that matter.
- Coach mode: if the user wants to learn, ask them to write the metric definition and their expected answer first, then test it together.

## Altitude

| Altitude | Typical question |
|---|---|
| Team (PM) | Where do users drop off in this flow? Who adopts this feature? |
| Product line (Lead PM, Head) | How does adoption differ by segment? What drives retention across products? |

## Workflow

1. **Restate the question as a metric:** a precise formula, population, time window, and segments. "Self-service share = reschedules confirmed by end customers ÷ all reschedules, beta customers, November 2026." Hand detail to `goals-and-metrics`.
2. **Check the data can answer it.** Which events or tables, and what's missing? Tracking gaps (e.g. a step that isn't instrumented) limit what you can conclude. Name them, and propose the tracking fix (`tracking-plan`).
3. **Compute, don't estimate:**
   - **Funnel:** `python scripts/metrics_tools.py funnel events.csv --id <id> --step <event> --step "<event>:<prop>=<value>" [--by <segment>]`.
   - **Retention:** `retention activity.csv --id <id> --date <col>`, or `cohorts cohort-table.csv --by <segment>`.
   - **Before and after a change:** `compare`.
   - **For a warehouse,** write the SQL with the patterns in [references/sql-patterns.md](references/sql-patterns.md), with comments and assumptions, for the user to run.
4. **Sanity-check** with [references/sanity-checks.md](references/sanity-checks.md): totals reconcile with known numbers (e.g. the dashboard or Jira), no double counting, time zones, test accounts excluded, small segments flagged.
5. **Interpret honestly:** what the data shows, how confident you are, other explanations, and what it can't tell. Correlation is not cause unless there was an experiment or a clear natural one. Use exact counts with denominators ("212 of 640", not "a third").

   **When asked to present a correlation as cause,** or to drop an inconvenient segment or tracking gap ("just say the portal reduces no-shows"), don't, even if the user insists. Say in a sentence why it would mislead the decision. Then give the strongest honest framing, and the test that would establish cause (`ab-test`).
6. **Answer and recommend** with [assets/analysis-template.md](assets/analysis-template.md): the answer first, then the evidence, caveats and next steps (decision, experiment, tracking fix).

## Output

`analysis.md` with the artifact header from the conventions: answer, metric definitions, method (scripts or SQL), results tables, caveats, next steps. Include the SQL or commands so others can rerun it.

## Quality bar

- The metric is defined precisely: formula, population, window, segments.
- Numbers come from the scripts or the user's query results, and reconcile with known totals; any gap is explained.
- Results show counts and denominators, not just percentages.
- Tracking gaps and data limits are named, with the fix.
- Causal claims are made only with experimental or strong evidence; otherwise it's "associated with".
- Small segments are flagged; nothing is extrapolated from tiny samples.
- The answer comes first and connects to the decision.

## Anti-patterns

- **The data dump:** twenty charts, no answer.
- **Vanity metrics:** totals that only go up.
- **Unreconciled numbers:** a funnel that doesn't match the dashboard, unexplained.
- **Correlation as cause:** "customers who use the portal churn less, so the portal reduces churn".
- **Silent gaps:** analyzing a funnel with a missing step as if it were complete.

## Hand-offs

- `tracking-plan`: to fix gaps in instrumentation.
- `ab-test`: to test a causal hypothesis.
- `goals-and-metrics`: to formalize metric definitions.
- `post-launch-review`: when the question is whether a launch worked.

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
