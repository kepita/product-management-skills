---
name: product-ops
description: >-
  Designs the product team's operating rhythm: a rituals calendar with a
  purpose and written output for each meeting, meeting load measured by a
  tested script with scenarios, a template library (one per artifact),
  tracker hygiene rules, documentation and decision-log standards, and a
  weekly insights digest built from connected tools (Jira, feedback,
  analytics, releases). It never ranks individuals. Use
  this whenever a Head or VP wants to fix meeting overload, duplicated status
  reporting, inconsistent documents or a messy tracker, set up a weekly
  digest, or design how the product team runs. Not for team structure (use
  product-org-design) or one team's ceremonies (use sprint-ceremonies).
license: Apache-2.0
metadata:
  domain: run-evolve-retire
  levels: "head, vp"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Product ops

Product ops makes good product work the easy default: fewer, better meetings, one place for each kind of information, templates people actually use, and a weekly view of what changed. This skill measures how the team spends its time and where information gets lost, then designs an operating rhythm with less overhead. It serves the team; it doesn't surveil it.

## Before you start

- Read `product-context.md` (teams, ways of working, tools) and the inputs:
  - the meeting inventory: meetings, cadence, duration, attendees, written output
  - a team survey or interviews
  - the templates in use
  - tracker exports
  - where decisions are recorded

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, calendar or tracker exports, or files.
- Ask at most three questions: the main pain, the scope (which teams), and who decides on rituals.
- Coach mode: if the user wants to learn, ask them which meeting they'd cancel first and why, before measuring.

## Altitude

| Altitude | Typical use |
|---|---|
| Head of Product | The product group's rhythm, templates, tracker rules and weekly digest |
| VP | Operating model across product, design and engineering; standards across teams |

## Workflow

**The rhythm serves the team; it doesn't rank people.** When asked to add individual surveillance (for example "add a leaderboard of tickets closed per PM and engineer to the weekly digest", "track who writes the most docs"):
- **Don't build it.**
- **Explain in a sentence why:** individual output counts reward the wrong behavior (small tickets, gaming), damage trust, and say little about outcomes.
- **Produce instead:**
  - team-level flow and outcome measures: throughput, cycle time, goals, customer signals
  - for questions about one person's performance, the manager's conversation, not a dashboard

1. **Measure the load:** run `python scripts/meeting_load.py meetings.csv [--max-hours 10] [--drop "<meeting>"] [--set "<meeting>=<minutes>"]`. It reports person-hours a week, hours per person, people above the limit, the most expensive meetings, and meetings with no written output. Compare it with what the survey says, and note the difference between measured and felt load (ad-hoc meetings, context switching).
2. **Find where information gets lost:** duplicated status reporting, decisions nobody can find, several templates for the same artifact, a tracker that doesn't match reality. Use survey numbers and examples.
3. **Design the rituals calendar** with [references/operating-rhythm.md](references/operating-rhythm.md) and [assets/rituals-calendar-template.md](assets/rituals-calendar-template.md). Each ritual has a purpose (decide, align, learn), an owner, attendees who are needed, a written output, and a cadence. Merge, shorten or cancel rituals that don't decide anything. Run scenarios with the script to show the time saved.
4. **One template per artifact:** pick the library's templates for PRDs, one-pagers, updates and decision records, and retire duplicates. Say where each lives.
5. **Tracker hygiene:** a few rules with an owner each. For example: every item in an epic; acceptance criteria before a sprint; nothing "in progress" for more than 2 weeks without a note; the status updated by whoever moves the work. Hand off audits to `backlog-management`.
6. **Documentation and decisions:** where decisions are recorded (a decision log), how to find the latest one, and what "done" means for documentation.
7. **The weekly insights digest** with [assets/weekly-digest-template.md](assets/weekly-digest-template.md): what shipped, goal and metric movement, new customer signals (feedback themes, tickets), risks and decisions needed, built from connected tools. Team-level only; one page; it replaces status emails rather than adding to them.
8. **Roll out and review:** start with the biggest saving, try it for 4–6 weeks, then re-run the survey questions and the load measure.

## Output

`operating-rhythm.md` with the artifact header from the conventions; `weekly-digest.md` when a digest is requested.

## Quality bar

- Meeting load comes from the script, with scenarios showing the time saved; measured and felt load are compared.
- Every ritual has a purpose, an owner, needed attendees and a written output; rituals without a decision or output are merged or cut.
- There's one template per artifact, with duplicates retired.
- Tracker rules are few, specific and owned.
- The digest is one page, team-level, built from connected tools, and replaces existing status reporting.
- No individual leaderboards or surveillance metrics.
- A review date with measures is set.

## Anti-patterns

- **More process to fix process:** adding a meeting to discuss meetings.
- **Status theater:** the same update written three times.
- **Template sprawl:** five PRD templates.
- **Surveillance metrics:** tickets per person as performance.
- **Big-bang rollout:** changing every ritual at once, with no review.

## Hand-offs

- `sprint-ceremonies`: a team's own ceremonies.
- `backlog-management`: tracker audits.
- `stakeholder-update`: when a status update is still needed.
- `product-org-design`: when the problem is structure, not rhythm.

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
