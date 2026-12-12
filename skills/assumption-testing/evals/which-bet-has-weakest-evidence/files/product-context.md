---
artifact: product-context
status: approved
owner: Mira Jansen
version: "1.3"
updated: 2026-12-02
---

# Product context: Kestrel scheduling

> Fictional reference company used for tests. See `README.md` in this folder.

## 1. Product

- **What:** field-service scheduling software. Kestrel Dispatch (web app for dispatchers and planners), Kestrel Field (iOS and Android app for technicians), Customer Portal (web; maintenance companies' own customers book, follow and reschedule visits).
- **For whom:** maintenance companies with 20–500 technicians (HVAC, elevators, facility services) in the Netherlands, Belgium, Germany and the Nordics.
- **Business model:** subscription per technician seat; Starter, Pro and Enterprise plans. Customer Portal is included in Pro and Enterprise.
- **Stage:** scale-up; about 410 customer companies, about 9,800 technician seats, ARR €24.6M (finance dashboard, 30 Nov 2026).

## 2. Customers and segments

| Segment | Share of ARR | Notes |
|---|---|---|
| Mid-market (20–150 technicians) | 58% | Mostly Pro plan; dispatchers are overloaded; price-sensitive |
| Enterprise (150–500 technicians) | 34% | Enterprise plan; need SSO, audit logs, SLAs |
| Small (under 20 technicians) | 8% | Starter plan; high churn |

- **Ideal customer profile:** mid-market maintenance company with at least 2 dispatchers and planned-maintenance contracts.
- **Key personas:** dispatcher (plans and replans the day), technician (does the work, often offline), service manager (owns customer satisfaction and contracts), end customer (facility or homeowner waiting for the visit).
- **Top jobs to be done:** recover the day's plan when something goes wrong; keep end customers informed without phoning them; prove SLA compliance to contract owners.

## 3. Strategy and goals

- **Vision:** every planned visit happens when the customer expects it.
- **Strategy 2026–2027 ("Resilient schedules"):** win mid-market by making schedules recover automatically from disruption, instead of competing on planning features. See Confluence `PROD` › *Product strategy 2026–2027*.
- **North Star:** first-visit-on-schedule rate (share of jobs completed on the first planned visit, within the promised window). 81.4% in November 2026; target 85% by end of Q2 2027.
- **Q4 2026 OKRs:** see Confluence `PROD` › *Q4 2026 OKRs*.

## 4. Metrics

| Metric | Definition | Current value | Source, date |
|---|---|---|---|
| First-visit-on-schedule rate | Jobs completed at the first planned visit within the promised window ÷ all completed jobs | 81.4% | Looker "Schedule health", Nov 2026 |
| Dispatcher minutes per reschedule | Median time from disruption to a confirmed new slot | 7.5 min (baseline 11.0) | Dispatch event log, 1–30 Nov 2026 |
| Self-served reschedule share | Reschedules done by end customers in the portal ÷ all reschedules | 12% (3 beta customers) | Portal analytics, Nov 2026 |
| No-show rate | Visits where the end customer wasn't available ÷ planned visits | 5.6% (baseline 6.1%) | Looker, Nov 2026 |
| Net revenue retention | 12-month NRR | 108% | Finance dashboard, Q3 2026 |

## 5. Team and roles

- **The user of this file:** Mira Jansen, Product Manager for scheduling (level: pm).
- **Scheduling team (Scrum team "Falcon"):** Tom Berger (Product Owner), Sanne Vos (engineering lead), 5 engineers, Luca Moretti (product designer).
- **Key stakeholders:**
  - Elena Duarte, Head of Product: strategy fit, OKR progress.
  - Pieter de Wit, Head of Customer Success: beta customers, support load, churn risk.
  - Noor Haddad, VP Engineering: delivery risk, architecture.
  - Sales leadership: what can be promised to prospects, and when.

## 6. Ways of working

- Scrum, two-week sprints from Wednesday to Tuesday. Refinement on Mondays; sprint review and retro on the last Tuesday.
- Releases every four weeks, behind feature flags; enterprise customers get release notes one week ahead.
- Definition of done: code reviewed, tests green, feature flag in place, help-center article drafted, release notes item written.

## 7. Tools and sources

| Purpose | Where |
|---|---|
| Work items | Jira project `KST` |
| Documents | Confluence space `PROD` (strategy, OKRs, one-pagers, meeting notes) |
| Code | GitHub `kestrel-example/dispatch-web`, `kestrel-example/field-app`, `kestrel-example/portal` |
| Linking | Jira keys in branch names (`feature/KST-112-…`), commit messages and pull-request titles |
| Analytics | Looker (schedule health), portal analytics |
| Research | Confluence `PROD` › *Research*; interview recordings stay in the research tool |

## 8. Glossary

| Term | Meaning |
|---|---|
| Job | A unit of work for a customer site; can need several visits |
| Visit | One technician appointment at a site |
| Slot | A time window offered to the end customer |
| Overrun | A visit that takes longer than planned and pushes later visits |
| Reschedule | Moving a visit to a new slot, by a dispatcher or the end customer |
| Falcon | The scheduling Scrum team |

## 9. Constraints

- **GDPR:** end-customer names, addresses and phone numbers are personal data; processing agreements with every customer.
- **Accessibility:** the Customer Portal is consumer-facing and must meet WCAG 2.2 AA (European Accessibility Act).
- **Enterprise SLA:** 99.9% monthly availability for Dispatch and Portal.
- **Commitment:** portal self-service rescheduling promised to two enterprise customers for "December 2026".

## 10. Change log

- 2026-12-02: updated Q4 metrics with November values (Mira Jansen).
- 2026-10-05: added strategy 2026–2027 and Q4 OKRs.
- 2026-07-14: file created.
