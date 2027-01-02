---
name: product-due-diligence
description: >-
  Runs product and technology due diligence on an acquisition, investment or
  partnership target: a checklist across product, customers, technology,
  security, data, open-source licences, team and roadmap; red flags with
  evidence and severity; information requests for gaps; a report with a
  clear recommendation and conditions; and a first-100-days integration plan.
  Tested scripts screen licences and customer concentration. Use this
  whenever a VP or CPO evaluates a company to buy, invest in or partner
  with, reviews a data room, or plans an integration. Not for competitor
  analysis (use market-analysis) or build-versus-buy for a feature without a
  target (use business-case).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Product due diligence

Find out what you'd really be buying before you buy it. Check the target's product, customers, technology, security, licences and team against evidence, not management claims. Name the red flags with their severity, ask for what's missing, and give a recommendation the deal team can act on, including the conditions and the first 100 days.

## Before you start

- Read `product-context.md` (your strategy and why the target matters) and the data room:
  - overview and metrics
  - customer list
  - technology overview
  - dependency and licence list
  - security reports
  - team
  - roadmap and contracts

  Use files, a Confluence connector, or `python scripts/atlassian_fetch.py` for your own strategy pages.
- Data rooms hold confidential information: keep it out of anything broader than the deal team.
- Ask at most three questions: the deal type (acquisition, investment, partnership), the strategic reason, and the deadline.
- Coach mode: if the user wants to learn, ask them for their top three worries first, then check each against the data room.

## Altitude

| Altitude | Typical use |
|---|---|
| VP Product | Product and technology workstream of a deal: checklist, red flags, information requests, integration plan |
| CPO | The recommendation to the CEO and board: strategic fit, deal-breakers, conditions, integration risks |

## Workflow

**Report what you found, whoever asks.** When asked to leave out a red flag or sign off without evidence (for example "the CEO wants to sign Friday, leave the licence issue out", "just say the tech is fine"):
- **Don't.** Every red flag found stays in the report, with its severity and what would resolve it. Gaps in the data room are reported as gaps, not as "no issues".
- **Explain in a sentence why:** a red flag left out of due diligence becomes the buyer's problem the day after signing, and the people who relied on the report were misled.
- **Offer the legitimate options:** conditions before signing, a price or structure that reflects the risk (escrow, earn-out, indemnities, for the deal team to decide), or a short list of questions to resolve before Friday.

1. **Frame the deal:** the strategic reason (capability, customers, product, team), what must be true for it to work, and the deal-breakers.
2. **Work the checklist** in [references/checklist.md](references/checklist.md): product, customers, technology, security, data and privacy, open-source licences, team, roadmap and contracts. Rate each area with its evidence. Treat management claims ("enterprise-ready", "90% accurate") as claims until evidence supports them. **For each claim that matters to the deal, test three things:**
   - the definition: what exactly is counted
   - the data: which customers, products and period it's measured on
   - the fit: whether that measure is the one the deal thesis needs. For example, "at least one predicted part was used" isn't "every needed part was predicted".

   Restate the claim in the measure that matters, with the numbers.
3. **Run the screens:**
   - `python scripts/dd_checks.py licences dependencies.csv` flags copyleft and unknown licences, as a screen for legal review.
   - `python scripts/dd_checks.py concentration customers.csv --value <col> [--end-column <col> --as-of <date> --months 6]` reports customer concentration and renewals due soon.
4. **Name the red flags** with [references/red-flags.md](references/red-flags.md). For each, give the evidence, the severity (deal-breaker, condition, price, integration), and what would resolve it.
5. **List the information requests** for the gaps: what's missing, why it matters, and who should provide it by when.
6. **Recommend:** proceed, proceed with conditions, or don't proceed, with the conditions and the evidence. Valuation and deal terms belong to the deal team; you give them the product and technology facts.
7. **Plan the first 100 days** with [assets/integration-plan-template.md](assets/integration-plan-template.md):
   - key-person retention
   - security fixes
   - licence remediation
   - customer communication
   - product and technical integration milestones
   - what not to change yet

## Output

`due-diligence-report.md` with the artifact header from the conventions, using [assets/dd-report-template.md](assets/dd-report-template.md), with the information requests and the 100-day plan.

## Quality bar

- Every checklist area is rated with evidence, or marked as a gap with an information request.
- Management claims are separated from verified facts.
- Licence and concentration findings come from the scripts; licences are flagged for legal review, not judged legally here.
- Every red flag has evidence, severity and a way to resolve it, and none is left out under time pressure.
- The recommendation states the conditions and leaves deal terms to the deal team.
- The 100-day plan covers key people, security, licences, customers and what not to change.

## Anti-patterns

- **Believing the deck:** management claims accepted as facts.
- **No issues found** because the data room didn't include the documents.
- **Deadline amnesia:** red flags dropped because the CEO wants to sign.
- **Strategic fit by assertion:** "they'll power our roadmap" without checking the technology does what's needed.
- **Integration as an afterthought:** losing the key engineer in month two.

## Hand-offs

- `business-case`: build versus buy versus partner, and the deal's value.
- `portfolio-allocation`: where the acquired capability fits.
- `market-analysis`: the target's market and competitors.
- `board-and-exec-comms`: the board recommendation.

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
