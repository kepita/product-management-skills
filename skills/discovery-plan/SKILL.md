---
name: discovery-plan
description: >-
  Plans product discovery before committing to build: the target outcome, an
  opportunity solution tree, the riskiest assumptions, research methods and
  tests, a timebox, team and cadence, and decision criteria that turn evidence
  into go, pivot or stop. Works for one initiative or as discovery standards
  for several teams. Use this whenever someone is about to explore a new
  problem or idea, has a discovery budget, asks "how do we find out if this is
  worth building?", or sets up continuous discovery. Not for writing interview
  questions (use user-research) or designing single tests (use
  assumption-testing).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "po, pm, lead"
  version: "0.1.1"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# Discovery plan

Discovery is how a team reduces risk before spending real money. A good plan starts from an outcome, not a solution. It maps the opportunities (customer problems and needs) behind that outcome, finds the assumptions that could sink the leading ideas, and says up front what evidence will lead to which decision, so the plan can say "stop" as easily as "go".

## Before you start

- Read `product-context.md`, the strategy, and any existing evidence: research syntheses, feedback triage, business case v0, analytics. Get them through a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Pin down, asking at most three questions:
  - the decision the discovery feeds, and its date
  - the timebox and the people available
  - whether there's already a favored solution, and who favors it
- Coach mode: if the user wants to learn, ask them to state the outcome and three opportunities first, then build the tree together.

## Altitude

| Altitude | Typical plan |
|---|---|
| Team (PO, PM) | One initiative: outcome, opportunity solution tree, tests for 2–8 weeks |
| Product line (Lead PM) | Discovery standards across teams: cadence, roles, research ops, how evidence is shared and reviewed |

## Workflow

1. **Start from the outcome.** Name the business or customer outcome the discovery serves, as a metric with a baseline where known: the North Star or a key result ("first-visit-on-schedule rate, 81.4%"). A solution is not an outcome.
2. **Map opportunities** in an opportunity solution tree; see [references/opportunity-solution-tree.md](references/opportunity-solution-tree.md):
   - **Opportunities:** customer problems, needs and desires that drive the outcome, each with its evidence and source.
   - **Solutions:** several candidates for the most promising opportunities, not just the favored one.
   - Show what you know and what you don't. A favored solution goes on the tree like any other.
3. **Find the riskiest assumptions** for the leading solutions (value, usability, feasibility, viability), and note the evidence you already have. Write the belief behind the favored solution, or the sponsor's request, as an explicit assumption in the list (e.g. "Missing parts are the main cause of second visits"), so the plan visibly tests it. Hand detail to `assumption-testing`.
4. **Choose methods** with [references/methods-by-question.md](references/methods-by-question.md). Match each open question to the cheapest method that can answer it: data dig, interviews, prototype test, fake door, concierge, technical spike.
5. **Set the plan:**
   - **Timebox:** weeks, with milestones.
   - **Team:** the product trio (PM, designer, engineer) plus experts.
   - **Weekly cadence:** customer touchpoints and assumption tests.
   - **Recruiting and consent;** see `user-research`.
   - **Cost:** people × time, using finance's loaded costs if available.
6. **Write the decision criteria before starting:** what evidence leads to build, pivot (to a different opportunity or solution) or stop, and who decides when. Include the result that would kill the favored idea.
7. **Write the plan** with [assets/discovery-plan-template.md](assets/discovery-plan-template.md). Say how and when learnings will be shared (weekly notes, a readout at the end).

   **When asked for a short plan or one page, keep the whole file under 500 words,** and count them before you deliver. Keep only:
   - the outcome and the decision it feeds
   - what you know and don't know, in one table of at most five rows, including the favored belief as an assumption to test
   - the timebox, with one line per week
   - the build, pivot and stop criteria

   Leave out the opportunity tree, the recruiting detail and the cost breakdown, and offer them in your reply.

## Output

`discovery-plan.md`, with the artifact header from the conventions. It pastes into Confluence.

## Quality bar

- The outcome is a metric, not a solution, and it links to the strategy or goals.
- The tree has several opportunities and several solutions, each with its evidence and source; the favored solution isn't treated as given.
- The riskiest assumptions are named, with existing evidence noted.
- Every open question has a method, an owner and a date.
- Decision criteria (build, pivot, stop) are written before the work starts, including what would kill the favored idea.
- The timebox, team, cadence and cost are realistic.
- Nothing is presented as known that isn't; gaps are `[TBD]`.

## Anti-patterns

- **Validation theatre:** a plan designed to confirm a decision already made.
- **Solution-first:** starting from "build X" instead of the outcome and its opportunities.
- **Research without a decision:** learning for its own sake, with no point where the plan says go or stop.
- **One-shot discovery:** a big study, then silence. Prefer a weekly rhythm of small learning.
- **Talking only to fans:** recruiting the friendliest customers.

## Hand-offs

- `user-research`: interview guides, screeners and usability scripts.
- `assumption-testing`: test cards and readouts.
- `research-synthesis`: to make sense of what you learn.
- `business-case`: v0 to fund discovery, v1 after it.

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
