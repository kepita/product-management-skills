---
name: product-strategy
description: >-
  Writes and critiques product strategy: a vision statement, a diagnosis of the
  situation backed by evidence, explicit choices about where to play and how to
  win (including what we won't do), coherent actions, how progress will be
  measured, and what must be true. Works for a product area, a product line or
  the whole company, as a one-pager or a narrative memo. Use this whenever
  someone needs a product strategy or vision, has to refresh one, prepares a
  strategy offsite or board discussion, or wants to know whether a document is
  really a strategy. Not for roadmaps (use roadmap), goals and OKRs (use
  goals-and-metrics) or market sizing (use market-analysis).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-10"
  shared-scripts: "atlassian_fetch"
---

# Product strategy

A strategy is a set of choices that explains how you'll win, grounded in an honest diagnosis of your situation. It's not a list of goals, a vision statement or a roadmap. This skill helps leaders make those choices explicit, connect them to evidence, and write them so a team can act on them.

## Before you start

- Read `product-context.md` and the evidence available:
  - the current strategy and OKR pages
  - market and competitor analysis, win/loss data
  - research and metrics

  Get them through the first route that works: a Confluence connector, `python scripts/atlassian_fetch.py confluence-search` and `confluence-page`, or files and pastes.
- Clarify, inferring where you can and asking at most three questions:
  1. **The scope:** product area, product line or company.
  2. **The horizon:** e.g. 2027–2028.
  3. **The job:**
     - draft a new strategy
     - refresh an existing one
     - critique a document
     - write a vision only
- Coach mode: if the user wants to build strategic thinking, ask them for their diagnosis in three sentences first, then challenge it with the evidence.

## Altitude

| Altitude | Scope | What it must show |
|---|---|---|
| Product area (Lead PM) | One product area within the company strategy | How it ladders up: the company choice it serves, and the local choices that follow |
| Product line (Head) | A product line or group | Where to play within the line, how it wins against named alternatives, investment focus |
| Company (VP, CPO) | The product portfolio | Vision; portfolio choices (grow, maintain, exit); investment mix; how product strategy serves company strategy |

## Workflow

1. **Collect the evidence** and write it down with sources: customer problems, market and competitors, win/loss, metrics, capabilities and constraints. Mark gaps `[TBD]`; don't fill them with plausible statements.
2. **Diagnose.** In two to four sentences, name the critical challenge: what's really going on, and why it matters. Ground each claim in evidence (cite it). See [references/strategy-kernel.md](references/strategy-kernel.md).
3. **Choose** with the same reference:
   - **Where to play:** customers, segments, jobs, channels, regions.
   - **How to win:** the advantage you'll build and why customers will choose you over named alternatives, including the status quo.
   - **What you won't do.** Every real choice excludes something; write it down.
4. **Set coherent actions:** three to five actions that reinforce each other and follow from the choices. Name what gets more investment and what gets less.
5. **Measure progress:** the North Star or key metrics and leading indicators. Hand off detail to `goals-and-metrics`.
6. **State what must be true:** the assumptions the strategy depends on, how you'll test them, and the signals that would make you change course.
7. **Add a vision** if asked or at company altitude: a short, vivid statement of the future for customers. See [references/vision.md](references/vision.md).
8. **Test it** against [references/bad-strategy-checklist.md](references/bad-strategy-checklist.md) and fix what fails.
9. **Write it** in the format that fits ([references/formats.md](references/formats.md)): the one-pager ([assets/strategy-one-pager.md](assets/strategy-one-pager.md)) by default, a narrative memo for exec or board reading.

### Critiquing a strategy
Run the document through the bad-strategy checklist and the kernel:
- Is there a diagnosis? Are there choices? Do the actions follow from them?
- Quote the weak lines and explain the problem.
- Propose the questions that would turn it into a strategy, with a skeleton rewrite that uses `[TBD]` where only the leadership team can choose.

## Output

`strategy.md` (or the file name the user gives), starting with the artifact header from the conventions. Markdown that pastes into Confluence.

## Quality bar

- **Diagnosis:** it names a specific challenge, backed by cited evidence.
- **Choices:** they are explicit, and at least two "won't do" statements exclude something tempting.
- **Actions:** they follow from the choices and reinforce each other; investment shifts are named.
- **Altitude:** the strategy ladders up to the company strategy (or, at company altitude, covers the portfolio).
- **Measurement:** progress is measurable through named metrics; assumptions and change-course signals are stated.
- **Evidence:** nothing is invented, with no made-up market statistics, quotes or competitor facts; gaps are `[TBD]`. Numbers you calculate from the inputs (sums, rounded products) are labeled as calculations, with the inputs they come from.
- **Length:** a reader can explain it in two minutes after reading.

## Anti-patterns

- **Goal soup:** "Be #1, grow 40%, delight customers." Goals aren't strategy.
- **Fluff:** impressive words with no choices behind them.
- **Everything strategy:** serving every segment with every feature.
- **Ignoring the challenge:** a plan that never names the obstacle.
- **Borrowed evidence:** generic industry statistics standing in for knowledge of your customers.
- **Roadmap in disguise:** a list of features instead of choices.

## Hand-offs

- `market-analysis`: when the diagnosis needs market or competitor evidence.
- `goals-and-metrics`: to turn the strategy into OKRs and a metric tree.
- `roadmap`: to sequence the actions.
- `red-team-review`: a board or exec read before presenting.
- `business-case` or `portfolio-allocation`: to fund the choices.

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
