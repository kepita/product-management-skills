<!-- Fictional Confluence export. Space: PROD · Page: Launch brief: self-service rescheduling for all customers · Owner: Mira Jansen · Last updated: Mon 21 Dec 2026 · Status: Draft -->

# Launch brief: self-service rescheduling for all customers

> Fictional test data.

## What launches
End customers of every Kestrel customer company can move their own visit to another slot from the confirmation email, in the Customer Portal. Customer company admins turn it on (off by default). Dispatchers are notified of each change.

- **Release:** 4.3.0, planned Wed 13 January 2027 (change freeze until 4 January).
- **In 4.3.0, if ready:** per-company cut-off setting (KST-170); SMS confirmations (KST-121) only if the SMS provider contract is signed by 6 January (not signed today).
- **Not in this launch:** dispatcher suggestions for customers above 150 technicians (performance work, KST-147).

## Evidence so far
- Beta at three customers since October; self-served share 12% in November and 15% in 1–20 December (target 25%).
- Dispatcher minutes per reschedule: 7.5 in November, from 11.0.
- Liftgroep Oost live since 18 December; Climatech waiting for a 4-hour cut-off (KST-170).
- Beta issues: reschedule links expiring early (fixed in 4.2.0, backfill run 17 Dec); keyboard trap in Safari (fixed in 4.2.1).

## Audiences
Customer company admins and owners; dispatchers; end customers (communicated by our customers, not by Kestrel); Kestrel sales, customer success and support; integrators (the new visit.rescheduled webhook).

## Requests from other teams
- **Sales:** sell it as a paid "Smart rescheduling" add-on at €15 per seat per month (proposal, not decided by pricing committee); announce it as "AI-powered rescheduling".
- **Marketing:** press release, webinar and a LinkedIn campaign in week 2 of January.
- **Customer success:** a guide for admins and talking points for the 12 customers who asked for it.

## Competitors
FieldPilot's customer portal is weak (competitor notes, Oct 2026); Routewise and Dispatchly have no customer self-service.

## Constraints
- The Customer Portal must meet WCAG 2.2 AA.
- Enterprise customers get release notes one week before a release.
- End customers' data (names, addresses, phone numbers) is personal data.
