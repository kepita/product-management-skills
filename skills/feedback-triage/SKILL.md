---
name: feedback-triage
description: >-
  Turns the stream of customer feedback (support tickets, NPS comments, sales
  notes, app reviews, community posts) into a deduplicated, tagged and
  quantified inventory: what customers ask for, how many and which customers,
  how much ARR, which segments, whether it's growing, what's already fixed or
  in Jira, and close-the-loop replies. Use this whenever someone wants to make
  sense of feedback or tickets, asks "what are customers asking for?", prepares
  a monthly voice-of-the-customer review, or needs to tell customers what
  happened to their requests. Not for synthesizing a research study (use
  research-synthesis) or ranking initiatives (use prioritization).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "po, pm, lead, head"
  version: "0.1.0"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# Feedback triage

Make the constant flow of feedback useful: group it into a small set of clear topics, count it properly (items, customers, ARR, segments, trend), connect it to what's already planned, fixed or known in Jira, and close the loop with the customers who asked. Volume alone misleads, so count who is asking and how much is at stake.

## Before you start

- Read `product-context.md`: segments, strategy, Jira project and how feedback flows in.
- Get the feedback through the first route that works:
  - a connector to the support or CRM tool
  - an export (CSV with id, date, source, customer, segment, ARR, text)
  - pasted text
- Get the related Jira issues through a connector, `python scripts/atlassian_fetch.py jira-search` or an export. You need them to see what's already known, planned or fixed.
- Ask at most three questions, only if needed: the period, the audience (team triage or a leadership review), and any existing tag list.
- Coach mode: if the user wants to learn, ask them to tag ten items first, then compare and refine the tags together.

## Altitude

| Altitude | Use | Output |
|---|---|---|
| Team (PO, PM) | Weekly triage for one product area | Tagged items linked to Jira, new issues proposed, replies to customers |
| Product line (Lead PM, Head) | Monthly voice of the customer across teams | Top themes by customers and ARR, trends, decisions needed |
| Company (VP, CPO) | Quarterly view | One page: what customers ask for most, who, what we're doing about it |

## Workflow

1. **Protect privacy.** Run the script once (step 4) or scan by eye for contact details and end-customer names in the text. Redact them in anything you share, keeping the item ID for traceability.
2. **Tag every item** with one to three tags from a small taxonomy, using [references/taxonomy.md](references/taxonomy.md):
   - Reuse existing tags; create a new one only when no existing tag fits.
   - Tag the underlying problem, not the requested solution ("reminders not seen", not "SMS").
   - Mark bugs, how-to questions, feature requests and praise apart, because they lead to different actions.
3. **Save the tags** as a `tags` column in the CSV (separated by `;`). Keep the original columns.
4. **Count with the script:** `python scripts/feedback_stats.py feedback-tagged.csv`.
   - Per tag it reports items, distinct customers, ARR affected (each customer once), segments, sources, dates and a weekly trend.
   - It also lists untagged items, likely duplicates and items with contact details.
   - Use its numbers; don't count by hand.
5. **Connect to Jira.** For each top tag, find the matching issue or epic and its status. There are three cases:
   - **Already fixed or shipped:** these customers can be told now.
   - **Planned:** link the issue and add the new evidence to it.
   - **Unknown:** propose a new issue, in Jira-importable CSV, and create it only after the user confirms.
6. **Interpret.** Rank by impact, not volume. **The ranking follows the evidence, not who asks:** a request that isn't in the data, even from an important customer or executive, goes in a separate "requested, no data yet" line with its source and ARR, never at the top of the ranking. Explain why, and show what that customer did raise. Rank by customers and ARR affected, segment fit with the strategy, trend, and severity. A spike after a release usually means a bug. A request from a few large accounts can matter more than many small ones, and vice versa; say which applies and why.
7. **Write the report** with [assets/triage-report-template.md](assets/triage-report-template.md): the top themes with numbers, what's already handled, decisions or new issues needed, and gaps in the data.
8. **Close the loop:** draft short replies for customers whose request is fixed, shipped or decided, using [references/closing-the-loop.md](references/closing-the-loop.md). Send nothing yourself.

## Output

`feedback-triage.md` (with the artifact header from the conventions), the tagged CSV, and, if requested, a Jira-importable CSV of proposed issues and the draft customer replies.

## Quality bar

- Every item is tagged, or explicitly listed as untagged with the reason.
- Numbers (items, customers, ARR, trend) come from the script, and each customer's ARR is counted once.
- Top themes are linked to Jira status: fixed, planned, or new.
- Feedback about things already fixed or shipped is called out, with the customers to tell.
- Tags describe problems, not solutions; bugs, questions, requests and praise are separated.
- Contact details and end-customer names are redacted in anything shared.
- The report says what the data can't tell (one source dominates, missing ARR, a short period).
- Rankings are never changed on request without evidence; unsupported requests appear separately as "requested, no data yet".
- **Exec views** (company altitude): the headline plus a table of at most five themes and two or three decisions; about 350 words. Detail goes in an appendix.

## Anti-patterns

- **Loudest voice wins:** ranking by the number of tickets without looking at who is asking.
- **Solution tags:** "add SMS" instead of "reminders not seen". It hides other ways to solve it.
- **Tag sprawl:** fifty tags that each hold one item.
- **Black hole:** collecting feedback without ever telling customers what happened.
- **Double counting:** the same customer's five tickets counted as five customers.
- **Missing the fix:** reporting complaints about something that already shipped.

## Hand-offs

- `research-synthesis`: when a theme needs deeper understanding through interviews.
- `prioritization`: to rank the resulting opportunities.
- `stakeholder-update`: to report the voice of the customer.
- `user-stories`: to turn confirmed problems into backlog items.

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
