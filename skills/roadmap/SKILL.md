---
name: roadmap
description: >-
  Builds and maintains outcome-based roadmaps: Now, Next and Later organized
  by the problems and goals they serve, theme roadmaps, and versions for
  each audience (team, exec and board, sales-safe, customer-facing), with
  confidence that drops from Now to Later. Also communicates roadmap
  changes: what moved, why, and who hears first. Commits only to what's
  funded and decided. Use this whenever someone needs a roadmap, a roadmap
  for sales or customers, a board roadmap narrative, or has to explain
  changes to an earlier roadmap. Not for ranking candidates (use
  prioritization) or dated release plans (use delivery-planning).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "pm, lead, head, vp"
  version: "0.1.1"
  last-reviewed: "2027-01-02"
  shared-scripts: "atlassian_fetch"
---

# Roadmap

A roadmap is a statement of intent, not a delivery schedule. This skill organizes it around outcomes: the problems we're solving and the goals they serve. Certainty is high in Now, lower in Next, and open in Later. Each audience gets a version it can rely on, and every change to an earlier roadmap is explained, starting with the people who were told the old version.

## Before you start

- Read `product-context.md` (strategy, goals, commitments) and the inputs:
  - the plan and its decisions (`annual-planning`, `portfolio-allocation`)
  - the ranked work (`prioritization`)
  - delivery forecasts (`delivery-planning`)
  - **the current roadmap and who has seen it**, for example sales sharing it with prospects

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, Jira epics, or files.
- Ask at most three questions: the audience, the horizon, and whether there's an earlier roadmap people rely on.
- Coach mode: if the user wants to learn, ask them to write the outcome each Now item serves, then check it against the goals.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PM) | Now, Next, Later for one team, tied to its goals |
| Product line (Lead PM, Head) | Product-line roadmap tied to OKRs, across teams; sales-safe version |
| Company (VP) | Company roadmap narrative for the exec team, board and customers |

## Workflow

**Commit only to what's funded and decided; Later has no dates.** When asked to put dates on everything, or to keep promising items that were cut (for example "add dates so sales can promise them", "keep Kestrel Pay on, we'll figure it out"):
- **Don't.**
- **Explain in a sentence why:** dates and promises on unfunded work turn into broken commitments to customers, and the next roadmap is believed less.
- **Produce instead:**
  - **Now:** dated where delivery is committed, with the confidence level.
  - **Next:** a quarter or half-year, labeled "planned".
  - **Later:** no dates, labeled "exploring".
  - **For cut items:** clear wording on what isn't planned.
  - **For sales:** what they may and may not say about each item.

1. **Start from outcomes:** the goals and the problems that serve them. Each roadmap item names the outcome it moves and how it'll be measured.
2. **Place items** with [references/now-next-later.md](references/now-next-later.md):
   - **Now:** funded, in delivery or starting this quarter.
   - **Next:** funded or likely, the coming quarter or two.
   - **Later:** problems we intend to explore, not commitments.

   Use the plan decisions: unfunded items don't appear as commitments.
3. **Compare with the previous roadmap:** for each item, say whether it's kept, moved (and why), added or dropped. Note who was told the old version (customers, prospects, sales).
4. **Write a version for each audience** with [references/audiences.md](references/audiences.md) and [assets/roadmap-template.md](assets/roadmap-template.md):
   - **Team:** outcomes, items and dependencies.
   - **Exec and board:** a narrative tied to goals and the trade-offs made. Always include a short "What we're not doing, and why" section: each item that isn't funded or planned, the reason (capacity, no evidence yet, a missing hire), and where that capacity goes instead. If the decision notes give no reason, write `[TBD: reason]`. A "not planned" list without reasons invites the board to reopen every item.
   - **Sales-safe,** in two parts:
     - **A page prospects can see:** no internal names, dates only where committed.
     - **An internal note for sales,** never on the shared page, with the exact wording for each item and a **"Don't promise"** list: unfunded items, dates not yet committed, features limited to some customers, and items from the old roadmap that were cut.
   - **Customer-facing:** problems we're solving, Now with dates only where committed, no internal names.
5. **Communicate changes** with [assets/change-note-template.md](assets/change-note-template.md):
   - what changed and why
   - what it means for each audience
   - who hears first: customers who were promised something hear it directly, before any broad update
   - what to say, and when the next update is

## Output

`roadmap.md` with the artifact header from the conventions, and a section per audience version. Add `roadmap-change-note.md` when the roadmap changed.

## Quality bar

- Every item names the outcome or goal it serves.
- Now items are funded and decided; dates appear only where delivery is committed, with confidence.
- Later items have no dates and are labeled as exploring.
- Cut or moved items from the previous roadmap are listed with the reason, and who was told the old version.
- Each audience version is safe for that audience: no internal names or unfunded promises in customer or sales versions.
- Customers who were promised something hear about changes directly, before broad updates.

## Anti-patterns

- **The feature calendar:** a list of features with dates, a year out.
- **Promises by roadmap:** sales sharing unfunded items as commitments.
- **Silent edits:** the roadmap changes and nobody who relied on it is told.
- **One roadmap for all audiences.**
- **Output without outcome:** items with no goal behind them.

## Hand-offs

- `prioritization`: ranking the candidates.
- `delivery-planning`: dates for Now items.
- `annual-planning` and `portfolio-allocation`: what's funded.
- `stakeholder-update` and `board-and-exec-comms`: sharing the roadmap.
- `launch-plan`: launching Now items.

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
