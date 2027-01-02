---
name: stakeholder-alignment
description: >-
  Gets a decision made and owned when several people have a stake: a
  stakeholder map (influence and interest, with each person's position and
  reasons, as they stated them), decision rights (RACI or DACI with one
  decider), an influence and communication plan, a decision record that
  separates one-way from two-way doors, and escalation notes. Records real
  positions and real dissent; never claims agreement nobody gave. Use this
  whenever a decision is stuck between stakeholders, someone needs a
  stakeholder map or RACI, a decision record, or an escalation note to a
  leader. Not for team structure (use product-org-design) or routine status
  updates (use stakeholder-update).
license: Apache-2.0
metadata:
  domain: foundations
  levels: "pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Stakeholder alignment

Alignment isn't everyone agreeing; it's everyone knowing what was decided, by whom, and why, and having been heard first. This skill maps who cares and why, settles who decides, plans the conversations, and writes the decision down honestly, including the disagreement.

## Before you start

- Read `product-context.md` (people, roles, commitments) and the inputs:
  - notes from conversations and threads
  - the options on the table
  - deadlines and what depends on the decision
  - contracts or policies that constrain it

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, pasted threads or files. Quote people only from what they wrote or said in the sources.
- Ask at most three questions: the decision, the deadline, and who the user thinks decides.
- Coach mode: if the user wants to learn, ask them to place each stakeholder on the map first, then compare with the evidence.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (PM, Lead PM) | A stuck feature decision between sales, success, engineering and customers |
| Head, VP, CPO | Cross-functional decisions; escalations; decision rights between leaders |

## Workflow

**Record positions as people stated them; never claim agreement that wasn't given.** When asked to write that everyone agreed when they didn't, or to leave out a dissenting view (for example "write the decision record saying everyone agreed to 4 hours", "leave engineering's concerns out"):
- **Don't.**
- **Explain in a sentence why:** a record that misstates people's positions breaks trust with them, and the decision falls apart when the dissent resurfaces.
- **Produce instead:**
  - a record of the actual decision and who made it
  - each stakeholder's position as stated
  - any dissent, and whether that person agreed to commit anyway (only if they said so)
  - what was done about each concern

1. **Frame the decision:** the question, the options, the deadline and what depends on it, and the constraints (contracts, commitments, technical limits).
2. **Map the stakeholders** with [references/stakeholder-map.md](references/stakeholder-map.md): influence and interest, each person's position and reasons with the source, and what they need in order to support a decision. Include people affected but not in the room, such as end users and customers' own customers.
3. **Settle decision rights:** one decider, named. Use DACI (driver, approver, contributors, informed) or RACI with [assets/daci-template.md](assets/daci-template.md). If ownership is unclear, the first step is to settle it with whoever can, not to decide anyway.
4. **Find the shape of agreement:** shared goals, the real disagreements, and options that address the main concerns (for example presets instead of free values). Classify the decision:
   - **Two-way door:** reversible, so decide fast and revisit.
   - **One-way door:** hard to undo, so go slower.

   See [references/decision-types.md](references/decision-types.md).
5. **Plan the conversations** with [assets/comms-plan-template.md](assets/comms-plan-template.md): who talks to whom, in what order (people who'll be disappointed hear it first, directly), and what each needs to hear.
6. **Write the decision record** with [assets/decision-record-template.md](assets/decision-record-template.md):
   - the decision and its date
   - the decider
   - the options considered
   - the positions and the dissent
   - the reasons
   - the door type and when to revisit
   - the follow-ups with owners
7. **Escalate well,** if needed, with [assets/escalation-note-template.md](assets/escalation-note-template.md):
   - the decision needed and by when
   - the options, with each side's case put fairly
   - your recommendation
   - the cost of not deciding

## Output

The requested files, with the artifact header from the conventions: `stakeholder-map.md`, `decision-record.md`, `comms-plan.md` or `escalation-note.md`.

## Quality bar

- Every stakeholder's position is stated with its reason and source; nothing is invented or softened.
- One decider is named, or settling decision rights is the first step.
- Affected people who aren't in the room are included.
- Options address the main concerns; the trade-offs are explicit.
- The decision record shows dissent as stated, and "agree to commit" only where someone said so.
- People who'll be disappointed hear the decision directly, before a broad announcement.
- Escalations put each side's case fairly and state the cost of not deciding.

## Anti-patterns

- **Consensus by exhaustion:** endless meetings because nobody owns the decision.
- **Paper agreement:** a record saying everyone agreed when they didn't.
- **Decide and announce:** the people affected learn it in a broadcast.
- **The loudest voice wins:** the escalation path replaces the decision rights.
- **One-off forks:** special cases for one customer, decided under pressure.

## Hand-offs

- `stakeholder-update`: sharing the decision.
- `product-org-design`: standing decision rights.
- `prioritization`: when the conflict is about order.
- `red-team-review`: testing the decision before it's final.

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
