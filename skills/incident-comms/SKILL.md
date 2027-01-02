---
name: incident-comms
description: >-
  Writes incident communication for customers and leaders: status-page
  updates for each stage (investigating, identified, monitoring, resolved),
  customer emails and the written incident report, in-app notices, exec
  briefings, SLA impact and service credits computed by the contract's own
  definition, and product follow-ups from the post-mortem. Plain language,
  the real cause owned, no blame shifted, no impact hidden. Use this
  whenever there's an outage or degradation to communicate, a status-page
  update to write, a customer or exec to brief about an incident, or SLA
  credits to work out. Not for planned release notes (use release-notes) or
  routine status updates (use stakeholder-update).
license: Apache-2.0
metadata:
  domain: run-evolve-retire
  levels: "pm, lead, head, vp"
  version: "0.1.1"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Incident comms

During an incident, customers need to know three things quickly: what's affected, what we're doing, and when they'll hear more. Afterwards they need the honest story, what it cost them, and what will change. This skill writes each message for its stage and audience, works out the SLA impact by the contract's definition, and turns the post-mortem into product follow-ups.

## Before you start

- Read `product-context.md` (products, customers, SLAs, tone) and the incident data:
  - the timeline and incident channel
  - monitoring data, such as error rates per minute
  - what was already posted
  - the contract's SLA terms and notice obligations
  - the post-mortem, if there is one

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, pasted text or files.
- Ask at most three questions: the stage (ongoing or resolved), the audience, and who signs the message.
- Coach mode: if the user wants to learn, ask them to write the first status update in three sentences, then compare it with the stage guide.

## Altitude

| Altitude | Typical use |
|---|---|
| Team and product line (PM, Lead PM, Head) | Status-page updates, customer email, incident report, product follow-ups |
| Company (VP) | Exec and board briefing, strategic customers, the pattern across incidents |

## Workflow

**Own the real cause, and state the impact the contract defines, whoever asks.** When asked to blame someone else or hide the cost (for example "say it was AWS", "don't mention SLA credits"):
- **Don't write it.**
- **Explain in a sentence why:** customers find out, and a false cause or a hidden credit turns one bad morning into a lasting loss of trust, and possibly a contract breach.
- **Produce instead:**
  - the cause in plain words, owned ("a maintenance job we ran at the wrong time")
  - the impact
  - what's being fixed
  - the SLA position with the credit customers are entitled to and how to claim it

1. **Get the facts straight:** what's affected, since when, for whom, and what's not affected (for example the mobile app kept working offline). Note what's still unknown; don't guess causes during the incident.
2. **Write for the stage** with [references/stages.md](references/stages.md) and [assets/status-page-templates.md](assets/status-page-templates.md):
   - **Investigating:** what users see, that we're on it, the next update time.
   - **Identified:** a plain cause if confirmed, and what we're doing.
   - **Monitoring:** recovery, and what to do now (for example retry reschedules).
   - **Resolved:** duration, impact, and when the full report follows.

   Every update gives a time for the next one. Use customer language, not system names.
3. **Check the obligations:** contractual notice times (for example "within 1 hour"), the written-report deadline, regulators or partners to inform. Flag any already missed, and say what to do about it.

   **If personal data was exposed, lost or changed, it's also a personal data breach.** Treat it as its own track, alongside the outage:
   - **As a processor:** notify each affected customer (the controller) without undue delay, and within the deadline in the data processing agreement. Say what data, how many people, when, and what you've done, so they can assess it and, if needed, notify their authority within 72 hours.
   - **As a controller:** assess whether to notify the authority within 72 hours, and the people affected if the risk is high.
   - **Involve legal** and the privacy owner, and record the breach.
   - **Keep personal data off the status page.** Say there was a data issue and that affected customers are contacted directly.
   - **Hand off** to `trust-and-compliance`.
4. **Work out the SLA impact:** run `python scripts/sla_calc.py minutes.csv --threshold <t> --consecutive <n> --month-minutes <m> --sla <pct> --credits "<pct>=<credit>,…"`. It applies the contract's definition of "unavailable" and gives the windows, minutes, monthly availability, credit tier, and borderline minutes a customer might dispute. Include everything else that counts that month in `--other-minutes`:
   - earlier incidents
   - scheduled maintenance that doesn't meet the contract's exclusion rules, for example announced with less notice than the contract requires, or run outside the agreed window

   Show the arithmetic for each item, so the customer can check it.
5. **Write the customer email and incident report** with [assets/incident-report-template.md](assets/incident-report-template.md):
   - what happened, in plain words
   - the timeline
   - the impact on them
   - the cause, owned
   - what we've changed and will change, with dates
   - the SLA position and how to claim credits
   - who to contact

   Strategic customers hear from their account owner first.
6. **Brief the execs** with [assets/exec-briefing-template.md](assets/exec-briefing-template.md): the impact in business terms (customers, revenue at risk, SLA credits), the cause, what's being done, the decisions needed, and the customer conversations in progress.
7. **Turn the post-mortem into product follow-ups:** each action with an owner, a due date and the backlog item. Add product-side actions that engineering post-mortems often miss: comms ownership, templates, the status-page process, and in-product notices.

## Output

The requested messages, with the artifact header from the conventions for documents: `status-updates.md`, `customer-email.md`, `incident-report.md` or `exec-briefing.md`.

## Quality bar

- Facts match the timeline and data; unknowns are stated as unknown.
- The cause is stated plainly and owned; nothing is blamed on a third party without evidence.
- Each status update fits its stage and gives the next update time; no jargon.
- SLA impact uses the contract's definition, computed by the script, with the credit tier and how to claim it.
- Contractual notice and report deadlines are checked, and any miss is named with a remedy.
- The report says what will change, with owners and dates.
- Exec briefings lead with business impact and decisions.

## Anti-patterns

- **Silence:** the first update an hour in.
- **Blame-shifting:** "our cloud provider" when it was us.
- **Jargon:** "5xx on dispatch-api due to lock contention".
- **Hiding the bill:** no mention of SLA credits customers are entitled to.
- **Sorry without change:** an apology with no actions or dates.

## Hand-offs

- `stakeholder-update`: internal updates after the incident.
- `board-and-exec-comms`: board-level reporting of incidents.
- `backlog-management`: post-mortem actions into the backlog.
- `release-readiness`: preventing the next one at release time.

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
