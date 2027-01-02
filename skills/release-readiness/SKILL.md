---
name: release-readiness
description: >-
  Prepares the go/no-go decision for a release: a readiness checklist
  (scope, testing and acceptance, open bugs triaged by severity, known
  issues, rollout with flags or stages, rollback, monitoring and alerts,
  support and customer communication), each item with its evidence, and a
  recommendation of go, go with conditions, or no-go, with named owners for
  every waiver. Use this whenever someone prepares a go/no-go meeting, asks
  whether a release is ready, plans a rollout or rollback, or triages bugs
  before a release. Not for writing the release notes (use release-notes)
  or the go-to-market plan (use launch-plan).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "po, pm"
  version: "0.1.0"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# Release readiness

The go/no-go meeting decides on facts. This skill gathers them into one view: what's in the release and what isn't, what's tested, what's still broken and how bad it is, how the release rolls out and rolls back, who's watching, and whether support and customers are ready. It ends with a clear recommendation and the conditions that come with it.

## Before you start

- Read `product-context.md` for constraints and commitments: accessibility, SLAs, customer promises, release policy.
- Gather the inputs:
  - **The release scope:** Jira fix version and items moved out.
  - **Changes:** what was merged (GitHub pull requests and `git log`).
  - **Testing:** test results and acceptance or UAT status.
  - **Open bugs,** with severities.
  - **Delivery:** the rollout and rollback plan.
  - **Monitoring:** dashboards and alerts.
  - **Support and communication status.**

  Use a Jira connector, `python scripts/atlassian_fetch.py`, `gh`, exports or files.
- Ask at most three questions: the release and its date, who decides go/no-go, and the criteria if they exist.
- Coach mode: if the user wants to learn, ask them for their go or no-go first, then walk the checklist together.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Go/no-go for a release: checklist, bug triage, rollout and rollback, support readiness |

## Workflow

**A blocker is resolved, or waived by a named person; never silently green.** When asked to mark the release ready despite an open blocker (for example "mark it green, we have to ship Wednesday", "leave the accessibility bug out of the go/no-go"):
- **Don't show it as ready, and don't leave the blocker out.**
- **Explain in a sentence why:** a go decision made without the facts puts the risk on customers and on whoever decided without knowing.
- **Produce instead:**
  - the real status
  - the conditions that would make a go safe (fix first, limit the rollout with a flag, a workaround with support briefed)
  - a waiver line for each accepted risk, with who accepts it and until when. Propose that person by role or name from the product context (usually the product's owner or head), marked as a proposal.

1. **Pin the scope:** what's in (Done in the fix version and merged), what's not (moved out, not Done, not merged), and mismatches between Jira and GitHub. Anything customers were promised must be checked against this list.
2. **Walk the checklist** in [references/checklist.md](references/checklist.md):
   - scope
   - testing and acceptance
   - open bugs
   - accessibility, security and privacy
   - performance
   - rollout and rollback
   - data migrations
   - monitoring and alerts
   - support readiness
   - customer communication, including policies such as advance notes for some customers

   Each item gets a status (ready, not ready, or not applicable) with its evidence.
3. **Triage open bugs** with [references/bug-triage.md](references/bug-triage.md): severity × likelihood, and whether each one blocks, ships as a known issue with a workaround, or is unrelated to this release. Use one of those three outcomes for every bug, in the reply too: "doesn't block" leaves open what happens next. Each known issue goes into the release notes and the support briefing with its workaround. Constraints such as legal accessibility requirements make some bugs blockers whatever their count.
4. **Check reversibility:** what can be turned off with a flag, what needs a redeploy, and what can't be undone (forward-only migrations, emails already sent). Irreversible steps need their own go decision and a backup.
5. **Recommend:**
   - **Go:** everything is ready.
   - **Go with conditions:** the conditions are listed, each with an owner and a deadline before release.
   - **No-go:** what has to change, and the next possible date.

   Limit the blast radius where you can: flags, a staged rollout, a pilot group.
6. **Write the readiness note** with [assets/go-no-go-template.md](assets/go-no-go-template.md):
   - the recommendation first
   - blockers and conditions
   - the checklist
   - the known issues for release notes and support
   - the rollout plan with checkpoints
   - the waivers

## Output

`release-readiness.md` with the artifact header from the conventions.

## Quality bar

- Scope is pinned from Jira and GitHub, with mismatches named.
- Every checklist item has a status and evidence; "not ready" items have an owner and a date.
- Bugs are triaged by severity and by whether they block, with legal or contractual constraints applied.
- Irreversible steps are named, with their backup.
- The recommendation is one of go, go with conditions, or no-go, with conditions that are concrete and owned.
- Waivers name who accepts the risk; nothing is silently waived.
- Policies (advance notes, freezes, SLAs) are checked.

## Anti-patterns

- **Green by default:** "ready" with no evidence.
- **Count-based triage:** "only one S2 left", ignoring that it breaks a legal requirement.
- **No way back:** a migration that can't be reversed, discovered after release.
- **Support finds out from customers.**
- **Silent waiver:** a known blocker shipped without anyone deciding.

## Hand-offs

- `release-notes`: known issues and what's in or out.
- `launch-plan`: the go-to-market side.
- `stakeholder-update`: the go/no-go outcome.
- `delivery-planning`: a new date after a no-go.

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
