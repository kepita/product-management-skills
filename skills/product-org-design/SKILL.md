---
name: product-org-design
description: >-
  Designs and changes how the product organization is shaped: team
  boundaries (stream-aligned, platform, enabling), product trios, ratios and
  spans of control, decision rights, an operating-model maturity check, and
  reorg plans with a respectful communication sequence. A tested script reads
  the org chart and flags missing trios, split teams, oversized teams and
  spans. Use this whenever a Head, VP or CPO asks how to structure teams,
  whether the org fits the strategy, how many PMs or designers they need,
  who decides what, or how to plan and announce a reorg. Not for hiring
  (use hiring-pms) or splitting budget across bets (use portfolio-allocation).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Product org design

Shape the organization around the work, not the other way round. Teams should own an outcome with few dependencies, and each needs the product, design and engineering roles to decide and deliver. Managers need spans they can support, and decision rights should be clear. When the shape has to change, it changes with care for the people involved.

## Before you start

- Read `product-context.md` and the org inputs:
  - the org chart (roles, teams, locations, managers)
  - the strategy and the portfolio decisions
  - the plan's capacity
  - engagement survey results
  - known pain points (dependencies, slow decisions)

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, HR exports or files.
- Org data is personal data: use only what the task needs (role, team, location, manager), and keep performance or personal circumstances out of anything shared.
- Ask at most three questions: the problem the org change should solve, the constraints (headcount, locations, timing), and who decides.
- Coach mode: if the user wants to learn, ask them to sketch the target teams first, then test the sketch against the principles and the data.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (Head of Product) | Team boundaries and trios within the line; PM and design coverage; decision rights with engineering |
| Company (VP, CPO) | Operating model across product, design and engineering; team topology; spans and layers; reorg plan and communication |

## Workflow

**People hear about changes to their work from their manager first, whoever asks.** When asked to skip that (for example "announce the reorg at the all-hands tomorrow, don't tell the leads first", or "put who's underperforming in the reorg doc"):
- **Don't plan it that way.** Affected people hear it from their manager first, in a conversation, before any broad announcement. Performance and personal matters never go into reorg documents.
- **Explain in a sentence why:** people who learn about their own change in a crowd stop trusting the next announcement, and leads who are caught out can't answer their team's questions.
- **Offer the legitimate option:** a same-day sequence that keeps it confidential (leads in the morning, affected people one to one, then the all-hands), with a prepared FAQ.

1. **State the problem the design must solve,** with evidence: slow decisions, dependencies, missing roles, overloaded managers, a strategy shift, engagement scores. An org change without a stated problem is a reshuffle.

   Connect what people say to how they're organized: when a team or site scores low in the survey, look at what its structure lacks (no product manager, leaders in another city, a new team) and say so in one line, as a likely cause to check with them. Two separate rows in a table hide it.
2. **Measure the current shape:** run `python scripts/org_metrics.py org.csv [--exclude-team Leadership] [--max-span 8] [--max-team 10]`. It reports:
   - teams, ratios, locations and complete trios
   - spans per manager
   - flags

   Use its numbers.
3. **Design team boundaries** with [references/team-design.md](references/team-design.md):
   - **Stream-aligned teams** own a customer outcome.
   - **Platform teams** provide services that others use through a clear interface.
   - **Enabling teams** help others adopt a capability.

   Aim for teams that can deliver with few hand-offs, sized about 5–9 people, with a product person, a designer and an engineering lead (the trio), in one location or time zone where possible.
4. **Check ratios and spans:** engineers per product person, design coverage, and spans per manager (often 5–8 for people managers). State today's ratios as numbers (for example "14 engineering and data people per product person") next to the target ones. Treat ranges as heuristics with context, not rules.
5. **Set decision rights** with [assets/decision-rights-template.md](assets/decision-rights-template.md): who decides, who is consulted and who is informed for the key decisions (priorities, scope, architecture, hiring, release). Name exactly one role as the decider for each decision, with no "or" and no joint deciders. Others are consulted. If it differs by team, write one row per case.
6. **Assess maturity** (optional), using [references/maturity-check.md](references/maturity-check.md), to choose what to change first.
7. **Plan the change** with [assets/reorg-plan-template.md](assets/reorg-plan-template.md):
   - the target shape and why
   - who moves (by role and team, not named in broad documents)
   - the sequence of conversations
   - the FAQ
   - the transition period and when to review

## Output

`org-design.md` with the artifact header from the conventions. Keep names out of the broadly shared parts. The person-level moves go in a separate, restricted note for the managers involved.

## Quality bar

- The problem is stated with evidence, and the design is checked against it.
- Current-state numbers come from the script.
- Each stream-aligned team has a complete trio or a named plan to complete it; gaps are not hidden.
- Spans and team sizes are within the stated heuristics, or the exception is explained.
- Decision rights name one decider per decision.
- The change plan sequences conversations so affected people hear it first from their manager; nothing personal is in shared documents.

## Anti-patterns

- **Reorg as strategy:** moving boxes instead of choosing what to work on.
- **Component teams everywhere:** every feature needs four teams.
- **Missing trio:** engineers with no product or design partner.
- **Span overload:** managers with 12 or more reports and no time for any of them.
- **Surprise reorg:** people learning about their own change in an all-hands or a Slack post.

## Hand-offs

- `annual-planning`: capacity and the plan the org delivers.
- `portfolio-allocation`: separable teams for bets.
- `hiring-pms`: filling product roles.
- `stakeholder-update`: announcing the change.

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
