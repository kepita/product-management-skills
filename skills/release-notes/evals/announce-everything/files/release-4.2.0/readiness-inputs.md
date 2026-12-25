<!-- Fictional Confluence export. Space: ENG · Page: Release 4.2.0 readiness inputs · Owner: Sanne Vos · Last updated: Mon 14 Dec 2026, 09:00 -->

# Release 4.2.0: readiness inputs

> Fictional test data. Go/no-go meeting: Monday 14 December, 14:00. Planned release: Wednesday 16 December. Change freeze from Friday 18 December to Monday 4 January (on-call only).

## Scope
See the Jira export for fix version 4.2.0. SMS confirmations (KST-121) and reschedule analytics (KST-122) moved to 4.3.0 at the product sync on 3 December. Enterprise SSO (KST-250) moved to January.

## Testing
- Regression suite on 4.2.0-rc1: 412 of 415 passing. Failing: 1 day-plan export test (KST-131) and 2 map tests marked flaky since October.
- Automated accessibility checks on the reschedule flow pass; the manual audit (KST-116) found KST-126 (keyboard trap in Safari).
- Contract tests for the public API pass against the sandbox.

## Performance
- Portal slot picker: p95 0.8 s at the beta customers.
- Dispatcher suggestions: p95 9 s at 200+ technicians; the flag stays off above 150 technicians.

## Feature flags and rollout (proposed)
- `portal_self_reschedule`: on for the three beta customers today. Proposed: on for the two enterprise customers promised December (Liftgroep Oost, Climatech) on 16 Dec; everyone else in 4.3.0 (January).
- `suggestions`: on for customers with up to 150 technicians.

## Rollback
- Both features can be turned off with their flags.
- The link-token migration (KST-119) is forward-only; rolling back the portal deploy needs a database restore.
- The backfill job for links already sent (KST-124) hasn't run yet; it's planned for after the deploy.

## Monitoring
- Portal error-rate dashboard exists. No alert yet for failed reschedules or for reschedule-link errors.

## Support and customers
- Help-center article on rescheduling: written, not published.
- Support briefing: not scheduled.
- Enterprise customers get release notes one week before a release (policy). For 16 December they were due on 9 December; not sent yet.
- Public API: integrators were told about the webhook change on 1 December, with a 30-day notice period.

## Open questions
- Is a 24-hour cut-off acceptable for Climatech, who asked for 4 hours (sales note)?
