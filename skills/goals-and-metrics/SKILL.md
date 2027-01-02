---
name: goals-and-metrics
description: >-
  Defines what success means and how to measure it: North Star and input
  metrics, metric trees, guardrail metrics, precise metric definitions (formula,
  source, owner, cadence), OKRs for a team or the whole product org, OKR
  critiques, and progress check-ins with a computed status per key result. Use
  this whenever someone is setting or reviewing goals, OKRs, KPIs, targets or
  success metrics, asks "how do we measure this?", or needs to know whether
  they'll hit their targets. Not for instrumenting events (use tracking-plan),
  analyzing data (use product-analytics) or designing A/B tests (use ab-test).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-10"
  shared-scripts: "atlassian_fetch"
---

# Goals and metrics

Help teams agree on what success looks like, measure it precisely, and know early whether they're on course. Good goals are few, outcome-based, measurable and owned. Good metrics are defined so precisely that two analysts would compute the same number.

## Before you start

- Read `product-context.md`: strategy, North Star, current goals, metric definitions and where data lives. Read the strategy and current OKR pages too (through a Confluence connector, `python scripts/atlassian_fetch.py confluence-page`, or pastes).
- Identify the job, and ask at most three questions:
  - **Define metrics:** a North Star, a metric tree, or definitions.
  - **Write OKRs** for a period.
  - **Critique OKRs.**
  - **Check progress** on existing OKRs.
- Coach mode: if the user wants to learn, ask them to draft one objective and its key results first, then review it against [references/okr-guide.md](references/okr-guide.md).

## Altitude

| Altitude | Typical output |
|---|---|
| Team (PM) | Success metrics for a feature or initiative; team OKRs that ladder up to company goals |
| Product line (Lead PM, Head) | Product-line OKRs; an input-metric tree under the North Star; guardrails across teams |
| Company (VP, CPO) | The North Star and its tree across products; company product OKRs; metric ownership and review cadence |

## Workflow

### Define metrics (North Star, trees, definitions)
1. Start from the strategy: what value do customers get, and which behavior shows it? Use [references/north-star-and-trees.md](references/north-star-and-trees.md) to choose or test a North Star, and break it into three to five input metrics that teams can move.
2. Add guardrails: metrics that must not get worse while you push the inputs, such as quality, cost, trust or support load.
3. Define every metric with [assets/metric-definition-template.md](assets/metric-definition-template.md), following [references/metric-definitions.md](references/metric-definitions.md):
   - name, formula, unit, source and owner
   - review cadence, segments and caveats
4. Mark baselines you don't have as `[TBD: baseline, source]`. Never estimate a baseline and present it as measured.

### Write OKRs
1. Start from the strategy and last period's results (actuals, not plans).
2. Write one to three objectives: qualitative and directional.
3. Give each objective two to four key results. Each key result:
   - is an outcome
   - has a baseline, a target, a deadline, a data source and an owner
   - stays an outcome: a launch or a task is not a key result, it's how you plan to move one
4. Add one guardrail per objective where gaming or side effects are likely.
5. Check against [references/okr-guide.md](references/okr-guide.md), and use [assets/okr-template.md](assets/okr-template.md).

### Critique OKRs
Run each objective and key result against the checklist in [references/okr-guide.md](references/okr-guide.md). Quote the line, name the problem (output not outcome, no baseline, not measurable, sandbagged or impossible, no owner), and propose a rewrite. Keep `[TBD]` where the data is missing.

### Check progress
1. Put each key result's baseline, target, current value, measurement date and period into a CSV. Run `python scripts/okr_progress.py krs.csv --today <date>`. It computes progress, the share of the period elapsed at the measurement date, a status (done, on track, behind, off track) and the weekly rate needed from now on. Use its numbers; don't eyeball progress.
2. Explain each status in one line, with the evidence. Flag stale measurements.
3. For KRs that are behind, say what would need to be true to recover, and whether it's realistic.
4. Report honestly even when the message is unwelcome. Suggest a recovery plan or a target reset, never a relabeled status.

## Output

Markdown that pastes into Confluence. Name the file after the job (`metrics.md`, `okrs-<period>.md`, `okr-check-<date>.md`) when saving, with the artifact header from the conventions.

## Quality bar

- Every key result is a measurable outcome with a baseline, target, deadline, source and owner (or `[TBD]` for what's missing).
- No more than three objectives and four key results per objective.
- Goals ladder up: each objective names the strategy or company goal it serves.
- Guardrails exist where pushing a metric could cause harm.
- Metric definitions are precise enough to reproduce: formula, filters, time window, source.
- Progress check-ins use the script's numbers and status rule, and flag stale data.
- Nothing is invented: no made-up baselines, benchmarks presented as actuals, or targets without a basis.

## Anti-patterns

- **Task lists as key results:** "Launch X", "Run 10 interviews".
- **Vanity metrics:** totals that only grow (sign-ups ever, page views) instead of rates tied to value.
- **Moving the goalposts:** changing targets or definitions mid-period without saying so.
- **Watermelon check-ins:** "on track" because the team feels good, not because the numbers say so.
- **Metric soup:** twenty KPIs with no tree or priority.
- **Unowned metrics:** nobody accountable for the number or its definition.

## Hand-offs

- `tracking-plan`: when a metric needs new events or properties to be measured.
- `product-analytics`: to investigate why a metric moved.
- `stakeholder-update`: to report the check-in.
- `product-strategy`: when the goals reveal there's no clear strategy behind them.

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
