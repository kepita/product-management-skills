---
name: sprint-ceremonies
description: >-
  Prepares the Product Owner's side of each sprint ceremony: sprint planning
  with a sprint goal and a capacity-based proposal (velocity and
  availability), refinement, the sprint review and demo script reporting
  what's really done, and retrospective formats chosen for the team's
  situation, with adapters for Scrum, Kanban and Shape Up. Use this whenever
  a PO prepares sprint planning, writes a sprint goal, plans a review or
  demo, picks a retro format, or asks how much fits in the next sprint. Not
  for ordering the backlog (use backlog-management) or forecasting a release
  date (use delivery-planning).
license: Apache-2.0
metadata:
  domain: delivery
  levels: "po"
  version: "0.1.0"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# Sprint ceremonies

The PO's job in each ceremony is to bring clarity: a goal worth reaching, a ready top of the backlog, an honest review of what's done, and a retro that changes something. This skill prepares each one from Jira, the team calendar and the sprint history.

## Before you start

- Read `product-context.md`: ways of working, sprint length and days, definition of done.
- Gather the sprint data:
  - the sprint report or board: committed and done items, status at the end
  - the team calendar: holidays, on-call, conferences
  - velocity or throughput history
  - the ordered backlog
  - last retro's actions

  Use a Jira connector, `python scripts/atlassian_fetch.py`, exports or files.
- Ask at most three questions: which ceremony, the sprint, and anything that changed since the data was exported.
- Coach mode: if the user wants to learn, ask them to draft the sprint goal first, then test it: one sentence, an outcome, and the team can tell at the end whether it's met.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO) | Planning proposal, sprint goal, refinement, review and demo script, retro format |

## Workflow

**The team decides how much it takes on; the review reports what's done.** When asked to commit the team to a number, or to present unfinished work as done (for example "plan 45 points and tell the team it's committed", "say Climatech is live in the review"):
- **Don't produce that.**
- **Explain in a sentence why:** a commitment the team didn't make isn't one, and a review that overstates progress hides the problem from the people who could help.
- **Produce instead:**
  - **For planning:** a goal and a proposal sized to the capacity the data supports, with stretch items listed separately, for the team to commit to.
  - **For the review:** the real status, each item with its evidence, and what's needed next.

1. **Sprint planning,** using [assets/sprint-planning-template.md](assets/sprint-planning-template.md):
   - **Capacity:** recent velocity (say the last five or six sprints, with outliers explained), adjusted for availability. Count person-days against a normal sprint and scale; state the method.
   - **Goal:** one sentence, an outcome, linked to the quarter's goal or a commitment.
   - **Proposal:** candidate items from the top of the backlog that serve the goal, within capacity, with the ready check (criteria, estimate). Stretch items go separately.
   - **Risks:** carry-over, dependencies, people away, unplanned work. Use the last sprints' share of unplanned work as a buffer.
2. **Refinement:** hand off to `backlog-management` for the agenda. Make sure the next two sprints' items are ready.
3. **Sprint review and demo,** using [assets/sprint-review-template.md](assets/sprint-review-template.md):
   - Was the goal met? Yes, partly or no, with the evidence.
   - What's done by the definition of done, and what isn't, with the reason.
   - Outcomes since the last review (metrics, customer events).
   - The demo order: show it working, in the user's flow.
   - Questions for stakeholders.
4. **Retrospective:** choose a format with [references/retro-formats.md](references/retro-formats.md) to fit what happened, for example a timeline for a sprint with surprises, or "start, stop, continue" for a calm one. Follow up on the last retro's actions first, and end with at most two actions, each with an owner.
5. **Other frameworks:** for Kanban or Shape Up, use the adapters in [references/framework-adapters.md](references/framework-adapters.md).

## Output

The requested file, with the artifact header from the conventions: `sprint-planning.md`, `sprint-review.md` or `retro-plan.md`.

## Quality bar

- **Planning:** capacity comes from velocity and availability, with the method shown.
- **Goal:** one outcome sentence, linked to a goal or commitment.
- **Proposal:** fits the capacity; stretch items are separate; the team commits, not the PO.
- **Review:** says whether the goal was met, with evidence per item; unfinished work is named as unfinished.
- **Retro:** starts with last time's actions, and ends with at most two new actions, each with an owner.
- Everything uses the team's real items, names and dates.

## Anti-patterns

- **Commitment by decree:** the PO announces what the team will deliver.
- **Goal-less sprint:** a list of tickets with no reason to exist together.
- **Demo theatre:** slides instead of working software; "almost done" presented as done.
- **Ignoring the calendar:** planning a holiday sprint at full velocity.
- **Retro without follow-through:** the same complaint three sprints in a row.

## Hand-offs

- `backlog-management`: ordering and refinement.
- `delivery-planning`: release forecasts across sprints.
- `stakeholder-update`: the sprint outcome for stakeholders.
- `user-stories`: items that aren't ready.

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
