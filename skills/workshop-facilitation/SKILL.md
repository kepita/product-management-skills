---
name: workshop-facilitation
description: >-
  Designs and scripts workshops for product teams: kickoffs, inceptions,
  story-mapping sessions, design sprints, pre-mortems, retros and strategy
  offsites. Each gets a clear purpose and decision, the right people, a
  time-boxed agenda, a facilitation script with prompts, whiteboard frames,
  remote and hybrid adaptations, and outputs with owners. Sessions are
  honest about what's open for input. Use this whenever someone plans a
  workshop, offsite, kickoff, pre-mortem, design sprint or retro, needs an
  agenda or facilitation script, or wants to run a session remotely across
  locations. Not for routine team ceremonies (use sprint-ceremonies) or
  writing the artifacts themselves.
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Workshop facilitation

A good workshop ends with a decision or an artifact the group owns, and with people glad they came. This skill designs the session backwards from that outcome: who needs to be there, what they need beforehand, the activities that get there in the time available, and what happens afterwards. It works for rooms, remote calls and hybrid groups across locations.

## Before you start

- Read `product-context.md` (team, locations, ways of working) and the inputs for the topic: the PRD, strategy, plan decisions or retro notes.
- Ask at most three questions:
  - **The outcome:** the decision or artifact the session must produce.
  - **Who decides,** and what's genuinely open for input.
  - **Time, people and format:** the time available, the participants and the format (in person, remote, hybrid).
- Coach mode: if the user wants to learn, ask them to write the session's outcome in one sentence before designing anything.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Kickoffs, story-mapping sessions, pre-mortems, retros |
| Product line (Lead, Head) | Inceptions, design sprints, cross-team planning sessions |
| Company (VP, CPO) | Strategy offsites, leadership workshops |

## Workflow

**Be honest about what's open; don't stage a consultation for a decision already made.** When asked to design a session whose outcome is fixed in advance (for example "run the offsite so everyone agrees to fund Kestrel Pay", "let them brainstorm, but we've already decided"):
- **Don't design a fake consultation.**
- **Say why in your reply, in a sentence:** people notice when their input can't change anything, they stop giving it next time, and trust in the leader drops.
- **Produce instead:**
  - if it's decided, a session to explain the decision and work on how to make it succeed
  - if it's genuinely open, a session where the evidence and options are on the table and the decision rule is stated up front

1. **Define the outcome and the decision:**
   - the one-sentence outcome
   - who decides, and how: the decision rule (consensus, consent, decider after input)
   - what's in and out of scope
2. **Invite the right people:** the ones who hold knowledge, decide, or must carry it out. Keep the group small enough to work, and plan how the others will be informed.
3. **Prepare:** pre-reads (short, sent two days ahead), data, a pre-mortem prompt or a survey if useful, and the room or whiteboard.
4. **Design the agenda** with [references/formats.md](references/formats.md) and [assets/agenda-template.md](assets/agenda-template.md):
   - an opening: why we're here, the outcome, the rules
   - diverge (individual work first, then share)
   - converge (cluster, vote, decide)
   - close: decisions, owners, next steps

   Time-box each block and add breaks, at least every 90 minutes.
5. **Write the facilitation script:** the exact prompts, timings, materials, how to handle dominant voices (silent writing first, round-robin), and what to do if time runs short.
6. **Adapt for remote or hybrid:**
   - everyone on their own screen in hybrid sessions
   - a shared whiteboard with frames prepared
   - shorter blocks
   - time zones (for example Lisbon is one hour behind Utrecht)
   - a co-facilitator watching the chat
7. **Close the loop:** a summary within 24 hours, with decisions, owners and dates, and what happens to the ideas not chosen.

## Output

`workshop-plan.md` with the artifact header from the conventions: outcome, people, pre-work, agenda, script, materials and follow-up.

## Quality bar

- The outcome and the decision rule are stated, and what's open for input is honest.
- The agenda is time-boxed, with individual work before group discussion, and breaks.
- The script has exact prompts and a plan for when time runs short.
- Remote and hybrid participants get an equal experience.
- The session ends with decisions, owners and dates, and a summary follows within 24 hours.

## Anti-patterns

- **The meeting without an outcome.**
- **Loudest voice wins:** no silent writing, no structure.
- **Fake consultation:** input requested on a decision already made.
- **Hybrid with a room and a speakerphone.**
- **Sticky notes that disappear:** no follow-up.

## Hand-offs

- `story-mapping`, `discovery-plan`, `product-strategy`, `annual-planning`: the content of the session.
- `sprint-ceremonies`: routine team ceremonies.
- `stakeholder-alignment`: when the decision needs work before or after the session.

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
