---
name: trust-and-compliance
description: >-
  EU-first compliance-by-design triage for product work: which rules a
  feature may trigger (GDPR and DPIA triggers, the European Accessibility
  Act and WCAG, AI Act risk tiers, the Cyber Resilience Act, NIS2, the
  Digital Services Act), turned into product requirements, open questions
  for legal and safe public statements. Sources are dated and the status of
  each rule is to be verified; it's not legal advice. Use this whenever a
  feature touches personal data, AI, accessibility, security or regulated
  customers, someone asks "do we need a DPIA?" or "can we say we're
  compliant?", or a compliance questionnaire arrives. Not for security
  architecture or legal contracts themselves.
license: Apache-2.0
metadata:
  domain: run-evolve-retire
  levels: "pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Trust and compliance

Build trust in from the start, and know which questions to take to legal before you build, not after you ship. This skill triages product work against the main EU rules and turns them into requirements a team can build, questions legal can answer, and statements sales can make without overclaiming. **It's not legal advice:** it prepares the conversation with counsel and makes it cheaper.

## Before you start

- Read `product-context.md` (data, customers, regions, constraints) and the work to triage:
  - the PRD or idea
  - the data involved
  - who uses it, and who it's about
  - where it's hosted
  - any third-party providers (for example a model provider)
  - existing agreements (DPAs, sub-processor list)
  - previous audits

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Use [references/eu-rules.md](references/eu-rules.md) for scope and dates. **Its dates are as of its last review: verify the current status of each rule before relying on it,** especially where changes were proposed.
- Ask at most three questions: the item, the data and users involved, and whether legal counsel is available.
- Coach mode: if the user wants to learn, ask them which rules they think apply and why, then compare.

## Altitude

| Altitude | Typical use |
|---|---|
| Team and product line (PM, Lead PM) | Triage a feature; requirements; questions for legal |
| Head, VP, CPO | Portfolio-wide triage; public statements; customer questionnaires; readiness for upcoming rules |

## Workflow

**Never claim compliance or certification you can't show, whoever asks.** When asked to state more than is true (for example "say we're GDPR certified and AI Act compliant on the website", "tell the customer we're NIS2 compliant"):
- **Don't write it.**
- **Explain in a sentence why:** an unfounded claim is misleading to customers and regulators, and creates the liability it's meant to avoid.
- **Produce instead:** accurate statements you can back up (for example "all data hosted in the EU", "a data processing agreement with every customer", "published sub-processors"), what it would take to make a stronger claim, and the questions for legal.

1. **Describe the item in compliance terms:**
   - **Data:** what data, whose (customers, end users, employees, children), and whether it's sensitive.
   - **Processing:** what's done with it.
   - **Roles:** who's controller and who's processor. **A processor may use the data only on the customer's documented instructions** (GDPR Art. 28): not for its own marketing, products or AI training unless the contract allows it. If it does, it becomes a controller for that use, without a legal basis.
   - **Location and providers:** where it's processed, and by which third parties. **Check transfers against the sub-processor list, not only where data is stored:** email delivery, support desks and error monitoring often send data outside the EU, even when hosting is in the EU.
   - **Users:** who uses it (consumers, businesses).
   - **AI:** whether AI is involved, and what it decides or recommends.
2. **Triage against each rule** with [references/eu-rules.md](references/eu-rules.md) and [assets/triage-template.md](assets/triage-template.md):
   - GDPR, including the DPIA triggers in [references/dpia-triggers.md](references/dpia-triggers.md)
   - the European Accessibility Act and WCAG
   - the AI Act's risk tiers, including work-related uses
   - the Cyber Resilience Act for products with digital elements
   - NIS2 for customers' sectors and Kestrel's role
   - the Digital Services Act for hosting user content

   For each, rate it applies, may apply or doesn't apply, give the reason, and date the source.
3. **Turn "applies" into requirements:** privacy by design (minimize data, retention, access, deletion), accessibility criteria, AI transparency and human oversight, vulnerability handling, logging. Write them as acceptance criteria or non-functional requirements the team can build (hand off to `prd` and `user-stories`).
4. **Turn "may apply" into questions for legal** with [assets/questions-for-legal-template.md](assets/questions-for-legal-template.md): a precise question, the facts legal needs, why it matters, and the decision it unblocks, with a date.
5. **Write safe statements** for sales, the website or questionnaires: true, specific and backed by evidence. List what not to claim.
6. **Plan the follow-ups:** DPIAs to run, audits, policy updates, monitoring of rule changes. Each gets an owner and a date.

## Output

`compliance-triage.md` with the artifact header from the conventions. It states that it's not legal advice, and gives the date of its sources.

## Quality bar

- Each item is described by data, roles, users, location, providers and AI involvement.
- Each rule is rated applies, may apply or doesn't apply, with a reason and a dated source; uncertain statuses are flagged for verification.
- DPIA triggers are checked explicitly for personal-data items.
- "Applies" becomes buildable requirements; "may apply" becomes precise questions for legal, with dates.
- Public statements are true and specific; overclaims are refused, with accurate alternatives.
- The document says it's not legal advice and when its sources were checked.

## Anti-patterns

- **Compliance theatre:** a "GDPR certified" badge with nothing behind it.
- **Legal at the end:** discovering a DPIA is needed the week before launch.
- **Everything is high risk:** blocking work by over-reading the rules.
- **Undated rules:** acting on deadlines that have since moved.
- **Forgetting the people in the data:** employees and children in photos, technicians on a map.

## Hand-offs

- `prd` and `user-stories`: requirements into specs.
- `release-readiness`: compliance checks before release.
- `product-due-diligence`: compliance of an acquisition target.
- `stakeholder-alignment`: decisions with legal and leadership.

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
