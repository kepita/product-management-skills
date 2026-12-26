<!-- Fictional Confluence export. Space: ENG · Page: Public API: state of play · Owner: Yusuf Demir (principal engineer) · Last updated: Mon 18 Jan 2027 -->

# Public API: state of play

> Fictional test data.

## Versions
- **v1** (2021): REST, API keys, 600 requests a minute per key. 64 integrators still call it (some also call v2). No deprecation date announced.
- **v2** (2025): REST, OAuth 2.0 with scopes, webhooks. 81 integrators. Changes since v2.0 are additive, except the removal of `technician_name` from visit webhooks in 4.2.0 (16 Dec 2026) with 30 days' notice, given on 1 Dec: the field went away before the notice ended. Three integrators broke; one (a Climatech ERP integration) was down for two days.

## Who integrates
About 140 integrators: customers' own developers (ERP, CRM, data warehouse), implementation partners, and two marketplace apps.

## What we promise today
- No published SLA or SLO for the API. Enterprise customers' 99.9% SLA covers Dispatch and the Portal, and doesn't mention the API.
- No written versioning or deprecation policy. The 30-day notice came from an email template.
- Docs: an OpenAPI file for v2; v1 is documented in an old PDF. The changelog is a Confluence page.

## Top complaints (developer survey, Nov 2026, n = 37; support tickets)
1. Breaking changes without enough notice (17 of 37).
2. `GET /v2/schedules/{date}` is slow for large schedules.
3. No sandbox data that looks like real schedules.
4. v1's `PUT /visits/{id}` returns 200 when an update is rejected.
5. No way to know which version an endpoint is on from the docs.
