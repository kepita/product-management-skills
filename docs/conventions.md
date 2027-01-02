# Conventions

These rules apply to every skill in this library. They turn the design principles in [PLAN.md](../PLAN.md) (section 2.2) into checkable rules. `tools/pmskills.py lint` enforces the parts that a script can check.

## Contents

1. Naming
2. Frontmatter
3. SKILL.md structure
4. Altitude model
5. Evidence rules
6. Data sources: Jira, Confluence and GitHub
7. The product context file
8. Artifact contract and workspace
9. Scripts
10. Tests (evals)
11. Writing the skill itself
12. Shared rules block

---

## 1. Naming

- **Skills:** short kebab-case nouns that name the artifact or the job (`release-notes`, `discovery-plan`). The folder name and the `name` field are identical. Every skill is listed in [`catalog.yaml`](../catalog.yaml).
- **Packs:** `pm-<area>` (`pm-foundations`, `pm-strategy`, …). They are defined in `catalog.yaml` and generated into `.claude-plugin/marketplace.json`; don't edit that file by hand.
- **Eval cases:** lowercase, hyphenated, saying what the case checks (`weekly-update-from-jira-and-github`).

## 2. Frontmatter

Use only the portable keys, so that a skill works in Claude Code, the Claude apps and the API:

```yaml
---
name: stakeholder-update
description: >-
  What the skill produces, when to use it (including phrasings that don't name it),
  and which sibling to use instead for near misses.
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-09"
---
```

| Key | Rule |
|---|---|
| `name` | kebab-case, at most 64 characters, same as the folder |
| `description` | at most 1,024 characters (aim for 400–700), no angle brackets |
| `license` | always `Apache-2.0` |
| `metadata.domain` | the skill's domain in `catalog.yaml` |
| `metadata.levels` | the skill's levels in `catalog.yaml`, from `po, pm, lead, head, vp, cpo` |
| `metadata.version` | SemVer, quoted (`"0.1.0"`) |
| `metadata.last-reviewed` | ISO date, quoted; update it whenever the content is reviewed |
| `metadata.shared-scripts` | Optional. Comma-separated shared scripts the skill uses, e.g. `"atlassian_fetch"` (section 9) |
| `compatibility` | only if the skill needs specific tools; at most 500 characters |

**Writing the description.** Claude decides whether to use a skill from its description alone, and skills tend to under-trigger. So:

- Start with what the skill produces, in the user's words.
- List the situations and phrasings that should trigger it, including ones that never name the artifact ("my boss wants to know where we are with the rescheduling work").
- End with near misses: "Not for X (use `other-skill`)".
- Be slightly pushy ("Use this whenever…"), but stay accurate: a description that claims too much steals tasks from sibling skills.

Every installed description is loaded into every session, so keep it tight.

## 3. SKILL.md structure

Keep SKILL.md to 500 lines at most; move depth into `references/`. Use these sections, in this order:

1. **Before you start:** read the product context; get the inputs (connector, CLI, file or paste); ask at most three questions, otherwise proceed on labeled assumptions. Say how to switch to coach mode.
2. **Altitude:** what changes for team, product line and company (section 4).
3. **Workflow:** numbered steps, naming the scripts, references and templates to use at each step.
4. **Output:** the template in `assets/`, and when to hand off to the document, slide or spreadsheet skills.
5. **Quality bar:** the checklist the skill runs on its own output before returning it.
6. **Anti-patterns:** the classic mistakes for this artifact.
7. **Hand-offs:** which skills usually come next.
8. **Shared rules:** the block in section 12, kept in sync by `tools/pmskills.py sync`.

Any reference file over 300 lines starts with a `## Contents` section.

## 4. Altitude model

Every skill adapts to the level it serves. Infer the level from the product context file (the user's role), the request ("for the board") or, if neither says, ask once.

| Altitude | Levels | Typical scope | Typical audience | Shape of the output |
|---|---|---|---|---|
| Team | Product Owner, Product Manager | One team or product area; sprint to year | The team, close stakeholders | Concrete, actionable, short |
| Product line | Lead PM, Head of Product | Several teams; 1–3 years | Peers, leadership, other functions | Options and trade-offs, linked to strategy |
| Company | VP Product, CPO | The product organization; 2–5 years | Executives, board, whole company | One page plus appendix; money, risk and direction |

## 5. Evidence rules

- Label each substantive claim as **evidence** (with its source: a Jira key, Confluence page, pull request, transcript ID, URL with date), an **assumption** (to be tested) or a **recommendation**.
- Never invent numbers, quotes, customer names, competitor facts or dates. Write `[TBD: what is missing]` and list it under open questions.
- Quote only text that appears in the inputs. Keep participant IDs (P1, P2…) next to quotes.
- When a figure is an estimate, show how it was estimated.
- Web research cites the URL and the date it was read.

## 6. Data sources: Jira, Confluence and GitHub

Skills try these routes in order, stop at the first one that works, and say in their output which route they used and when the data was read.

| Order | Jira and Confluence | GitHub |
|---|---|---|
| 1 | A connector or MCP server for Atlassian, if the session has one | A GitHub connector or MCP server, if the session has one |
| 2 | **The web API**, through the shared script `scripts/atlassian_fetch.py` and an API token | **The web API**, through `gh` (`gh api`, `gh pr list`, `gh release view`, …) |
| 3 | **The user's browser**, where they're already logged in (Claude in Chrome or the desktop app's built-in browser), if available | The user's browser, if available |
| 4 | **Exports or pasted text:** a Jira CSV export, Confluence pages pasted or exported as Markdown | `git log` output, pasted pull-request lists |

### The Atlassian helper script

`atlassian_fetch.py` lives in `shared/scripts/` and is copied into every skill that lists it in `metadata.shared-scripts` (section 9). It only sends GET requests, so it can't create or change anything.

| Command | Output |
|---|---|
| `check` | The connection mode and who you're connected as |
| `jira-fields` | Field IDs and names, to find your sprint and story-point fields |
| `jira-search --jql "project = KST AND sprint in openSprints()"` | CSV with **the same columns as a Jira CSV export**, so skills treat both routes the same (`--format json` also works) |
| `confluence-page <page ID or URL>` | The page as text, with headings, lists and tables, plus its version and date |
| `confluence-search --cql "space = PROD AND title ~ sync"` | Matching pages: ID, last modified, title, link |

Exit code 2 means "not configured": the skill moves on to the next route instead of failing.

### Setting up API access

Tokens belong in environment variables or a secrets store. Never paste them into the chat, write them into files, or commit them.

- **Atlassian Cloud:** create an API token at id.atlassian.com under Security → API tokens, then set:
  - `ATLASSIAN_SITE` (e.g. `https://your-company.atlassian.net`)
  - `ATLASSIAN_EMAIL`
  - `ATLASSIAN_API_TOKEN`
- **Server or Data Center:** create a personal access token in your profile, then set:
  - `JIRA_URL`
  - `CONFLUENCE_URL`
  - `ATLASSIAN_PAT`
- **Custom fields:** sprint and story-point field IDs differ between sites. The defaults are `customfield_10020` and `customfield_10016`; run `jira-fields` to find yours, and set `JIRA_SPRINT_FIELD` and `JIRA_POINTS_FIELD`.
- **Where to set them:** on your computer, in your shell profile or a local `.env` file that git ignores. In a Claude Code cloud session, store the token as a secret of the session's environment rather than as a plain environment variable.
- **Least privilege:** the token has your permissions. Use an account that can read the projects and spaces the skills need, and nothing more where you can.

### Using the browser route

Use it only when the API isn't set up. Claude reads the pages you point it to, in your logged-in browser. It never types credentials and never edits anything in Jira or Confluence. It's slower than the API, and only available where a browser is connected.

### Conventions for all routes

- **Jira keys link everything.** Issue keys (`KST-123`) in branch names, commit messages and pull-request titles connect GitHub work to Jira issues. Skills use them to match work across tools and report items they can't match.
- **Read by default.** Skills only read from Jira, Confluence and GitHub. Writing anything (creating issues, publishing a page, drafting a GitHub release, commenting) happens only after the user has seen the content and confirmed.
- **Confluence-friendly output.** Markdown that pastes cleanly into Confluence: headings, short paragraphs, tables and bullet lists. No raw HTML. Status is written as text ("Status: Draft").
- **Jira-ready output.** Where a skill creates issues, it produces a CSV that Jira's importer accepts (`Summary`, `Issue Type`, `Description`, `Epic Link` or `Parent`, `Labels`, `Story Points`), plus the same content as Markdown.

## 7. The product context file

`product-context.md` is created and maintained by the `product-context` skill and read first by every other skill. It has these sections; unknown items are marked `[TBD]`:

1. **Product:** what it is, for whom, business model, stage.
2. **Customers and segments:** segments, ideal customer profile, key personas, top jobs to be done.
3. **Strategy and goals:** vision, current strategy, North Star and input metrics, this period's OKRs or goals.
4. **Metrics:** definitions and current values, with source and date.
5. **Team and roles:** the user's role and level, the team, key stakeholders and what each cares about.
6. **Ways of working:** delivery method (Scrum, Kanban, Shape Up, SAFe), cadence, rituals, definition of done.
7. **Tools and sources:** Jira project keys, Confluence spaces, GitHub repositories, analytics tools, where research lives.
8. **Glossary:** product and company terms.
9. **Constraints:** regulation, technical constraints, commitments, dates.
10. **Change log:** dated notes of what changed in this file.

The reference company's [product context](../fixtures/reference-company/product-context.md) is a complete example.

## 8. Artifact contract and workspace

Every artifact a skill writes starts with this header, so later skills can find and trust it:

```yaml
---
artifact: prd                  # the producing skill's artifact type
initiative: smart-rescheduling # kebab-case initiative slug
status: draft                  # draft | in-review | approved | superseded
owner: "[TBD]"
version: "0.1"
updated: 2026-12-09
upstream: [business-case.md, discovery/synthesis.md]
---
```

Where there is a file system, artifacts go in this default layout unless the user says otherwise:

```
product-context.md
initiatives/<initiative>/
├── business-case.md
├── discovery/            # plan.md, guides/, synthesis.md, tests.md
├── prd.md
├── story-map.md
├── stories.csv
├── tracking-plan.md
├── post-launch-review.md
├── updates/              # stakeholder updates, one file per date
├── reviews/              # red-team reviews, one file per reviewed artifact
└── decisions/            # DR-001-<title>.md, …
```

## 9. Scripts

- Python 3.10 or later, **standard library only**, so scripts run in Claude Code, the Claude apps and the API without installs.
- Deterministic: same input, same output. No network access.
- A `--help` that explains inputs and outputs. Read CSV or JSON; write Markdown, CSV or JSON.
- Tests in `scripts/tests/test_*.py`, run by CI with pytest. Tests aren't packaged.
- Skills call scripts by their path relative to the skill folder (`scripts/npv_model.py`).
- **Shared scripts** used by several skills (such as `atlassian_fetch.py`) live in `shared/scripts/` with their tests in `shared/scripts/tests/`. A skill lists them in `metadata.shared-scripts`, and `python tools/pmskills.py sync` copies them into its `scripts/` folder, so every skill stays self-contained. Edit the source in `shared/`, never the copies; lint reports copies that differ.

## 10. Tests (evals)

Each skill has at least three cases in `evals/<case-name>/`, in the layout `claude plugin eval` reads: `prompt.md`, `case.yaml`, `graders/` and, for inputs, `files/` plus `place-files.sh`. Cover:

1. the happy path;
2. messy real-world input;
3. an altitude switch (the same job for a PO and for a VP);
4. a trap: a request to invent evidence, or a near miss that belongs to a sibling skill.

Graders are single statements a reader can verify ("The update cites a Jira key for every completed item"). The judge sees the final response and only the last part of the run, so when a statement is about a file the skill writes, name the file in the prompt ("Save it as roadmap.md") and point the grader at it:

```markdown
---
type: llm
focus:
  source: file
  path: product-context.md
weight: 1
---

The metrics section gives a source and a date for every value.
```

For length ("one page", "keep it short"), count words instead of asking a judge. A `regex` check costs nothing to score and gives the same answer every time. This one fails when the file has about 600 words or more, and ignores table dividers and markup:

```markdown
---
type: regex
target:
  source: file
  path: sunset-memo.md
match: not_contains
pattern: '^\s*(?:[^A-Za-z0-9\s]+\s+)*(?:[^A-Za-z0-9\s]*[A-Za-z0-9]\S*\s+(?:[^A-Za-z0-9\s]+\s+)*){600}'
weight: 1
---

Passes when the file has fewer than about 600 words.
```

`match` can be `contains`, `not_contains` or `count:N`, and `target` can be `trace`, `last_message` or a file.

Give every prompt a date ("Today is Wednesday 9 December 2026.") that fits its input files. Without one, the skill uses the real date, and a test about "this quarter" starts failing when the quarter ends.

Keep `focus: trace` for statements about the reply itself (questions asked, explanations, refusals). Inputs come from the [reference company](../fixtures/reference-company/README.md): copy the files a case needs into its `files/` folder. Never use real company or customer data.

## 11. Writing the skill itself

- Write instructions in the imperative, and explain why each step matters; the model follows reasons better than rules in capitals.
- Prefer one default method over a menu; keep alternatives in `references/`.
- Show, don't list: a short worked example beats a paragraph of rules.
- Re-read the draft as the user at each level would meet it.

## 12. Shared rules block

This block is copied verbatim into the end of every SKILL.md by `python tools/pmskills.py sync`. Edit it here only.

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
