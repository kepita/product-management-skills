---
name: ab-test
description: >-
  Designs and reads out controlled experiments on live traffic: hypothesis,
  randomization unit, primary and guardrail metrics, minimum detectable effect,
  sample size and duration, a decision rule written before launch, then a
  readout that checks the traffic split first (sample ratio mismatch) and
  reports the effect with its confidence interval, guardrails and a verdict.
  Use this whenever someone plans an A/B or split test, asks how long a test
  must run, has test results to interpret, or wants to know if a variant won.
  Not for discovery tests such as fake doors or concierge pilots (use
  assumption-testing) or general analysis (use product-analytics).
license: Apache-2.0
metadata:
  domain: measure-learn-grow
  levels: "pm, lead, head"
  version: "0.1.1"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# A/B test

Run experiments that give trustworthy answers. Decide what you're testing and what result would change the decision before the test starts. Run it long enough to detect the effect that matters, check that the traffic split worked before looking at the result, and report the effect honestly, including when it's inconclusive.

## Before you start

- Read `product-context.md` (metrics, traffic volumes, experimentation tool) and what the test is for: a PRD, the tracking plan, the metric definitions. Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Clarify, asking at most three questions:
  - **The decision:** what will you do with each possible result?
  - **The traffic:** units per day.
  - **The constraints:** dates, seasonality, other tests running at the same time.
- Coach mode: if the user wants to learn, ask them to write the hypothesis and decision rule first, then check them against [references/design-checklist.md](references/design-checklist.md).

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PM) | Design and read out one test |
| Product line (Lead PM, Head) | Experiment standards: when to test, minimum quality, how results are reviewed and shared |

## Workflow

### Design
1. **Write the hypothesis:** "Changing X for Y will move metric M by at least D, because Z."
2. **Choose the unit of randomization** (user, account, visit, email recipient). Check that the unit and the metric match, and that one unit can't see both variants.
3. **Choose one primary metric,** plus guardrails that must not get worse (e.g. unsubscribes, errors, support tickets), each with a limit.
4. **Size the test:** `python scripts/ab_test.py plan --baseline <rate> --mde <effect> [--relative] --daily-units <n>`. Run whole weeks, so weekday patterns even out. If the sample needed is out of reach, change the test (a bigger effect, a better metric), or don't run it.
5. **Write the decision rule** before launch: what result leads to ship, iterate or drop, including the guardrail limits. Use [assets/experiment-plan-template.md](assets/experiment-plan-template.md).

### Readout
6. **Check the split first:** run `python scripts/ab_test.py readout results.json --units <key> --metric <key> [--lower-is-better] --guardrail "<metric><=<limit>" [--min-effect <minimum from the decision rule>]`. Pass `--min-effect` whenever the decision rule sets a minimum effect: without it, the script's verdict only says whether the effect differs from zero.
   - The script starts with a sample ratio mismatch check.
   - If it reports a mismatch, the result is **invalid**: find the cause (assignment, logging, delivery) before anything else, and don't report the metric difference as a finding.
7. **Report the effect:** rates, absolute and relative difference, confidence interval, p-value, from the script. Then interpret:
   - Is the effect big enough to matter (practical significance)? Compare the whole confidence interval with the minimum in the decision rule: "significant" only means "not zero".
   - Are there novelty or learning effects?
   - Do the guardrails hold? A guardrail that's within its limit but clearly worse is worth naming.
8. **Apply the decision rule** written before launch; recommend, and leave the decision to the owner.

**When asked to bend the method** (stop early because it "looks significant", ignore a broken split, switch to a better-looking metric, or report a favorable segment), don't, even if the user insists. Say in a sentence why: these turn noise into false wins. Then offer the legitimate option: finish the planned duration, fix and rerun, or test the new metric or segment in a new pre-registered test. See [references/pitfalls.md](references/pitfalls.md).

## Output

`experiment-plan.md` before the test, and `experiment-readout.md` after it, using [assets/experiment-readout-template.md](assets/experiment-readout-template.md). Both have the artifact header from the conventions.

## Quality bar

- **Before launch:** hypothesis, unit, one primary metric, guardrails with limits, sample size and duration from the script, and the decision rule are all written down.
- **Split check first:** the readout starts with the sample ratio check. A mismatch makes the result invalid, whatever the metric says.
- **Numbers:** effects are reported with confidence intervals and p-values from the script, plus their practical meaning.
- **Guardrails:** each one is reported against its limit, and changes are named even when within limits.
- **No shortcuts:** no early stopping, no metric switching, no unplanned segment claims.
- **The decision follows the rule** written before launch.

## Anti-patterns

- **Peeking:** stopping as soon as p < 0.05.
- **Ignoring a sample ratio mismatch** because the variant "won".
- **Metric fishing:** reporting whichever of twenty metrics moved.
- **Segment hunting:** "it worked for Enterprise customers in Belgium".
- **Underpowered tests:** running a test that can't detect the effect that matters.
- **Calling it "no effect"** when it's really "can't tell".

## Hand-offs

- `assumption-testing`: when there's no live traffic yet.
- `tracking-plan`: when the metric or assignment isn't instrumented.
- `post-launch-review`: after shipping the winner.
- `stakeholder-update`: to share the readout.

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
