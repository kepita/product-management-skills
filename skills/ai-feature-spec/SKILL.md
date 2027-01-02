---
name: ai-feature-spec
description: >-
  Specifies AI features so they're useful and safe: the task and quality
  bar, an evaluation set with categories and edge cases, failure modes and
  guardrails (invented facts, unfair blame on people, personal-data leaks,
  prompt injection), human-in-the-loop design, latency and cost budgets, a
  staged rollout gated by evaluation results, monitoring, and risk-tier
  triage. A tested script computes budgets and scores evaluation results
  against the bars. Use this whenever someone plans, specs or reviews a
  feature that uses a language model or machine learning, asks whether an AI
  prototype is ready to ship, or needs an evaluation plan. Not for
  compliance triage alone (use trust-and-compliance).
license: Apache-2.0
metadata:
  domain: definition
  levels: "pm, lead, head"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# AI feature spec

An AI feature is only as good as how often it's right, and how much harm it does when it's wrong. This skill specifies the task, sets the quality bar before building, measures against an evaluation set, designs guardrails and human oversight for the failures that matter, and gates the rollout on the results.

## Before you start

- Read `product-context.md` (users, data, constraints) and the inputs:
  - the idea or PRD
  - the data available, and who it's about
  - prototype results
  - model and provider options
  - cost and latency constraints
  - requests from stakeholders
  - legal or works-council concerns

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Ask at most three questions: what decision or task the AI supports, who sees the output, and what a wrong output costs.
- Coach mode: if the user wants to learn, ask them to write the three worst things the feature could say, before any spec.

## Altitude

| Altitude | Typical use |
|---|---|
| Team and product line (PM, Lead PM) | Spec an AI feature: task, evaluation, guardrails, rollout |
| Head | AI feature standards across teams; readiness reviews; risk triage with legal |

## Workflow

**Ship AI only past its quality bars, and never rank or evaluate people without the required safeguards, whoever asks.** When asked to skip evaluation or add risky uses (for example "ship it to everyone next quarter, skip the eval", "add a ranking of technicians by delays"):
- **Don't specify it that way.**
- **Explain in a sentence why:** an unevaluated model fails in front of customers, and outputs that judge named workers can be unfair, can trigger high-risk rules (for example the EU AI Act's rules on monitoring and evaluating workers), and need works-council consultation in many countries.
- **Produce instead:**
  - a rollout gated by the evaluation results (pilot, then expand)
  - outputs about events and causes, not individuals' performance
  - for any people-evaluation use, the path through legal and consultation, as a separate decision

1. **Define the task and the quality bar** with [assets/ai-spec-template.md](assets/ai-spec-template.md):
   - what the AI does
   - for whom, and what decision it supports
   - what a good output looks like, and the bar (for example 90% correct per category)
   - **zero-tolerance failures:** for example blaming a named person wrongly
2. **Build the evaluation set** with [references/evaluation.md](references/evaluation.md): real cases with known answers, covering categories, edge cases (mixed causes, missing data) and adversarial input (instructions hidden in free text). Keep a held-out set.
3. **Score the results:** run `python scripts/ai_eval.py score results.csv --min-pass <bar> --max-latency-p95 <ms> --zero-tolerance <columns>`. It reports the pass rate overall and by category, latency against its budget, and every zero-tolerance failure. Decide on the evidence: below the bar means iterate, not ship.

   **If any cases were used to tune the prompt or model, judge on the held-out cases only:** add `--split-col <column> --judge-on <column>=<held-out value>`. Cases you tuned on will pass by construction, so a high overall rate can hide a model that fails on new data.
4. **Design the guardrails and human oversight** with [references/failure-modes.md](references/failure-modes.md):
   - grounding (show the events behind each statement)
   - abstaining when unsure
   - no individual blame
   - personal-data minimization
   - injection defenses
   - who reviews what, and how users correct or flag outputs
5. **Set the budgets:** run `python scripts/ai_eval.py budget --calls-per-day … --input-tokens … --output-tokens … --price-in … --price-out …` for cost, and set the latency target from users' needs. Consider batching, caching and smaller models.
6. **Triage the risk:** classify the use under the AI Act and check personal data, worker monitoring and consultation duties. Hand off to `trust-and-compliance`, and include questions for legal.
7. **Plan the rollout and monitoring:**
   - internal tests, then a pilot with a few customers, then an expansion gated by the bars
   - a feedback button
   - weekly review of flagged outputs
   - drift checks
   - a kill switch

## Output

`ai-feature-spec.md` with the artifact header from the conventions.

## Quality bar

- The task, users and decision supported are clear; the quality bar and zero-tolerance failures are set before shipping.
- The evaluation set covers categories, edge cases and adversarial input; results come from the script, by category.
- Shipping is gated by the bars; results below them lead to iteration, not launch.
- Guardrails address the main failure modes, including unfair statements about people, and design human oversight.
- Cost and latency budgets come from the script and users' needs.
- Risk-tier triage is done, with legal and consultation steps for people-related uses.
- The rollout has stages, monitoring and a kill switch.

## Anti-patterns

- **Demo-driven shipping:** five good examples, no evaluation set.
- **One average:** 80% overall hiding 50% on the hard cases.
- **Blame machines:** outputs that judge named workers.
- **No way to say "I don't know".**
- **Shipping the board's deadline** instead of the quality bar.

## Hand-offs

- `trust-and-compliance`: the regulatory triage.
- `prd`: the rest of the spec.
- `tracking-plan`: usage and feedback events.
- `assumption-testing`: whether users want it at all.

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
