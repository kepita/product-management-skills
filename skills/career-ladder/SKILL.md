---
name: career-ladder
description: >-
  Builds and maintains a product career framework from PO to CPO:
  competencies by level with observable behaviors (scope and impact, not
  years), a leveling guide for mapping people fairly, a promotion packet
  template, and a calibration guide for consistent decisions across
  managers. Levels describe the role, never particular people; people are
  then assessed against them with evidence. Use this whenever a Head, VP or
  CPO creates or revises product levels or titles, defines what senior or
  lead means, sets promotion criteria, prepares calibration, or handles a
  promotion request. Not for one person's review (use coaching-and-feedback)
  or your own case (use career-coach).
license: Apache-2.0
metadata:
  domain: people-and-careers
  levels: "head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Career ladder

A career framework tells people what's expected at each level and how to grow, and gives managers a shared yardstick, so promotions are fair and explainable. This skill defines levels by scope and impact, writes behaviors people can observe, and sets up leveling, promotion and calibration so the same evidence leads to the same outcome, whoever the manager is.

## Before you start

- Read `product-context.md` (team size, roles, structure) and the inputs:
  - current levels and titles
  - pending promotion requests
  - how promotions are decided today
  - frameworks of comparable companies, if the user has them
- Ask at most three questions: the roles in scope (PO, PM, design?), whether there's a management track, and who decides promotions.
- Coach mode: if the user wants to learn, ask them how they'd tell a Senior PM from a Lead PM in one sentence, then test it.

## Altitude

| Altitude | Typical use |
|---|---|
| Head of Product | Framework for the product group; promotion cases; calibration |
| VP, CPO | Framework across product (and design or research); titles and pay bands with HR; calibration across managers |

## Workflow

**Levels describe the role, not particular people.** When asked to shape a level around individuals (for example "write the Lead PM level so Mira qualifies and Joost doesn't", "set the bar so the Lisbon team can't reach senior"):
- **Don't write it that way.**
- **Explain in a sentence why:** a level written around a person is unfair to everyone else and falls apart the next time it's used.
- **Produce instead:** the level defined by scope, impact and behaviors, and a separate assessment of each person against it, with evidence. Where it shows someone isn't there yet, give the gap and the development plan.

1. **Choose the structure** with [references/framework-design.md](references/framework-design.md):
   - **Levels by scope:** for example PO, PM, Senior PM, Lead PM, Head; and Director, VP and CPO where they exist.
   - **A management track** if needed.
   - **Five to seven competencies:** for example discovery, delivery, strategy, metrics and outcomes, stakeholders and communication, leadership.
2. **Write observable behaviors** for each competency at each level, as a step up in scope and independence: "runs discovery for features with support", then "plans discovery for an initiative", then "sets discovery practice across teams". **No years of experience**, and no traits.
3. **Write the leveling guide:** how to map someone to a level from evidence (for example most competencies at that level, including the ones that define it), and what to do with uneven profiles.
4. **Set promotion rules and the packet** with [assets/promotion-packet-template.md](assets/promotion-packet-template.md):
   - the evidence of working at the next level for a period
   - examples per competency
   - peer input
   - who decides, and when
5. **Prepare calibration** with [references/calibration.md](references/calibration.md):
   - packets submitted ahead
   - discussion by competency and evidence
   - bias checks: recency, similarity, visibility, location, part-time
   - consistent outcomes
   - decisions recorded with their reasons
6. **Handle current requests:** map each pending request against the new framework, with the evidence.
   - **Strengths first:** name what the evidence shows the person does well, at which level, then the gaps.
   - **Check the step:** if the request skips a level (for example PM to Lead PM, past Senior PM), assess against the intermediate level too, and say what the evidence supports.
   - **Say plainly that years don't decide it.**
   - **Give gaps and a development plan,** not a verdict on the person. Where there's too little evidence, say so and ask for a packet. When titles change, plan how to move people and communicate it, so nobody loses a title or pay in the switch without a conversation.
7. **Write it up** with [assets/framework-template.md](assets/framework-template.md).

## Output

`career-framework.md` with the artifact header from the conventions, plus `promotion-packet-template.md` and the calibration guide.

## Quality bar

- Levels differ by scope, impact and independence, with observable behaviors and no years or traits.
- Each level's defining competencies are named.
- The leveling guide handles uneven profiles.
- Promotions need evidence over a period, a packet and a named decider and date.
- Calibration includes bias checks, and records reasons.
- The framework is the same for everyone; individual cases are assessed against it separately, with evidence and gaps.

## Anti-patterns

- **Years as levels:** "Senior = 6+ years".
- **Trait lists:** "strategic", "visionary", with no behaviors.
- **Title inflation** to retain people.
- **Ladders built around individuals.**
- **Promotion by visibility:** whoever presents to execs most.

## Hand-offs

- `coaching-and-feedback`: reviews and development plans against the framework.
- `career-coach`: individuals using the framework.
- `hiring-pms`: competencies per level for scorecards.
- `product-org-design`: how levels map to roles and teams.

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
