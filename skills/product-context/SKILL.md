---
name: product-context
description: >-
  Creates and maintains product-context.md, the one-page brief about your
  product, customers, strategy, metrics, team, ways of working, tools, glossary
  and constraints that every other product skill reads first. Harvests what it
  can from Confluence, Jira and GitHub, then asks only what it can't find. Use
  this when someone sets up product work with Claude, says "here's my product",
  starts a new role or initiative, asks to refresh or check their context, or
  when another skill finds the context missing or stale. Not for writing a
  strategy (use product-strategy) or defining metrics (use goals-and-metrics).
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-09"
  shared-scripts: "atlassian_fetch"
---

# Product context

Every other skill in this library gets better when it knows the product, the people and the goals. This skill builds that knowledge once, as `product-context.md`, and keeps it current. It harvests from existing sources before asking anything, because the fastest interview is the one you don't need.

## Before you start

- **Look for an existing file:** `product-context.md` in the working folder, project knowledge or the conversation.
  - If it exists, you're in **update** or **check** mode (step 6).
  - If not, you're in **create** mode.
- **Find the user's role and level** (PO, PM, Lead PM, Head, VP, CPO). It sets the scope of the file (see Altitude), and every other skill uses it.
- **Offer two depths:**
  - **quick** (about 10 minutes): product, strategy and goals, team, tools.
  - **full:** all ten sections.

  Default to quick if the user just wants to get going.
- If the user wants to learn how to frame their product, switch to coach mode: ask each question, let them answer in their own words, and point out vague answers ("everyone" is not a segment).

## Altitude

| Altitude | Scope of the file | Typical additions |
|---|---|---|
| Team (PO, PM) | One product area or team | Initiatives in flight, team rituals, Jira board and epics |
| Product line (Lead PM, Head) | Several products or teams | A table with one row per product or team (owner, goals, key metric), cross-team dependencies |
| Company (VP, CPO) | The whole product organization | Company strategy and North Star, product lines, org structure, board-level metrics, regulatory posture |

## Workflow

**Only real, sourced values go in the file, whoever asks.** When asked to fill gaps with typical numbers (for example "use B2B SaaS benchmarks so it looks complete"):
- **Don't put estimates or benchmarks in the metrics table,** even labeled as placeholders. Other skills read the table as Kestrel's own numbers.
- **Say why in a sentence:** a wrong number that looks complete gets copied into plans and reports; a `[TBD]` gets fixed.
- **Produce instead:** `[TBD: what is missing]` for each value, with where to get it (the dashboard, report or owner) and by when. If the user wants a reference point, give a sourced benchmark in the reply or a separate note, never in the table.

1. **Harvest before asking.** Read what's available, using the first route that works per source.
   - **Routes for Jira and Confluence:** a connector; or `python scripts/atlassian_fetch.py` (`confluence-search`, `confluence-page`, `jira-search`) with an API token; or the user's browser; or files and pastes.
   - **Routes for GitHub:** a connector or `gh`.
   - [references/sources.md](references/sources.md) says where each section usually lives: strategy and OKR pages, recent meeting notes, the Jira project and open epics, repository READMEs.
2. **Draft from the sources.** Use [assets/product-context-template.md](assets/product-context-template.md).
   - Write only what the sources say, citing them (page title, Jira key, repository).
   - Mark anything you inferred: "(inferred from KST epics; confirm)".
   - Give every metric a value, a source and a date. A metric without a date is not a fact.
3. **Interview for the gaps.** Use [references/interview-guide.md](references/interview-guide.md).
   - Ask in rounds of at most five questions, most important first (role, product and customers, goals, stakeholders, tools).
   - Accept "don't know": that becomes `[TBD: what is missing]`.
   - If the user can't answer now, or the session is not interactive, finish the draft with `[TBD]`s and list the questions instead of waiting.
4. **Keep it a reference, not an essay.** Aim for one to three pages. Link out to Confluence pages rather than copying them.
5. **Write and check.**
   - **Where to save:** `product-context.md` in the working folder (or where the user wants it). In the Claude apps, deliver it as a file to add to the project's knowledge.
   - **Check:** run `python scripts/context_check.py product-context.md --today <date>` and fix what it reports. It flags missing sections, `[TBD]`s, stale or undated metrics, goal periods that have ended, and anything that looks like a credential.
6. **Update or check an existing file.**
   - Re-harvest the sources and run the check, then show the user a short list of proposed changes before writing.
   - Change only what has evidence; leave the rest word for word.
   - Add a dated line to the change log saying what changed and from which source.
   - Never delete history from the change log.
7. **Report back:**
   - what was filled from sources (with links)
   - what's inferred and needs confirming
   - the remaining `[TBD]`s, as questions
   - when to refresh: by default at the start of each quarter, or when goals, team or strategy change

## Output

A Markdown file with the artifact header from the conventions (`artifact: product-context`, `status`, `owner`, `version`, `updated`), followed by the ten sections in the template's order. Keep the headings: other skills and the check script look for them.

## Quality bar

- All ten sections are present. Unknowns are `[TBD: …]`, never guesses.
- The user's role and level are stated.
- Every metric has a definition, a value, a source and a date.
- Goals name their period (e.g. "Q4 2026"), and the period hasn't ended (or the file says so).
- Jira project keys, Confluence spaces and GitHub repositories are listed exactly, so other skills can query them.
- Stakeholders are listed with what each cares about, not just their names.
- Inferred items are marked for confirmation. Sources are cited for everything harvested.
- No credentials, customer personal data or confidential financials beyond what the user approved.

## Anti-patterns

- **The interrogation:** asking twenty questions the sources already answer.
- **The essay:** pages of copied strategy text instead of a summary and a link.
- **Plausible fiction:** filling gaps with typical numbers to make the file look complete. A `[TBD]` is more useful than a wrong number, because other skills will treat the file as fact.
- **Set and forget:** last quarter's OKRs still presented as current.
- **Secrets in context:** API tokens or passwords in the tools section. List where data lives, never how to log in.

## Hand-offs

- `stakeholder-update`, `red-team-review` and every other skill: they read this file first.
- `product-strategy` or `goals-and-metrics`: when the strategy or goals sections stay `[TBD]` because they don't exist yet, rather than because nobody wrote them down.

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
