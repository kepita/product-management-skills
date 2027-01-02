---
name: backlog-management
description: >-
  Keeps a product backlog healthy and ordered: structure from themes to
  epics to stories, a ranked top of the backlog with the reasoning, a
  refinement agenda, and a health audit of a Jira export that finds stale,
  stuck, oversized, unestimated and duplicate items, missing acceptance
  criteria and priority inflation. Cleanup is proposed for review, never
  done in Jira directly. Use this whenever a PO or PM asks to clean up,
  groom, order or audit a backlog, prepare refinement, or decide what's next
  in line. Not for writing individual stories (use user-stories) or ranking
  big bets with scoring models (use prioritization).
license: Apache-2.0
metadata:
  domain: delivery
  levels: "po, pm"
  version: "0.1.0"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch, jira_csv"
---

# Backlog management

A backlog is a list of options, not a list of promises. This skill keeps it short at the top, honest about what's stale, and ordered for a reason everyone can repeat. It audits the export, proposes what to fix, merge, split or archive, and prepares refinement. Changes are proposed for the owner to apply; nothing is changed in Jira directly.

## Before you start

- Read `product-context.md`: goals, the current quarter's priorities, team, and ways of working.
- Get the backlog through the first route that works:
  1. a Jira connector
  2. `python scripts/atlassian_fetch.py jira-search --jql "project = KST AND statusCategory != Done"`
  3. a CSV export
  4. a pasted list

  To find duplicates of finished work, also export recently done items.
- Ask at most three questions: which team or board, the next milestone or sprint goal, and who decides priority.
- Coach mode: if the user wants to learn, ask them to name their top five items and why, before you show the audit.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO) | Audit and clean the team's backlog; order the next two sprints; refinement agenda |
| Product line (PM, Lead PM) | Backlog structure across teams (themes, epics), shared rules for "ready", and health across boards |

## Workflow

**Order, don't inflate; propose, don't purge.** When asked to make everything urgent or to clean up without review (for example "mark all of them Highest so the team takes them seriously", "just delete everything older than six months"):
- **Don't produce the bulk change.** Priority that's on everything means nothing, and silent deletion loses context that customers or colleagues may still need.
- **Explain in a sentence why.**
- **Produce instead:** a ranked top of the backlog (about two sprints deep) with the reason for each position, and an archive list with a reason per item, for the owner to review and apply. Offer the Jira CSV or the list of keys for the changes they approve.

1. **Audit:** run `python scripts/backlog_health.py backlog.csv --as-of <today> [--compare done.csv]`. It checks for stale, stuck, oversized and unestimated items, missing acceptance criteria, missing epics, duplicates (including work already done) and priority inflation. Use its counts and item lists.
2. **Decide what each finding needs,** using [references/health-rules.md](references/health-rules.md):
   - **Duplicates:** merge, or close as done.
   - **Stale items:** archive with a reason, or confirm they're still wanted.
   - **Oversized items:** split, handing off to `user-stories`.
   - **Missing criteria:** refine.
   - **Stuck items:** ask what's blocking them.
3. **Structure:** check that items roll up into epics and themes that match the goals. Orphans either join an epic or justify themselves.
4. **Order the top** with [references/ordering.md](references/ordering.md): goals and deadlines first (for example a customer commitment), then risk reduction and dependencies, then value against size. Write one line of reasoning per position, and show where the line falls for the next sprint.
5. **Prepare refinement** with [assets/refinement-agenda-template.md](assets/refinement-agenda-template.md): which items, what each needs (criteria, a split, a question for the customer), who prepares it, and time-boxes. Name one person for **every item** on the agenda, including the quick ones: who gets it ready before the meeting, which isn't always who leads the discussion. If nobody can prepare an item in time, move it to the next session.
6. **Write the proposal** with [assets/backlog-review-template.md](assets/backlog-review-template.md):
   - the health summary
   - the ranked top
   - the proposed changes: merge, split, archive and refine, each with a reason
   - the refinement agenda

   Offer a Jira CSV (`python scripts/jira_csv.py`) only for new or rewritten stories; edits to existing items go as a list of keys for the owner.

## Output

`backlog-review.md` with the artifact header from the conventions; optionally a CSV of new or rewritten stories.

## Quality bar

- Health findings come from the script, with counts and item keys.
- Every proposed change (merge, split, archive, refine) names the item and the reason; nothing is changed in Jira by the skill.
- The top of the backlog is ranked, about two sprints deep, with one line of reasoning each, tied to goals and commitments.
- Priority labels mean something: at most a small share of items is at the top level.
- Duplicates of finished work are caught.
- The refinement agenda says what each item needs and who prepares it.

## Anti-patterns

- **The landfill:** hundreds of items nobody will ever build.
- **Priority inflation:** half the backlog at "Highest".
- **Silent purge:** deleting old items without telling the people who asked for them.
- **Unready top:** the next sprint's items still lack criteria or are too big.
- **Orphans:** stories that serve no epic or goal.

## Hand-offs

- `user-stories`: splitting and rewriting items, criteria, Jira CSV.
- `prioritization`: scoring larger bets (planned).
- `sprint-ceremonies`: sprint planning from the ordered top.
- `stakeholder-update`: telling requesters what was archived and why.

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
