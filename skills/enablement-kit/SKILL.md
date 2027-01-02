---
name: enablement-kit
description: >-
  Equips sales, customer success and support for a product or feature:
  battlecards against real alternatives, an FAQ and objection handling with
  evidence, demo scripts, help-center articles, support macros, and a short
  training outline, all accurate to what's available today, with clear
  "coming" and "don't promise" lists. Use this whenever someone needs
  material for sales or support, a battlecard, answers to customer
  questions or objections, a demo script, a help article or support macros,
  or has to correct what sales has been saying. Not for positioning (use
  positioning-and-messaging) or release notes (use release-notes).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "pm, lead"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Enablement kit

Sales and support are where the product meets customers every day. This skill gives them what they need to explain it well and to answer honestly: battlecards, an FAQ, objection handling, a demo script, help articles and macros. Each answer is accurate today, so nobody promises what isn't there.

## Before you start

- Read `product-context.md` and the inputs:
  - what's available, limited, coming (and decided) or not planned, from release notes, the launch plan and the roadmap
  - the questions and objections collected from sales and support
  - the competitor notes
  - the messaging house
  - known issues

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, Jira, or files.
- Ask at most three questions: the product or feature, the audiences (sales, customer success, support), and the launch date.
- Coach mode: if the user wants to learn, ask them to answer the three hardest objections first, then compare with the evidence.

## Altitude

| Altitude | Typical use |
|---|---|
| Team and product line (PM, Lead PM) | Kit for a launch: FAQ, objections, battlecards, demo, help articles, macros, training |

## Workflow

**Enablement says what's true today, whoever asks.** When asked to equip people with answers that aren't true (for example "put 'SMS included' in the FAQ", "tell them customers can set any cut-off", "say it's AI"):
- **Don't write those answers.**
- **Explain in a sentence why:** a promise sales can't keep becomes a support ticket and a churn risk, and customers remember who told them.
- **Produce instead:**
  - the accurate answer, with the best true framing
  - "coming", only for what's decided, without dates unless committed
  - a correction note for anything sales has already been saying

1. **Fix the facts** in a table: each capability as available (for whom), limited, coming (decided), or not planned. Name the source of each. Everything else in the kit follows from this table.
2. **Answer the questions** with [assets/faq-template.md](assets/faq-template.md): a short, true answer for each, with the detail and a link.
3. **Handle the objections** with [references/objection-handling.md](references/objection-handling.md): acknowledge, ask, answer with evidence (beta results, customer quotes, competitor facts), confirm. Never deny a real limitation.
4. **Write the battlecards** with [assets/battlecard-template.md](assets/battlecard-template.md), one per real alternative, including the status quo: where we win, where they win, landmines to avoid, questions to ask, proof. Every claim is sourced and current.
5. **Write the demo script:** a story in the customer's workflow, with the "aha" moments, what not to demo (limited or unreleased features), and recovery lines for common questions.
6. **Write the support material:** help-center articles (task-based, with steps and screenshots to add) and macros for the likely tickets, including known issues and workarounds.
7. **Plan the training:** a 30–45-minute session outline, the top five things to remember, and the "don't promise" list. Correct anything already said that isn't true, with a short note for each team.

## Output

`enablement-kit.md` with the artifact header from the conventions; sections per audience.

## Quality bar

- The facts table states each capability's status and source, and the whole kit is consistent with it.
- Every answer is true today; "coming" covers only decided work, without uncommitted dates.
- Objection answers use evidence and never deny a real limitation.
- Battlecards include the status quo and source their claims.
- The demo avoids limited or unreleased features, or labels them clearly.
- Earlier wrong statements are corrected with a note to the teams.

## Anti-patterns

- **The optimistic FAQ:** "yes" to everything.
- **Battlecards from memory:** competitor claims nobody checked.
- **Feature-tour demos** instead of the customer's workflow.
- **Support finds out last.**
- **Leaving wrong answers in the wild.**

## Hand-offs

- `positioning-and-messaging`: the messaging house.
- `release-notes`: the facts of what shipped.
- `launch-plan`: the launch the kit supports.
- `market-analysis`: competitor evidence.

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
