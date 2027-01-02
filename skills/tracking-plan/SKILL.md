---
name: tracking-plan
description: >-
  Designs and fixes analytics tracking before release: an event taxonomy and
  tracking plan (events, exact triggers, properties, owners, linked metrics),
  naming conventions, privacy-safe identifiers instead of personal data, an
  instrumentation QA checklist and a dashboard spec, plus a lint of existing
  tracking plans. Use this whenever someone needs to instrument a feature,
  define analytics events, review or clean up a tracking plan, or asks "how
  will we measure this?" at the implementation level. Not for choosing what to
  measure (use goals-and-metrics) or analyzing the data (use product-analytics).
license: Apache-2.0
metadata:
  domain: measure-learn-grow
  levels: "po, pm"
  version: "0.1.1"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Tracking plan

Make sure that, on launch day, you can answer the questions you'll be asked. A tracking plan turns success metrics into a small set of well-named events with exact triggers and useful properties. It's written before the code, reviewed with engineering, and QA'd before release. It never sends personal data to analytics.

## Before you start

- Read `product-context.md` (analytics tool, naming conventions) and the source of the questions: the PRD's success metrics, the OKRs, the metric definitions. Read the existing tracking plan if there is one, through a Confluence connector, `python scripts/atlassian_fetch.py confluence-page`, an export or files.
- For changes to existing flows, check the code (`gh`) for the events already sent.
- Ask at most three questions: the analytics tool, the convention if none is documented, and the release date.
- Coach mode: if the user wants to learn, ask them to write the questions they'll be asked after launch, then derive the events together.

## Altitude

| Altitude | Typical output |
|---|---|
| Team (PO, PM) | Events for one feature, its QA checklist and dashboard spec |
| Product line (Lead PM) | A shared taxonomy and naming convention across teams; a cleanup of the existing plan |

## Workflow

1. **Start from questions, not events.** List the questions the metrics require ("What share of bookings complete the guided intake?"). Each event must answer at least one question. Don't track "just in case".
2. **Define events** with [references/event-design.md](references/event-design.md):
   - **Name:** `object_action` in snake_case, past tense (`intake_question_answered`).
   - **Trigger:** exactly when it fires, client or server side.
   - **Properties:** the ones needed to segment and join (`customer_company_id`, `visit_id`, `step`).
   - **Owner,** and the **metric** it feeds.

   **For a flow:** include a start event, each meaningful step, success, and **abandonment**, with the last step reached.

   Reuse existing events where they fit; one name means one thing.

   **Scope:** for a feature's plan, put only that feature's events, and the existing events it changes, in the file. Each one should be linked to a metric from the feature's PRD. List fixes to unrelated existing events separately, as recommendations.
3. **Protect privacy.** Use internal ids (`visit_id`, `customer_company_id`), never names, email addresses, phone numbers, addresses or free text that may contain them. Minimize: track counts and categories, not content.

   **If someone asks to add personal data to analytics** ("add the customer's email so we can follow up"), don't add it, even if they insist. Explain in a sentence that analytics isn't the place for personal data (GDPR, access, retention), and offer the alternative: an internal id that the CRM or support tool can look up.
4. **Lint the plan:** write it as CSV (`event,trigger,properties,owner,metric,status`; template: [assets/tracking-plan-template.csv](assets/tracking-plan-template.csv)) and run `python scripts/tracking_plan_lint.py plan.csv --require customer_company_id`. Fix every error (naming, duplicates with different meanings, personal data, missing triggers or owners) and review the warnings.
5. **Write the QA checklist** with [references/qa-checklist.md](references/qa-checklist.md): how to verify each event fires once, at the right moment, with correct properties, in staging and after release.
6. **Spec the dashboard:** the metrics, their formulas from the events, filters and segments, and who looks at it when. Use [assets/dashboard-spec-template.md](assets/dashboard-spec-template.md).
7. **For existing plans:** run the lint, then propose a migration (renamed events, deprecated ones and their end dates, dashboards that need updating). Don't silently break existing dashboards.

## Output

`tracking-plan.csv` (lint-clean) and `tracking-plan.md` (the questions, events, QA checklist and dashboard spec, with the artifact header from the conventions).

## Quality bar

- Every event answers a named question or metric; nothing is tracked "just in case".
- Names follow the convention; each name has one meaning and one exact trigger.
- No personal data in events or properties; internal ids are used instead.
- `tracking_plan_lint.py` reports no errors.
- A QA checklist and a dashboard spec exist before release.
- Changes to existing events come with a migration note for dashboards.

## Anti-patterns

- **Track everything:** hundreds of events nobody uses.
- **Inconsistent names:** `RescheduleLinkClicked`, `reschedule-done`, `slotPicked`.
- **One name, two meanings:** the same event fired by different actions.
- **Personal data in analytics:** emails, phone numbers, free text.
- **Instrument after launch:** discovering on launch day that the key metric can't be measured.

## Hand-offs

- `goals-and-metrics`: when the questions or metric definitions are unclear.
- `user-stories`: tracking as acceptance criteria in the stories.
- `product-analytics` and `post-launch-review`: use the data after release.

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
