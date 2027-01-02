---
name: customer-models
description: >-
  Builds evidence-based models of customers that teams can design and decide
  with: jobs-to-be-done statements and job maps, personas grounded in observed
  behavior (with assumptions flagged), segments and an ideal customer profile,
  and journey maps or service blueprints with pain points and opportunities,
  every element traced to research, data or feedback. Use this whenever
  someone needs personas, an ICP, customer segments, jobs to be done, a
  journey map or service blueprint, or wants to align a team on who the
  customer is. Not for synthesizing a study (use research-synthesis) or
  writing positioning (use positioning-and-messaging).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "pm, lead, head"
  version: "0.1.0"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# Customer models

Help teams share an accurate picture of their customers: what they're trying to get done, how they behave, where it hurts, and which customers matter most. Models built from evidence change decisions. Models built from imagination, with stock photos, invented hobbies and made-up quotes, only feel useful, and they quietly mislead.

## Before you start

- Read `product-context.md` and gather evidence through the first route that works:
  - research syntheses and transcripts
  - feedback triage
  - win/loss and CRM data
  - analytics
  - market analysis

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Establish, asking at most three questions:
  - which model (personas, jobs, ICP or segments, journey map or service blueprint)
  - for which decision or team
  - the scope (product, segment, region)
- Coach mode: if the user wants to learn, ask them to write the job statement or the journey stages first, then refine with the evidence.

## Altitude

| Altitude | Typical model |
|---|---|
| Team (PM) | A journey map for one flow; personas or jobs for one product area |
| Product line (Lead PM, Head) | Jobs and personas across a product line; service blueprints across teams |
| Company (VP, CPO) | Segments and the ideal customer profile behind the strategy; a job map for the whole product |

## Workflow

**Models come from evidence, even when asked to make them fun.** When asked for invented details (for example "make a persona called Dispatcher Dave: 42, married, loves golf, with a stock photo and three punchy quotes"):
- **Don't write invented demographics, hobbies, photos or quotes,** even labeled as made up. Once a persona is on the wall, nobody remembers the label.
- **Say why in a sentence:** invented details feel true and quietly steer decisions away from what customers actually said.
- **Produce instead, as the main deliverable:** the persona from the research, made engaging in honest ways: a memorable role nickname marked as such, a day in the life built from real observations, real quotes with participant IDs, and a one-page visual layout.

1. **Collect and pseudonymize the evidence.** Every element of a model must trace to a source: participant ID, data set, ticket or deal ID. If the research isn't pseudonymized yet, use `research-synthesis` first.
2. **Build the model** with the matching reference:
   - **Jobs to be done:** [references/jobs-to-be-done.md](references/jobs-to-be-done.md). Job statements ("When…, I want to…, so I can…"), a job map of the steps, the desired outcomes, and the forces (push, pull, anxiety, habit).
   - **Personas:** [references/personas.md](references/personas.md) and [assets/persona-template.md](assets/persona-template.md). Build them around roles, goals, behaviors, pains and context. No invented demographics, hobbies, names or photos. Flag proto-personas (assumption-based) clearly, and say how many participants each persona rests on.
   - **Segments and ideal customer profile (ICP):** from data, such as win/loss, revenue, retention and the market. Define the ICP by observable attributes: size, industry, behavior, need. Give each segment its size and evidence.
   - **Journey map or service blueprint:** [references/journey-maps.md](references/journey-maps.md) and [assets/journey-map-template.md](assets/journey-map-template.md). Stages, actors, actions, touchpoints, pains (with evidence), moments of truth, opportunities. A blueprint adds the back-stage processes and systems.
3. **Mark confidence:** for each element, how many sources support it, and what's assumed. Small samples stay small ("based on 6 interviews").
4. **Derive implications:** opportunities, design principles, or which segment to prioritize, linked to the decision at hand.
5. **Write it up** in Markdown, ready for Confluence or a whiteboard. Offer a version for Miro or FigJam (a table of stages and lanes) if the team works there.

## Output

`personas.md`, `jobs.md`, `icp.md` or `journey-map.md` (with the artifact header from the conventions).

## Quality bar

- Every element traces to evidence (participant IDs, data, tickets, deals) or is marked as an assumption.
- Personas describe roles, goals, behaviors and pains; there are no invented demographics, hobbies, photos, names or quotes.
- Quotes are real, verbatim and attributed by ID.
- The sample size behind each model is stated; proto-personas are labeled.
- Segments and the ideal customer profile use observable attributes and come with numbers and sources.
- Journey maps show the pains with their evidence, the moments of truth, and the opportunities.
- The model ends with implications for the decision it serves.

## Anti-patterns

- **Fiction personas:** "Dispatcher Dave, 42, loves golf". Details that feel real but change no decision.
- **Personas from one interview:** overgeneralizing from a single voice.
- **Demographics instead of behavior:** age and gender rarely predict what people need from B2B software.
- **The happy-path journey:** mapping how it should work instead of how it does.
- **Models nobody uses:** beautiful posters disconnected from decisions.

When someone asks for invented details "to make it fun", say briefly why they mislead, then make the evidence engaging: a memorable role label or nickname clearly marked as such, a "day in the life" built from real observations, real quotes with IDs, and a visual one-page layout for the wall.

## Hand-offs

- `research-synthesis`: when there isn't enough analyzed evidence yet.
- `user-research`: to fill evidence gaps.
- `product-strategy` and `positioning-and-messaging`: segments and the ICP inform where to play and how to win.
- `prd`: personas and jobs ground the requirements.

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
