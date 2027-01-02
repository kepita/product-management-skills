---
name: prd
description: >-
  Writes and critiques product specs at the right fidelity: a one-pager, a full
  PRD, a Shape Up pitch or an Amazon-style PR/FAQ, covering the problem and
  evidence, goals and non-goals, measurable success metrics, users,
  prioritized requirements, edge cases, non-functional needs (privacy,
  accessibility, performance), rollout, risks and open questions with owners.
  Reads current behavior from the code on GitHub. Use this whenever someone
  needs a PRD, spec, requirements doc, one-pager, pitch or PR/FAQ, or asks
  "what exactly are we building?" or wants a spec reviewed. Not for splitting
  work into stories (use user-stories or story-mapping) or for the business
  case (use business-case).
license: Apache-2.0
metadata:
  domain: definition
  levels: "po, pm, lead"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# PRD

Write the shortest document that lets a team build the right thing and know when it's done. A good spec explains why before what, says clearly what's out of scope, defines success in numbers, and is honest about what's still unknown. It doesn't pretend to have approvals, estimates or evidence it doesn't have.

## Before you start

- Read `product-context.md`, plus what the spec builds on (research synthesis, discovery plan, business case, strategy, related Jira epics). Use a Confluence or Jira connector, `python scripts/atlassian_fetch.py` (`confluence-page`, `jira-search`), or files.
- **Read the current behavior from the code** when the feature changes something that exists: `gh` for the repository (`gh api repos/OWNER/REPO/contents/PATH`, or `gh repo clone` and read), or the files given. Cite file paths. Assumptions about current behavior are a classic source of wrong specs.
- Choose the format, and ask at most three questions:
  - **One-pager:** early alignment. Under 500 words, so people read it before the meeting.
  - **Full PRD:** a build that several people depend on.
  - **Shape Up pitch:** fixed appetite, variable scope.
  - **PR/FAQ:** a new product or big bet, working backwards from the customer.

  See [references/formats.md](references/formats.md).
- Coach mode: if the user wants to learn, ask them for the problem statement and the non-goals first, then review them.

## Altitude

| Altitude | Typical spec |
|---|---|
| Team (PO, PM) | One feature or epic: a one-pager or PRD with requirements the team can build from |
| Product line (Lead PM) | An initiative across teams: a PRD with cross-team dependencies, or a PR/FAQ for a new bet |

## Workflow

1. **Problem and evidence first.** Who has the problem, how often, how bad, and how we know (participant IDs, data, tickets). If the evidence is thin, say so, and suggest discovery.
2. **Goals and non-goals.** Two or three goals, and at least two non-goals that exclude something tempting.
3. **Success metrics:** a table with metric, baseline, target and date. Unknown baselines are `[TBD: how we'll measure it]`; never invent a baseline. Hand detail to `goals-and-metrics`.
4. **Users and scenarios:** the people involved and the main situations, linked to evidence.
5. **Current behavior:** what the product does today, from the code or docs, with file paths. This shows what really changes.
6. **Requirements:** a table with ID (R1, R2…), requirement, priority (Must, Should or Could) and notes. Write requirements as observable behavior, not implementation. Cover:
   - the edge cases, errors and empty states
   - permissions
   - what happens when something is skipped or fails
7. **Non-functional requirements** with [references/nfr-checklist.md](references/nfr-checklist.md):
   - privacy and GDPR (new personal data, retention, DPIA screening)
   - accessibility (WCAG 2.2 AA, the European Accessibility Act for consumer-facing flows)
   - performance, security, availability, localization and observability
8. **Rollout, risks and dependencies:**
   - **Rollout:** feature flag, beta customers, migration.
   - **Dependencies:** other teams, vendors, legal.
   - **Risks:** each with a mitigation.
9. **Open questions:** a table of question, owner and due date.

   Never state approvals, estimates or sign-offs that the inputs don't show ("legal approved", "2 sprints"). Record them as open questions or `[TBD]`.
10. **Check it:** run `python scripts/prd_check.py prd.md --format <prd|one-pager|pitch|prfaq>`. Fix the missing sections and the issues it reports: metrics without baselines or targets, requirements without IDs or priorities, questions without owners, and a one-pager that's too long.
11. **Critique mode** (reviewing an existing spec): run the check and [references/critique-checklist.md](references/critique-checklist.md). Quote the weak lines and propose concrete fixes, most important first.

## Output

`prd.md` (or `one-pager.md`, `pitch.md`, `prfaq.md`) using the matching template in `assets/`, starting with the artifact header from the conventions (`artifact: prd`, `status`, `owner`, `version`, `updated`, `upstream`). Markdown that pastes into Confluence. Offer to hand off to `user-stories` or `story-mapping`.

## Quality bar

- Problem and evidence come before the solution, with sources cited.
- At least two non-goals.
- Success metrics have a baseline (or `[TBD]` with how to measure it), a numeric target and a date.
- Current behavior is checked in the code or docs and cited, when the feature changes something that exists.
- Requirements have IDs and priorities, and describe behavior, including edge cases and failures.
- Non-functional needs cover privacy and accessibility for anything customer-facing.
- Open questions have owners and dates. No invented approvals, estimates or evidence.
- `prd_check.py` reports no missing sections for the format.

## Anti-patterns

- **Solution in search of a problem:** a feature list with no "why".
- **Everything is a Must.**
- **The novel:** twenty pages nobody reads. Use the one-pager when that's enough.
- **Spec by assumption:** describing current behavior from memory instead of from the code.
- **Fake certainty:** "legal approved", "two sprints", "customers want it" without a source.
- **No non-goals:** scope creeps in because nothing says no.

## Hand-offs

- `story-mapping` and `user-stories`: to slice the requirements into backlog items.
- `red-team-review`: a multi-perspective review before sign-off.
- `goals-and-metrics` and `tracking-plan`: to define and instrument the success metrics.
- `discovery-plan`: when the evidence for the problem is thin.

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
