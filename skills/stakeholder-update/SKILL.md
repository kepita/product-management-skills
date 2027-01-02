---
name: stakeholder-update
description: >-
  Writes status updates that people actually read: weekly and monthly product
  updates, sprint summaries, steering-committee notes and exec summaries, built
  from Jira, Confluence and GitHub (or pasted notes) and tuned to the audience.
  Use this whenever someone needs to tell stakeholders, their manager, leadership
  or their team where work stands, what changed, what is at risk or what they need,
  even if they just say "where are we with X?" or "write my Friday update". Not
  for board decks or strategy memos (use board-and-exec-comms) or outage messages
  to customers (use incident-comms).
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-09"
  shared-scripts: "atlassian_fetch"
---

# Stakeholder update

Turn scattered signals (Jira, Confluence, GitHub, notes) into an update a busy reader can act on in two minutes: what changed, what's at risk and what you need from them. A good update is honest about status, specific about evidence, and short.

## Before you start

- Read `product-context.md` if it exists (working folder, project knowledge or conversation): initiatives, goals and metrics, stakeholders and what each cares about, Jira project keys, Confluence spaces, GitHub repositories. If it's missing, continue with what the user gives you and suggest the `product-context` skill afterwards.
- Pin down four things, inferring them where you can and asking only for what's missing (at most three questions):
  1. **Audience:** team, stakeholders, leadership or execs. This sets the altitude.
  2. **Period:** e.g. the sprint that just closed, this week, this month.
  3. **Scope:** initiatives, epics, Jira project or team.
  4. **Channel:** Confluence page, email or chat message.
- If the user wants to learn to write updates themselves, switch to coach mode: ask them for the headline first, then review their draft against the quality bar below.

## Altitude

| Altitude | Reader wants | Shape |
|---|---|---|
| Team (PO, PM) → team and close stakeholders | What moved, what's blocked, who does what next | Status table plus items with Jira keys; up to a page |
| Product line (Lead PM, Head) → leadership and peers | Progress against goals, risks, decisions needed | Outcomes and OKRs first; a few keys as evidence; half a page |
| Company (VP, CPO) → execs | Are we on track for what matters, what do you need from me | Five to eight lines, then an optional appendix; no ticket lists |

Read [references/audiences.md](references/audiences.md) when you're unsure what a given reader needs.

## Workflow

1. **Gather the facts.** Use the first route that works, and note which one you used. [references/sources.md](references/sources.md) lists the JQL queries, CQL queries and `gh` commands.
   - **Jira and Confluence:** a connector; or `python scripts/atlassian_fetch.py` (`jira-search`, `confluence-search`, `confluence-page`) with an API token; or the user's logged-in browser; or a Jira CSV export and pasted pages.
   - **GitHub:** a connector, `gh`, or pasted `git log` output.
   - **From Confluence, look for:** the latest meeting notes (decisions, action items), the OKR or goals page, and the initiative page.
2. **Compute, don't estimate.** Run `scripts/collect_status.py` on the Jira CSV and any git logs or pull-request JSON, for the period and sprint. It counts resolved, added and blocked items, sprint points committed versus done, epic progress, merged work per repository, and reconciliation gaps. Use its numbers; don't recount by hand.
3. **Check the reconciliation section** before writing anything:
   - **Code merged but Jira not done:** either Jira is stale (say so and suggest updating the issue) or the work is partial (e.g. behind a feature flag). Read the pull request to tell which.
   - **Keys not in the Jira data:** mention them under data notes; don't guess what they are.
   - **Changes without a key:** usually chores; mention them only if they matter to the reader.
4. **Decide the status of each workstream** with [references/status-rubric.md](references/status-rubric.md): on track, at risk or off track, always with the reason and the evidence. Status follows the rubric, not the mood; a blocker on the critical path to a committed date makes it at risk at least. When a blocker or dependency drives the status, name it **in that row** with its owner and date ("SMS blocked on provider contract, KST-121; Pieter, 14 Dec"), because many readers only skim the table.
5. **Write the headline first:** at most three sentences, with the overall status, the most important change and the main ask. It goes directly under the title, before the status line, tables or anything else, because many readers stop after it. The ask counts toward the three sentences. Name what was delivered as well as what's at risk; a headline that only lists problems hides progress readers need to hear. If you can't write it in three sentences, you don't understand the update yet; go back to the facts.

   > Example (another product): **At risk.** Card payments went live for 10% of shoppers this sprint, but the 50% rollout on 13 March depends on the Apple Pay merchant ID from finance. **Ask:** Sam, can finance send it by Friday?
6. **Fill the template** for the audience: [assets/update-template.md](assets/update-template.md) for team and stakeholder updates, [assets/exec-update-template.md](assets/exec-update-template.md) for leadership and execs. Write outcomes, not activity ("customers can now pick a new slot", not "worked on slot picker"). Link Jira keys and Confluence pages as evidence.
7. **Run the quality bar** below, fix what fails, and list open questions or `[TBD]`s at the end.
8. **Offer the next step:**
   - A Confluence-ready page or a chat-length version.
   - Updating any stale Jira issues found in step 3. Only after the user confirms; never edit Jira on your own.

## Output

Markdown that pastes cleanly into Confluence or an email. Deliver the update itself first, starting with its title; put any notes for the author (checks before sending, data issues) after it, never before. Include the period, the date the data was read, and the sources used. For a chat channel, also give a version of five lines at most. For a slide, hand off to the slides skill.

## Quality bar

- The headline is the first thing under the title, at most three sentences, and states the overall status, the key change and the ask, without the reader having to read on.
- Every status has a reason, and every reason has evidence: a Jira key, a pull request, a Confluence page or a metric with its source and date.
- Numbers come from the inputs or the script; nothing is estimated silently. Unknowns are `[TBD]`.
- Risks name an owner, a date and what happens if it isn't resolved. Asks name who must do what by when.
- Decisions made since the last update are listed, with where they were made.
- Bad news is visible, not buried: blockers and slipped dates appear above the fold.
- Length fits the altitude. **Exec updates:** the main part is the status line plus at most five one-line bullets (about 120 words); anything more goes into the appendix, even if it's good. Use at most two Jira keys in the main part, as evidence; no ticket lists for execs.
- Reconciliation issues that change the picture are mentioned (e.g. "fix merged, Jira not yet updated").

## Anti-patterns

- **Activity reports:** lists of tickets touched instead of outcomes and implications.
- **Watermelon status:** green on the outside, red inside. If a dependency or blocker threatens a committed date, it isn't green.
- **Burying the ask:** the request for help appears in the last paragraph or not at all.
- **Stale numbers:** metrics without a date, or last month's values presented as current.
- **Ticket soup:** dozens of keys without telling the reader what they mean.
- **Surprises:** a risk that appears for the first time when it's already an issue. Flag it early, as a risk.

## Hand-offs

- `red-team-review`: stress-test an important update before it goes to execs.
- `board-and-exec-comms`: when the reader is the board or investors.
- `post-launch-review`: once the work has shipped and the question is whether it worked.
- `product-context`: when the update revealed changed goals, stakeholders or metrics.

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
