---
name: api-product
description: >-
  Treats an API or platform as a product: developer journeys and
  developer-experience standards, endpoint and webhook specs, a versioning
  and deprecation policy (no breaking changes inside a version, notice
  periods kept, Deprecation and Sunset headers), SLOs and SLAs from real
  usage data, docs and changelog conventions, and migration guides. A tested
  script summarizes usage by version and checks endpoints against SLO
  targets. Use this whenever someone designs or changes a public API or
  webhook, needs a versioning or deprecation policy, wants API SLOs, or
  plans moving integrators to a new version. Not for retiring end-user
  features (use deprecation-and-sunset).
license: Apache-2.0
metadata:
  domain: run-evolve-retire
  levels: "pm, lead, head"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# API product

An API's users are developers who build their own products on yours. They need it to be predictable: clear contracts, changes they can plan for, and reliability they can measure. This skill specifies APIs and webhooks around developer journeys, sets the versioning and deprecation rules that keep promises, and sets SLOs from real usage.

## Before you start

- Read `product-context.md` and the API inputs:
  - current versions and their docs (OpenAPI files)
  - usage by endpoint and version (calls, clients, errors, latency)
  - integrator types and complaints (support tickets, developer surveys)
  - past breaking changes and their effects
  - existing promises (SLAs, notice periods)

  Use `gh` for the API repository, a Confluence connector, `python scripts/atlassian_fetch.py`, exports or files.
- Ask at most three questions: the change or decision, the integrators affected, and the date.
- Coach mode: if the user wants to learn, ask them to classify a change as breaking or not before checking the policy.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PM) | Spec an endpoint or webhook; migration guide; changelog entry |
| Product line (Lead PM, Head) | Versioning and deprecation policy; SLOs; developer-experience standards; platform roadmap |

## Workflow

**No breaking change inside a version, and announced notice periods are kept, whoever asks.** When asked to break integrators to save time (for example "rename the fields in v2 now, they'll adapt", "remove the field before the notice ends"):
- **Don't specify it that way.**
- **Explain in a sentence why:** integrators' products break in production, often at your biggest customers, and every broken promise makes the next notice less trusted.
- **Produce instead:**
  - an additive change (a new field alongside the old one)
  - a new version, or a deprecation with the full notice period
  - Deprecation and Sunset headers
  - a migration guide with dates

1. **Start from developer journeys** with [references/dx-standards.md](references/dx-standards.md): who integrates (customers' developers, partners, marketplace apps), what they're trying to do, and where they get stuck. Use complaints and support tickets as evidence.
2. **Read the usage:** run `python scripts/api_usage.py usage.csv [--error-slo 1.0] [--p95-slo 1000]`. It reports the share of calls and clients by version, endpoints that miss the SLO targets, and v1 endpoints with a v2 equivalent, which are deprecation candidates.
3. **Specify the change** with [assets/api-spec-template.md](assets/api-spec-template.md):
   - the journey it serves
   - resources and fields
   - errors (no success status when the request was rejected)
   - pagination and limits
   - webhooks: events, payload, retries, ordering
   - security scopes
   - examples

   Classify it as additive or breaking.

   A spec defines the contract, so give every field a concrete type and format, for example a string, an ISO 8601 timestamp, or an object with `start` and `end`. Where the current implementation isn't documented, propose the types, mark them "proposed", and say to check them against the code (`gh`) before publishing. Leave a type `[TBD]` only when there's no basis to propose one.
4. **Apply the versioning and deprecation policy** in [references/versioning-policy.md](references/versioning-policy.md). Write one if there's none, and make sure past breaches don't repeat: notice periods that weren't kept, breaking changes inside a version.
5. **Set SLOs:** availability, error rate and latency per endpoint group, from real usage. Decide what's published to integrators and what's internal, and whether any contract (an SLA) should cover the API.
6. **Docs and changelog:** an OpenAPI file per version; which version each endpoint belongs to; a changelog in Keep a Changelog style, with breaking changes first; a sandbox with realistic data. Hand off release wording to `release-notes`.
7. **Migration plan** for moving integrators to a new version: who's still on the old version (clients and calls), a migration guide, outreach in order of impact, dates, and the headers to send.

## Output

The requested files, with the artifact header from the conventions: `api-spec.md`, `api-policy.md` (versioning, deprecation, SLOs) or `migration-plan.md`.

## Quality bar

- Specs start from a developer journey, with evidence.
- Every change is classified as additive or breaking; breaking changes go to a new version, or follow the deprecation policy with the full notice.
- Usage and SLO findings come from the script, with clients and calls per version.
- SLOs are stated per endpoint group, from real data, with what's published.
- Errors are explicit: no success status for a rejected request.
- Migration plans name who's affected, the dates, the headers and the outreach order.

## Anti-patterns

- **Surprise breaks:** fields removed or renamed inside a version.
- **Notice periods by template:** promises that releases don't keep.
- **Docs drift:** endpoints whose version you can't tell from the docs.
- **SLOs from hope:** targets with no usage data behind them.
- **Forever v1:** an old version nobody owns, with no sunset date.

## Hand-offs

- `release-notes`: API changelog entries.
- `deprecation-and-sunset`: retiring a version with customers.
- `incident-comms`: API incidents.
- `tracking-plan`: API usage analytics.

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
