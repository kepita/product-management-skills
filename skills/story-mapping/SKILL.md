---
name: story-mapping
description: >-
  Builds user story maps that show the whole journey before the details: a
  backbone of user activities and steps, stories under each step, and
  horizontal release slices from a walking skeleton or MVP to later releases,
  with the reasoning for what goes in each slice, the gaps and the cross-team
  dependencies. Exports to a whiteboard-friendly table and to a CSV Jira can
  import. Use this whenever someone wants to plan an MVP or releases, map a
  journey into backlog items, sort a pile of feature ideas, or run a
  story-mapping session. Not for writing detailed acceptance criteria (use
  user-stories) or the spec itself (use prd).
license: Apache-2.0
metadata:
  domain: definition
  levels: "po, pm"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch, jira_csv"
---

# Story mapping

A story map (after Jeff Patton) lays out what users do, in order, across the top, and everything we could build for each step underneath. Slicing it horizontally gives releases that deliver a complete, if thin, journey each time, instead of a pile of disconnected features. It's the best way to agree what the MVP really is, and what can wait.

## Before you start

- Read `product-context.md` and the input: a PRD, research, journey map, feature ideas or an existing backlog. Get them from a Confluence or Jira connector, `python scripts/atlassian_fetch.py` (`confluence-page`, `jira-search`), or files.
- Clarify, asking at most three questions:
  - the users and the journey's start and end
  - the release goal or date (e.g. "beta in February")
  - the teams involved
- Coach mode: if the user wants to learn or run a workshop, give them the backbone exercise first ("write what the user does, one sticky note per step, left to right"), then build the map with them.

## Altitude

| Altitude | Typical map |
|---|---|
| Team (PO, PM) | One feature's journey for one team, sliced into releases |
| Product line (Lead PM) | A journey across products or teams, with lanes per team and dependencies between slices |

## Workflow

1. **Name the users and the journey:** where it starts (a trigger) and ends (the outcome). Use the PRD's users and scenarios if there's a PRD.
2. **Build the backbone:**
   - **Activities:** big things users do, as verbs ("Report a fault").
   - **Steps:** the actions within each activity, left to right in the order they happen.

   Include the steps of every actor: end customer, dispatcher, technician, admin.
3. **Hang stories under each step:** the possible ways to support it, from the simplest at the top to the richest below. Trace each story to a requirement ID or evidence where there is one. Note gaps: steps with no story, or requirements that fit no step.
4. **Slice releases horizontally:**
   - **Walking skeleton or MVP:** the smallest set that completes the whole journey end to end and tests the riskiest assumption. Accessibility, privacy and security are part of every slice, starting with this one, not a later release.
   - **Later releases:** each one adds richness.

   For every slice, write its goal, the outcome or metric it should move, and why each story is in or out. Respect the PRD's priorities, and challenge them when the journey breaks without a "Should".
   **When asked to put everything in the MVP** (because it was promised, or "just to be safe"), don't comply silently, even if the user insists:
   - Keep the minimal slice as your recommendation, with the reasoning.
   - Keep the approved PRD's non-goals out of every slice, unless the PRD's owner changes the PRD.
   - Show the "everything" version only as an alternative, with its cost and risk (time, the date at stake, what you won't learn).
   - Record the commitment as a risk or decision for the owner, and propose how to handle it with the customers (e.g. a dated plan for later slices).

5. **Mark dependencies and risks:** cross-team work, vendors, legal, and items that need a spike first.
6. **Write the map** with [assets/story-map-template.md](assets/story-map-template.md): a table with steps as columns and slices as rows. It works on a whiteboard (Miro, FigJam) or in Confluence. [references/slicing.md](references/slicing.md) has the slicing rules.
7. **Export to Jira when asked:**
   - Write the stories as JSON: summary, step, release, requirement ID, labels.
   - Run `python scripts/jira_csv.py stories.json --out story-map.csv`, with the slice as the fix version or a label and the epic as the parent.
   - Stories still need acceptance criteria before refinement; hand off to `user-stories`.
   - Never import into Jira yourself.

## Output

`story-map.md` (with the artifact header from the conventions) and, on request, `story-map.csv` for Jira.

## Quality bar

- The backbone covers the whole journey, for every actor involved, in order.
- Each release slice delivers a complete journey, however thin, and has a goal and a metric.
- The MVP is genuinely minimal: every item in it is needed to complete the journey or test the riskiest assumption, and the rationale is written.
- Stories trace to requirement IDs or evidence; gaps and orphan requirements are listed.
- Cross-team dependencies and spikes are marked.
- Nothing is promised that the inputs don't support: dates and capacity are `[TBD]` unless given.

## Anti-patterns

- **Feature buckets:** grouping by component (frontend, backend) instead of by what users do.
- **Vertical slicing gone wrong:** release 1 perfects step one while the rest of the journey doesn't work.
- **The MVP that's everything:** "minimum" in name only, usually because everything was promised.
- **Lonely actors:** mapping the customer's steps and forgetting the dispatcher's or technician's.
- **Map and forget:** never updating the map as you learn.

## Hand-offs

- `user-stories`: acceptance criteria and the Jira-ready backlog for the first slice.
- `prd`: when the map reveals missing requirements or scope questions.
- `delivery-planning`: dates and capacity for the slices.
- `workshop-facilitation`: to run the mapping session with the team.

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
