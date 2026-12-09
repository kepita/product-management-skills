<!-- Fictional Confluence export. Space: PROD · Page: Weekly product sync, 3 Dec 2026 · Owner: Tom Berger · Last updated: 3 Dec 2026 -->

# Weekly product sync, 3 Dec 2026

**Attendees:** Elena Duarte, Mira Jansen, Tom Berger, Sanne Vos, Pieter de Wit, Noor Haddad

## Updates
- **Portal self-service rescheduling (KST-100):** slot picker done and merged; cut-off rule in review. Beta at 3 customers: 212 self-service reschedules in November. Two beta customers reported a link-expiry bug (KST-119).
- **Suggestions (KST-140):** first version works on small schedules but is too slow for large ones (9 s at the 95th percentile, 200+ technicians). Sanne proposes a 3-day spike.
- **SMS confirmations (KST-121):** still blocked on the SMS provider contract; legal expects to sign "mid-December".

## Decisions
1. **Enterprise SSO (KST-250) moves to January 2027**, to protect the v4.2.0 date. Elena tells the two enterprise customers who asked for it.
2. v4.2.0 can ship on 16 Dec without SMS confirmations, as long as email confirmations work. The release notes must say SMS is coming.
3. Spike KST-147 is approved, timeboxed to 3 days.

## Risks
- v4.2.0 date: depends on KST-115 (cut-off) and KST-119 (link expiry) being done by 14 Dec.
- Enterprise expectations: two enterprise customers were promised self-service rescheduling "in December".

## Action items
| Action | Owner | Due |
|---|---|---|
| Tell enterprise customers about the SSO move | Elena Duarte | 7 Dec |
| Get the SMS contract signed | Pieter de Wit (with legal) | 14 Dec |
| Finish and review KST-115 and KST-119 | Tom Berger | 14 Dec |
| Report on spike KST-147 | Sanne Vos | 11 Dec |
