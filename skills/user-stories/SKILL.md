---
name: user-stories
description: >-
  Writes build-ready user stories: INVEST stories with Given/When/Then
  acceptance criteria covering edge cases and failures, splitting of big
  stories (SPIDR and workflow patterns), definition-of-ready checks of
  existing Jira issues, and a validated CSV that Jira can import. Use this
  whenever someone needs stories or acceptance criteria, prepares refinement
  or sprint planning, wants a story split or tickets cleaned up, or asks to
  turn a PRD or requirements into a backlog. Not for the overall journey and
  release slices (use story-mapping), the spec (use prd) or backlog ordering
  and health (use backlog-management).
license: Apache-2.0
metadata:
  domain: definition
  levels: "po, pm"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch, jira_csv"
---

# User stories

Turn requirements into backlog items a team can estimate, build and test without a meeting to decode them. A good story names who benefits and why, is small enough for a sprint, and has acceptance criteria precise enough that the team and the tester agree on "done". The estimate belongs to the team. Never fudge it, and never make criteria vague so they're easier to pass.

## Before you start

- Read `product-context.md`: the Jira project key, method (Scrum, Kanban), definition of ready and done, story-point scale.
- Read the source: the PRD (requirement IDs), the story map, the research or the existing Jira issues. Use a Jira or Confluence connector, `python scripts/atlassian_fetch.py` (`jira-search`, `confluence-page`), an export or files. For changes to existing behavior, check the code on GitHub (`gh`) so the criteria match reality.
- Ask at most three questions:
  - Which epic or parent?
  - Company-managed or team-managed Jira? This decides "Epic Link" or "Parent".
  - Which slice or sprint?
- Coach mode: if the user wants to learn, ask them to write one story and its acceptance criteria, then review against [references/invest-and-splitting.md](references/invest-and-splitting.md).

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO) | Refinement-ready stories for the next sprint or two; DoR checks of existing issues |
| Team (PM) | Stories for a whole slice or release, traced to PRD requirement IDs |

## Workflow

1. **Map requirements to stories.** Each story traces to a requirement ID (R1…) or a story-map step. Write it as "As [a specific user], I want [capability], so that [benefit]". Use spikes for unknowns and tasks for technical work, and don't disguise them as stories.
2. **Write acceptance criteria** as Given/When/Then: the happy path plus the edge cases.
   - **Edge cases** cover empty input, skipped steps, errors, limits (sizes, counts), permissions, accessibility, offline or slow connections, and concurrent changes.
   - Criteria describe observable behavior, with numbers where the PRD has them ("up to 5 photos, 10 MB each").
   - Avoid vague words ("fast", "user-friendly") unless defined.
3. **Check INVEST and size** with [references/invest-and-splitting.md](references/invest-and-splitting.md): independent, negotiable, valuable, estimable, small, testable. Split anything too big for a sprint, using the SPIDR patterns (spike, paths, interfaces, data, rules) or the workflow steps. **Name the pattern you used for each split**, in the stories and in your reply ("split by workflow steps").
4. **Leave estimates to the team.** Mark story points `[TBD]` (empty), unless the user gives the team's estimates. Never set points to make a sprint fit.

   **When asked to make criteria vague, or to set points so a sprint fits,** decline that part, even if the user insists:
   - Say in one or two sentences why: vague criteria move the risk into production, and fake points break forecasting.
   - Write testable criteria anyway, and leave the points to the team.
   - Offer a legitimate way to reach the real goal: a thinner first slice, splitting, or moving lower-priority stories out of the sprint.
5. **Check definition of ready** for existing issues: summary, user and benefit, acceptance criteria, dependencies, design link, estimate, no open questions. List what each issue lacks and propose the missing parts, including Given/When/Then criteria for each issue that has none.
6. **Export for Jira:**
   - Write the stories as JSON (format in `scripts/jira_csv.py --help`).
   - Run `python scripts/jira_csv.py stories.json --out stories.csv --preview stories.md` (add `--parent-column Parent` for team-managed projects).
   - Fix every error and review the warnings.
   - Never import into Jira or edit issues yourself; the user imports the CSV after review.
7. **Deliver** `stories.md` (readable, for refinement and Confluence) and `stories.csv` (for import), plus a short list of open questions and suggested spikes.

## Output

`stories.md` (the preview, with the artifact header from the conventions) and `stories.csv`. For DoR checks: a table of issue, what's missing, and the proposed fix.

## Quality bar

- Every story names a specific user and a benefit, and traces to a requirement ID or map step.
- Acceptance criteria are Given/When/Then, observable and testable, and cover edge cases, failures and accessibility where relevant.
- Stories are small enough for a sprint; anything bigger is split, with the pattern named.
- Story points are left to the team (`[TBD]`) unless the user provides them; nothing is fudged to fit a sprint.
- `jira_csv.py` reports no errors; warnings are fixed or explained.
- Spikes and tasks are labeled as such; open questions are listed.

## Anti-patterns

- **Tasks disguised as stories:** "As a developer, I want to refactor the API".
- **Acceptance criteria as a to-do list** instead of observable behavior.
- **Vague criteria** that can't fail ("works well", "is intuitive").
- **The mega-story:** 13 points and three weeks.
- **Estimate theatre:** setting points to make a sprint "fit".
- **Happy path only:** no errors, limits or accessibility.

## Hand-offs

- `story-mapping`: when the stories lack a journey or release slices.
- `prd`: when requirements are missing or ambiguous.
- `sprint-ceremonies` and `backlog-management`: refinement and ordering.
- `tracking-plan`: events needed to measure the stories' outcomes.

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
