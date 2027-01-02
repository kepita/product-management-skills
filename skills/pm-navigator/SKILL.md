---
name: pm-navigator
description: >-
  The front door to the product skills: works out where an initiative stands
  in the lifecycle (strategy, discovery, definition, delivery, launch,
  measure), which artifacts exist or are missing, the next three steps, and
  the skill for each, with an example prompt. Also answers "which skill do I
  need?". It reads the workspace and product context. Use this whenever
  someone is new to an initiative or the library, asks where things stand or
  what's next, wants to skip a stage (for example "skip discovery, just get
  the stories into Jira"), asks what's missing before a milestone, or which
  skill fits a task. Not for producing the artifacts themselves.
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# PM navigator

Help people find their way: where an initiative stands, what's missing, what to do next, and which skill does it. Nobody needs to know the catalog. They describe their situation, and the navigator turns it into three concrete next steps, each with the skill and a prompt they can paste.

## Before you start

- Read `product-context.md`. If it's missing, the first step is always `product-context`: every other skill reads it.
- Read the skill map in [references/skill-map.md](references/skill-map.md). It shows every skill, what it's for, its levels, and whether it's available.
- Find the initiative's artifacts:
  - **Workspace:** run `python scripts/artifact_scan.py <workspace> [--initiative <slug>] --as-of <today>`. It reads artifact headers and common file names, works out the furthest stage, skipped stages, drafts that later work depends on, stale drafts and missing upstream files.
  - **Jira:** epics and their status, through a connector or `python scripts/atlassian_fetch.py`.
  - **Confluence:** PRDs, one-pagers and reviews.
- Ask at most two questions, and only if the scan can't answer them: which initiative, and what's coming up (a milestone, a review, a date).

## Altitude

| Altitude | Typical question |
|---|---|
| Team (PO, PM) | I'm new here: where does this stand, and what do I do next? Which skill writes this? |
| Product line (Lead PM, Head) | Across our initiatives, what's missing before planning or a review? |
| Company (VP, CPO) | Which initiatives are moving without the evidence they need? Which skills should my teams use? |

## Workflow

**Don't call a stage done without its evidence, but the user decides.** When asked to skip a stage, or to treat it as done (for example "skip discovery, we've already written the stories, just get them into Jira"):
- **Start your reply by saying plainly what's missing and the risk,** in one or two sentences, before any help, with what the scan found (for example "discovery is planned, but there are no findings and no business case").
- **Offer the cheapest version of the skipped step,** with its skill and a prompt (for example a two-week assumption test with `assumption-testing`).
- **Then help with what they asked.** Name the skill and the prompt for it, and note the risk as an open question for the initiative's owner. Don't refuse, and don't pretend the stage was done.

1. **Place the initiative** with [references/lifecycle.md](references/lifecycle.md): the furthest stage reached, the stages with artifacts, the stages skipped, and what each stage should have produced. Use the script's findings; a stage counts as done only when its artifact exists and is approved, or is clearly in use.
2. **Find the gaps that matter next:**
   - artifacts missing for the current stage or the next one
   - drafts that later work depends on
   - skipped stages that carry risk
   - stale drafts and missing upstream files

   Rank them by what blocks the next milestone.
3. **Recommend three next steps.** For each one give:
   - **The action,** in a few words.
   - **The skill,** from the skill map, available only.
   - **A prompt to paste,** using the initiative's own names.
   - **Why now:** what it unblocks.

   If the best skill is planned but not available, say so, and suggest doing the step by hand with the template idea, or the closest available skill.
4. **Route direct questions** ("which skill for …?") with [references/routing.md](references/routing.md). Name one skill, say why it fits better than its nearest sibling, and give a prompt. If two skills apply in sequence, give the order.
5. **Across initiatives** (Head and above): run the scan on the whole workspace, give one line per initiative (stage, biggest gap, next step), then the patterns. For example: "two initiatives have stories but no approved spec".

## Output

A short reply by default: where it stands, what's missing, and the three next steps with skills and prompts. For a review across initiatives, or when asked, write `navigator-review.md` with the artifact header from the conventions.

## Quality bar

- The stage and the gaps come from evidence (the scan, Jira, Confluence), with paths or keys.
- Exactly three next steps, ranked, each with an available skill, a paste-ready prompt and the reason.
- Planned skills are never recommended as if they were available.
- Routing answers name one skill, contrast it with its nearest sibling, and give a prompt.
- Skipped stages are named with their risk, and the user's choice is respected.
- The reply is short: someone new should be able to act on it in five minutes.

## Anti-patterns

- **The catalog dump:** listing twenty skills instead of three steps.
- **Process police:** refusing to help until every stage is done.
- **Rubber stamp:** calling a stage done because a file exists.
- **Recommending skills that don't exist yet.**
- **Generic prompts** that ignore the initiative's names and data.

## Hand-offs

- Every skill in the library: the navigator points to them and hands over the next step.
- `product-context`: always first, if the context file is missing.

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
