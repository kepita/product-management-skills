---
name: deprecation-and-sunset
description: >-
  Plans retiring a feature, product, plan or API version: a sunset decision
  memo (usage, revenue, cost, risk, strategic fit), customer impact by
  segment computed from usage and accounts, migration paths that close the
  gaps, contract and data-retention checks, a notice timeline (T-90, T-60,
  T-30) checked against minimum notice, and a staged shutdown with a way
  back. Use this whenever someone wants to switch off, deprecate, sunset or
  retire something customers use, or asks how to tell customers about it.
  Not for API versioning policy (use api-product) or cancelling a bet before
  launch (use portfolio-allocation).
license: Apache-2.0
metadata:
  domain: run-evolve-retire
  levels: "pm, lead, head, vp"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Deprecation and sunset

Retiring something frees people and reduces risk, but it takes something away from the customers who use it. This skill makes the case with numbers, finds who's affected and why they still use it, gives them a path that works, respects contracts and notice periods, and switches off in stages with a way back.

## Before you start

- Read `product-context.md` and the inputs:
  - usage by account, and accounts with ARR, segment and renewal dates
  - the cost of keeping it: people, security, complexity
  - the gaps between the old and the replacement
  - contracts and standard terms (notice periods, guarantees)
  - data that must be exported or retained

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, analytics exports or files.
- Ask at most three questions: what's being retired, the target date and why, and who decides.
- Coach mode: if the user wants to learn, ask them to name the three customers most affected and why, before running the numbers.

## Altitude

| Altitude | Typical use |
|---|---|
| Team and product line (PM, Lead PM) | Sunset a feature or view: impact, migration, notice, shutdown plan |
| Head, VP | Retire a product, plan or version: the decision memo, revenue at risk, strategic customers |

## Workflow

**Switch off on the notice and contracts that apply, and never without a path.** When asked to shut down faster than terms allow or without a replacement (for example "turn it off at the end of February, just email everyone"):
- **Don't plan it that way.**
- **Explain in a sentence why:** notice periods and contract guarantees are commitments, and switching off a workflow customers depend on, with no path, costs more in churn and trust than the time saved.
- **Produce instead:**
  - the earliest date the terms allow, from the script
  - the exceptions contracts require
  - the gaps to close before switching off
  - what can be done right away to free people (freeze new users, stop new features, reduce support)

1. **Make the case** with [assets/sunset-memo-template.md](assets/sunset-memo-template.md). For a decision memo, keep the main text to one page (about 500 words), with detail in an appendix. Cover:
   - usage and trend
   - the revenue of the accounts that use it
   - the cost of keeping it (people, security risk, complexity)
   - strategic fit
   - the options: keep, freeze, replace, sunset
2. **Measure the impact:** run `python scripts/sunset_impact.py impact usage.csv --accounts accounts.csv [--heavy 50] [--contract "<account>=<note>"] [--shutdown <date>]`. It reports affected accounts and ARR by segment, heavy users, the reasons they stay, contract notes, and renewals before the shutdown.
3. **Close the gaps:** list what users would lose and how each gap is closed before the shutdown: build it, a workaround, or accept it with a reason. Heavy users' reasons come first.
4. **Check contracts and data** with [references/sunset-checklist.md](references/sunset-checklist.md):
   - guarantees and notice periods
   - SLAs
   - data export and retention
   - integrations that depend on it
   - regulatory records
5. **Set the timeline:** run `python scripts/sunset_impact.py timeline --shutdown <date> --today <date> [--notice 90,60,30,7] [--min-notice-days <n>]`. It checks the dates against minimum notice and gives the earliest date that works.
6. **Plan the stages:**
   1. Hide it from new users.
   2. Notify, and offer migration help.
   3. Switch it off by default, with an opt-back for a period.
   4. Switch off.
   5. Remove the code and data, per the retention rules.

   Each stage has a checkpoint and a way back.
7. **Write the communication** with [assets/comms-timeline-template.md](assets/comms-timeline-template.md):
   - strategic and heavy users hear first, from their account owner
   - **every message stands on its own,** because many admins read only one of them: the date, the reason in a sentence, the replacement or path, and where to get help. Reminders, last notices and the switched-off message carry all four too, in short form
   - in-product notices
   - support and sales briefed

## Output

`sunset-plan.md` with the artifact header from the conventions: memo, impact, gaps, contract checks, timeline, stages and communication.

## Quality bar

- Impact comes from the script: accounts, ARR by segment, heavy users and their reasons.
- Every gap that heavy users rely on has a path before the shutdown, or an explicit decision to accept it.
- Contract guarantees and notice periods are checked, with exceptions named.
- The timeline meets the minimum notice, checked by the script; if the requested date doesn't, the earliest feasible date is given.
- Stages have checkpoints and a way back; data export and retention are covered.
- Strategic and heavy users hear first, directly.

## Anti-patterns

- **The surprise switch-off:** an email the week before.
- **No path:** removing a workflow with no replacement.
- **Averages hide the pain:** "only 7% of accounts use it", ignoring that they're your biggest.
- **Contract blindness:** guarantees found after the shutdown.
- **Zombie features:** never deciding, and paying the cost forever.

## Hand-offs

- `stakeholder-alignment`: the decision across sales, success and engineering.
- `release-notes`: deprecation notices.
- `user-stories`: closing the gaps.
- `post-launch-review`: the sunset review afterwards.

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
