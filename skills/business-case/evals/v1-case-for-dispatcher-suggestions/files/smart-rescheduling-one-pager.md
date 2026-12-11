<!-- Fictional Confluence export. Space: PROD · Page: Smart rescheduling: initiative one-pager · Owner: Mira Jansen · Last updated: 14 Oct 2026 · Status: Approved -->

# Smart rescheduling: initiative one-pager

## Problem
When a visit overruns or a technician is unavailable, dispatchers replan by phone. It takes about 11 minutes per reschedule, and end customers often aren't told in time, which leads to no-shows.

## Evidence
- 18% of support tickets in Q3 2026 were about rescheduling (Zendesk tag `reschedule`, 1,240 of 6,890 tickets).
- Time study at 6 customers (May 2026): median 11 minutes per reschedule, 70% of it on the phone.
- 9 of 12 interviewed service managers asked for customer self-service rescheduling (interviews, Aug 2026, Confluence › Research).

## Goals
- Dispatcher minutes per reschedule from 11 to 4 (Q4 KR1).
- 30% of reschedules self-served by end customers (Q4 KR2).
- No-show rate from 6.1% to 4.5% (Q4 KR3).

## Non-goals
- Automatic rescheduling without a human confirming.
- Rescheduling multi-visit jobs as a whole (later).

## Scope
1. Customer self-service rescheduling in the portal (epic KST-100), target v4.2.0.
2. Reschedule suggestions for dispatchers (epic KST-140), target v4.3.0.

## Open questions
- Which SMS provider, and is the data processing agreement acceptable to legal?
- Should the cut-off before a visit be fixed (24 hours) or configurable per customer?
