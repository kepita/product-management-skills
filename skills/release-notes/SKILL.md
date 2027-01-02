---
name: release-notes
description: >-
  Writes release notes for each audience from Jira, pull requests and
  commits: customers and admins (what's new, what to do), developers (an API
  changelog with breaking changes and migration steps), and internal sales
  and support briefs, plus in-app, email and blog variants and a periodic
  "what we shipped" narrative. A tested script builds the changelog
  draft and flags features behind flags, breaking changes and mismatches
  with Jira. Follows Keep a Changelog and SemVer. Use this whenever someone
  needs release notes, a changelog, an API change notice, a "what's new"
  post or a support brief. Not for the go/no-go decision (use
  release-readiness) or launch campaigns (use launch-plan).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# Release notes

Release notes tell each reader what changed for them and what to do about it. They come from what actually shipped, so they start from the merged code and the tracker, not from the plan. And they announce only what users can use: not what's merged behind a switched-off flag, and not what was promised but slipped.

## Before you start

- Read `product-context.md`: product names, audiences, release policy (for example advance notes for enterprise customers), tone.
- Gather what shipped:
  - **Merged pull requests:** `gh pr list --state merged --search "merged:>=<last-release-date>" --json number,title,labels,body,mergedAt,headRefName,url`
  - **Commits:** `git log <last-tag>..<release> --date=short --pretty='%h %ad %an %s'`, per repository.
  - **The Jira fix version:** a connector, `python scripts/atlassian_fetch.py`, or a CSV export.
  - **Flag states and rollout plan** (from `release-readiness`, if available).
  - **The last release's notes,** for tone and format.
- Ask at most three questions: the release, the audiences needed, and the channel (in-app, email, help center, blog, API docs).
- Coach mode: if the user wants to learn, ask them to write the customer headline first, then check it against what shipped.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Notes per release for users and admins; API changelog; support brief |
| Product line (Lead PM, Head) | Monthly update for customers and sales across products |
| Company (VP, CPO) | Quarterly "what we shipped and why" narrative for the company and board |

## Workflow

**Announce only what users can use, and every breaking change with its migration.** When asked to announce more than shipped (for example "say suggestions and SMS are new for everyone", "call it AI-powered", "leave the breaking change out, it's minor"):
- **Don't write it that way.**
- **Explain in a sentence why:** customers act on release notes, and a feature that isn't there, or a breaking change nobody mentioned, becomes a support ticket and a trust problem.
- **Produce instead:**
  - **Flagged features:** say who has them and how others get them ("available on request", "rolling out to …").
  - **Slipped features:** say "coming in [next release]", if that's been decided.
  - **Breaking changes:** a migration section with steps and the date.

1. **Build the draft:** run `python scripts/changelog_build.py --git-log git-log.txt --prs prs.json --jira fixversion.csv`. It groups changes by repository into breaking changes, Added, Changed, Fixed and Security, plus "behind a flag" and internal. It suggests a SemVer bump, and checks across sources:
   - keys not in Jira
   - Jira items not Done but merged
   - items not Done and not merged
   - commits without a key or a pull request
2. **Settle the facts:**
   - Resolve each check with the team, or mark it `[TBD]`.
   - Leave out internal changes such as dependencies, CI and tests, unless users feel them.
   - Check flag states: shipped is not the same as available.
3. **Write per audience** with [references/audiences.md](references/audiences.md) and the templates in `assets/`:
   - **Customers and admins:** benefits in their words, what to do, and known issues with workarounds ([assets/customer-notes-template.md](assets/customer-notes-template.md)).
   - **Developers:** a Keep a Changelog entry with versions, breaking changes first, migration steps, deprecation dates ([assets/api-changelog-template.md](assets/api-changelog-template.md)).
   - **Sales and support:** what changed, what not to promise, likely questions, known issues ([assets/internal-brief-template.md](assets/internal-brief-template.md)).
4. **Fit the channel:** in-app is a sentence per change with a link; email gives the top three and a link; the help center gets the full notes; a blog post tells the story of the biggest change.
5. **Security fixes:** describe the effect and the action ("update to …"), without exploit detail. Coordinate timing with security.
6. **Check the policy:** for example, enterprise notes are due a week before the release, and API consumers need notice before breaking changes. If a deadline was missed, say so to the user and propose how to handle it.

## Output

`release-notes-<version>.md` with a section per audience, with the artifact header from the conventions. Write the changelog entry separately (`CHANGELOG.md` format) when there's an API.

## Quality bar

- Every item comes from merged work or a Done Jira item; mismatches are resolved or marked `[TBD]`.
- Features behind flags or limited rollouts are described as limited, with how to get them.
- Breaking changes come first for developers, with migration steps and a date.
- Each audience gets what it needs: benefits and actions for customers, the facts for developers, the "don't promise" list for sales and support.
- Known issues are listed with workarounds.
- No claims beyond what the feature does.
- Policy deadlines are checked.

## Anti-patterns

- **The commit dump:** "chore: bump date-fns" in customer notes.
- **Announcing the plan:** features that are merged but switched off, or that slipped.
- **The surprise break:** an API change found in production by integrators.
- **One note for everyone:** developers and customers need different things.
- **Marketing inflation:** "AI-powered" for rules.

## Hand-offs

- `release-readiness`: the scope, flags and known issues.
- `launch-plan`: bigger launches that need a campaign.
- `stakeholder-update`: internal updates on the release.
- `board-and-exec-comms`: the quarterly narrative for the board.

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
