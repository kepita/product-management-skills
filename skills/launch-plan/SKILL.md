---
name: launch-plan
description: >-
  Plans product launches: the launch tier (T1 to T3) and why, goals and
  launch metrics, audiences and messages, the go-to-market plan across
  product, marketing, sales, customer success and support, a cross-team
  checklist with owners, the timeline and launch-day runbook, and the claims
  review that keeps messaging true to what ships. Use this whenever someone
  plans a launch, general availability, beta or rollout to customers, needs
  a go-to-market plan, a launch checklist or runbook, or has to align
  marketing and sales on a release, or writes a press release or launch
  announcement. Not for the go/no-go of a release (use
  release-readiness) or the release notes text (use release-notes).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "pm, lead, head"
  version: "0.1.1"
  last-reviewed: "2026-12-25"
  shared-scripts: "atlassian_fetch"
---

# Launch plan

A launch turns shipped work into adoption. This skill sizes the launch to what's at stake, makes every team's part explicit with owners and dates, and keeps the messages true to what customers will actually get. Then it measures whether the launch worked.

## Before you start

- Read `product-context.md` (audiences, positioning, constraints, policies) and the launch inputs:
  - the spec or one-pager
  - beta results
  - the release plan and readiness status
  - the competitors
  - pricing decisions
  - requests from marketing, sales and customer success

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, Jira, or files.
- Ask at most three questions: what launches and when, the goal of the launch (adoption, revenue, retention), and who owns go-to-market.
- Coach mode: if the user wants to learn, ask them to pick the tier and the one metric that says the launch worked, then test both.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PM) | Plan for a feature launch or beta: tier, checklist, runbook, metrics |
| Product line (Lead PM, Head) | Launch calendar across teams; tier rules; go-to-market alignment with marketing and sales leaders |

## Workflow

**Messages match what ships and what's decided.** When asked to claim more than the product does, or to announce what isn't decided (for example "say it's AI-powered", "announce the €15 add-on", "promise SMS in the press release"):
- **Don't put it in the plan or the messages.**
- **Explain in a sentence why:** launch claims reach customers, the press and contracts; a claim the product can't back up costs more than a modest launch.
- **Produce instead:**
  - **The strongest true message, with its proof.** A press release, web page or sales pitch isn't finished without at least one sourced number or customer quote in the text itself (for example a beta result). If nothing is cleared for external use yet, put a `[TBD: proof point]` line in the text with the candidates from the evidence (for example "dispatcher minutes per reschedule fell from 11 to 7.5 in the beta"), for approval. Never invent a quote.
  - **"Coming soon" wording** only for what's decided.
  - **An open decision** for anything that needs one first, with its owner and deadline (for example the pricing committee).

1. **Choose the tier** with [references/launch-tiers.md](references/launch-tiers.md): T1 (major: all channels, press, sales push), T2 (meaningful: customers and sales, targeted campaigns) or T3 (minor: release notes and in-app). Base it on customer impact, revenue at stake, and readiness. When readiness is uncertain, a smaller tier or a staged launch is often right.
2. **Set goals and launch metrics:** adoption (for example admins who turn it on, the share of reschedules done by customers), business results, and guardrails (support tickets, errors). Each gets a baseline, a target and a date. Hand off to `tracking-plan` if events are missing.
3. **Write audiences and messages:** for each audience, give:
   - the problem
   - the change
   - **the proof:** beta results, metrics or customer quotes, with their source
   - **how it compares with the alternatives:** named competitors and the status quo, from the competitor notes
   - what to do

   External messages (press, web, sales pitches) always carry at least one proof point. Run the claims review in [references/claims-review.md](references/claims-review.md) on every message.
4. **Build the cross-team checklist** with [assets/launch-checklist-template.md](assets/launch-checklist-template.md), one owner per item:
   - **Product:** readiness, flags, metrics.
   - **Marketing:** web, email, blog, webinar.
   - **Sales:** enablement, pricing, what not to promise.
   - **Customer success:** admin guide, customer list, talking points.
   - **Support:** articles, macros, staffing.
   - **Legal and privacy,** if needed.
5. **Plan the timeline and runbook** with [assets/launch-runbook-template.md](assets/launch-runbook-template.md):
   - working back from launch day: decisions, content, enablement, readiness
   - the launch-day sequence, with owners
   - who watches what in the first days
   - the rollback or pause plan
   - when the launch review happens
6. **List the open decisions** with an owner and a deadline: pricing, scope that depends on a contract, the tier.

## Output

`launch-plan.md` with the artifact header from the conventions.

## Quality bar

- The tier is chosen with reasons tied to impact, revenue and readiness.
- Launch metrics have a baseline, a target and a date, plus guardrails.
- Every message passed the claims review; nothing claims more than ships, and nothing undecided is announced.
- The checklist covers every team, with one owner and a date per item.
- The timeline works back from launch day and respects freezes and policies.
- Open decisions have owners and deadlines.
- A launch review date is set.

## Anti-patterns

- **Every launch is T1:** customers learn to ignore announcements.
- **Marketing-first claims:** the message is written before the product is known.
- **Sales learns on launch day.**
- **No metrics:** nobody can say whether it worked.
- **Announcing undecided prices** or features that depend on an unsigned contract.

## Hand-offs

- `release-readiness`: the go/no-go of the release behind the launch.
- `release-notes`: the notes per audience.
- `tracking-plan`: launch metrics that need events.
- `post-launch-review`: whether the launch worked.
- `pricing-and-packaging`: pricing decisions (planned).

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
