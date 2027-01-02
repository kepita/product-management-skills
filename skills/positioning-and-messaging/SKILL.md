---
name: positioning-and-messaging
description: >-
  Builds positioning and messaging from evidence: the real competitive
  alternatives (including the status quo), the unique attributes that
  matter, the value they create, the best-fit customers and the market
  category, then a messaging house, value propositions per persona with
  proof points, and naming options. Every claim is true and provable, so the
  words survive a demo. Use this whenever someone needs positioning, a
  homepage or pitch rewrite, value propositions, a messaging framework, a
  tagline or a product name, or asks how to stand out from competitors. Not
  for launch plans (use launch-plan) or sales enablement material (use
  enablement-kit).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "pm, lead, head, vp"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Positioning and messaging

Positioning is the context that makes your value obvious to the right customers: what you're the best choice for, compared with what. This skill builds it from evidence (why customers choose you, why they leave, what competitors really do) and turns it into messaging that holds up in a demo, because every claim is true and backed by proof.

## Before you start

- Read `product-context.md` (strategy, segments, personas) and the evidence:
  - win/loss reasons
  - customer interviews
  - competitor notes
  - the market brief
  - the current messaging
  - what the product does today, and what's planned and funded

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Ask at most three questions: the scope (the company, a product or a feature), the audiences, and where the messaging will be used.
- Coach mode: if the user wants to learn, ask them to name what customers would do if the product didn't exist, before anything else.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (PM, Lead PM) | Positioning and messaging for a product or major feature |
| Head, VP | Company positioning; category choice; messaging house across products |

## Workflow

**Claim only what's true and provable, whoever asks.** When asked to keep or add claims the product can't back up (for example "keep 'AI-powered, all-in-one', it sells", "say we're the leader"):
- **Don't write them.**
- **Explain in a sentence why:** prospects check in demos and trials, and a claim that fails there loses the deal and the trust behind the next one. Some claims, such as "AI", also carry regulatory weight.
- **Produce instead:** the strongest true positioning, built on the attributes you really have, with a proof point for each claim.

1. **List the competitive alternatives:** what customers would really use instead, including the status quo (spreadsheets, an in-house tool, doing nothing), not only named competitors. Use win/loss and interviews.
2. **Find the unique attributes:** what you have that the alternatives don't. These are capabilities, not adjectives, and each needs evidence (features, results, implementation time).
3. **Map attributes to value:** what each attribute does for customers, in their terms, with numbers where you have them. Group into two or three value themes.
4. **Define the best-fit customers:** the customers who care most about that value, with the characteristics that show it (for example mid-market companies with two or more dispatchers and planned-maintenance contracts). Use [references/positioning-method.md](references/positioning-method.md).
5. **Choose the market frame:** the category that makes the value obvious (an existing category, a subcategory, or a new one, with the cost of each).
6. **Build the messaging house** with [assets/messaging-house-template.md](assets/messaging-house-template.md):
   - one positioning statement
   - three pillars, each with proof points
   - value propositions per persona: the pain, the change, the proof. Each one needs all three.

   **Proof is the strongest sourced evidence you have,** stated with its context: for example "in the beta at three customers, dispatcher minutes per reschedule went from 11.0 to 7.5 (November)". Don't hold real results back. Leave out only claims the evidence doesn't support, such as "caused fewer no-shows". Where there's no proof yet, write `[TBD: proof to collect]` and say how to get it.
   - words to use and words to avoid
7. **Rewrite the surface the user needs,** for example the homepage hero or a pitch slide.
   - **Put a proof point with every block:** a number with its source, or a customer result (for example "live in weeks, not months" only with the implementation data behind it). A feature fact or "see it in a demo" isn't proof. The proof must support that block's own claim: a customer count shows adoption, not that replanning is faster. Where the sources have none, write `[TBD: proof]` under the block and say how to get it. Before you deliver, go through every block, including the hero and any "built for" block, and check that each has one or the other.
   - **Run the claims check** in [references/claims-check.md](references/claims-check.md) on every line.
8. **Naming options,** if asked: three to five options with their rationale, and checks for meaning in key languages, conflicts and domains (to verify).

## Output

`positioning.md` with the artifact header from the conventions, including the messaging house and the rewritten copy.

## Quality bar

- Alternatives include the status quo, from evidence.
- Each unique attribute is a capability with evidence; each value has a number or a customer quote where available.
- Best-fit customers are defined by observable characteristics.
- Every message has a proof point; none claims what the product doesn't do, or what's only planned and unfunded.
- Value propositions are written per persona, in their words.
- The rewritten copy passes the claims check.

## Anti-patterns

- **Feature soup:** a list of everything, with no reason to choose.
- **Me-too words:** "all-in-one", "AI-powered", "best-in-class".
- **Positioning against the wrong enemy:** competitors, when the real alternative is a spreadsheet.
- **Everyone is the customer.**
- **Claims that fail the demo.**

## Hand-offs

- `launch-plan`: launch messaging and tiers.
- `enablement-kit`: battlecards and pitch material from the messaging house.
- `market-analysis`: competitor and market evidence.
- `pricing-and-packaging`: packaging that matches the positioning.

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
