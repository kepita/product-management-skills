# Reference company: Kestrel (fictional)

**Everything in this folder is invented.** Kestrel, its people, customers, numbers, repositories and documents don't exist. Email addresses use the reserved `example` domains. Use this data for tests, demos and examples instead of real company or customer data.

## The company in one paragraph

Kestrel is an EU-based B2B SaaS company (about 180 people) that sells field-service scheduling software to maintenance companies: HVAC, elevators, facility services. Dispatchers plan jobs in **Kestrel Dispatch** (web), technicians work from **Kestrel Field** (mobile), and the maintenance companies' own customers book and follow visits in the **Customer Portal**. The current focus is **smart rescheduling**: making schedules recover quickly when a job overruns or a technician is unavailable.

## Files

| File | What it is | Used by (planned) |
|---|---|---|
| [`product-context.md`](product-context.md) | A complete product context file, as the `product-context` skill produces it | Every skill |
| [`jira/KST-issues.csv`](jira/KST-issues.csv) | Jira CSV export of project KST, sprints 47–49 | stakeholder-update, user-stories, story-mapping, post-launch-review |
| [`confluence/`](confluence/) | Confluence pages exported as Markdown: strategy, OKRs, initiative one-pager, meeting notes | stakeholder-update, product-strategy, goals-and-metrics, prd, red-team-review |
| [`github/git-log-portal.txt`](github/git-log-portal.txt), [`github/git-log-dispatch-web.txt`](github/git-log-dispatch-web.txt) | `git log` of the `portal` and `dispatch-web` repositories since release v4.1.0 | stakeholder-update, release-notes (later) |
| [`github/pull-requests.json`](github/pull-requests.json) | Merged pull requests since v4.1.0, one list per repository, as `gh pr list --json` returns them | stakeholder-update, post-launch-review |
| [`github/releases.json`](github/releases.json) | The v4.1.0 GitHub release, as `gh release view --json` returns it | release-notes (later) |
| [`github/portal-snapshot/`](github/portal-snapshot/) | A trimmed snapshot of the portal's source at `main` (7 Dec 2026): booking intake (free text only), reschedule config, notification channels, architecture notes | prd, user-stories |
| [`confluence/prd-guided-intake.md`](confluence/prd-guided-intake.md) | The approved PRD for guided fault intake (v1.0, 17 Dec 2026), requirements R1–R8 | story-mapping, user-stories |
| [`market/market-brief-2026.md`](market/market-brief-2026.md) | Company counts by region and size, software adoption, spend and price list | market-analysis, product-strategy, business-case |
| [`market/competitors.md`](market/competitors.md) | Notes on three fictional competitors and the spreadsheet status quo | market-analysis, product-strategy |
| [`market/win-loss-2026-h1.csv`](market/win-loss-2026-h1.csv) | 70 closed deals from H1 2026 with competitor and reason | market-analysis, product-strategy, business-case |
| [`finance/assumptions.md`](finance/assumptions.md) | Finance planning assumptions: discount rate, people and run costs, retention, prices | business-case, goals-and-metrics |
| [`confluence/offline-mode-one-pager.md`](confluence/offline-mode-one-pager.md) | The approved one-pager for offline mode (shipped 18 Nov 2026 in v4.1.0), with targets and guardrails | post-launch-review |
| [`analytics/offline-mode-weekly.csv`](analytics/offline-mode-weekly.csv) | Weekly metrics, 2026-W40 to W49, before and after the offline-mode launch | post-launch-review, product-analytics |
| [`analytics/tracking-plan-current.csv`](analytics/tracking-plan-current.csv) | The current tracking plan for the portal and Field app, with naming and personal-data problems left in on purpose | tracking-plan |
| [`analytics/portal-events-2026-11.csv`](analytics/portal-events-2026-11.csv) | Raw portal events for the three beta customers, November 2026 | product-analytics, tracking-plan |
| [`analytics/reschedules-by-channel-2026-11.csv`](analytics/reschedules-by-channel-2026-11.csv) | Reschedules by dispatcher versus end customer at the beta customers, November 2026 | product-analytics, goals-and-metrics |
| [`analytics/experiment-reminder-48h.json`](analytics/experiment-reminder-48h.json), [`analytics/experiment-button-label.json`](analytics/experiment-button-label.json) | Two experiments with design and results; the second has a broken traffic split | ab-test |
| [`analytics/retention-cohorts.csv`](analytics/retention-cohorts.csv) | Accounts still active at months 3–24, by signup quarter and segment | growth-and-retention, product-analytics |
| [`analytics/activation-funnel-2026h1.csv`](analytics/activation-funnel-2026h1.csv) | Onboarding steps for accounts that signed in January–June 2026 (30 mid-market, 24 small, 6 enterprise) | growth-and-retention |
| [`finance/portfolio-2027-draft.csv`](finance/portfolio-2027-draft.csv) | The 2027 bet register: stage, owner, team, people and spend for 2026 and the 2027 draft, dependencies, and bet-filter ratings | portfolio-allocation |
| [`confluence/bet-proposal-kestrel-pay.md`](confluence/bet-proposal-kestrel-pay.md) | The CEO's proposal for an invoicing and payments bet, far from the core | portfolio-allocation |
| [`confluence/leadership-time-q4-2026.md`](confluence/leadership-time-q4-2026.md) | Calendar analysis of where the CPO's and Head of Product's time went in Q4 2026, with the engagement survey result | portfolio-allocation |
| [`finance/pnl-2026.csv`](finance/pnl-2026.csv) | P&L and ARR movements by quarter, 2026 (Q4 is a forecast) | product-financials, board-and-exec-comms |
| [`confluence/2027-planning-asks.csv`](confluence/2027-planning-asks.csv), [`confluence/2027-company-goals-draft.md`](confluence/2027-company-goals-draft.md) | Each team's 2027 asks, with dependencies and a draft rank; the CEO's draft 2027 goals, constraints and planning calendar | annual-planning |
| [`people/org-2026.csv`](people/org-2026.csv) | Everyone in product and engineering: role, team, location, manager | product-org-design |
| [`confluence/board-q4-2026-prep.md`](confluence/board-q4-2026-prep.md) | Prep notes for the January board meeting: the board's October questions and the facts since | board-and-exec-comms |
| [`due-diligence/partslink/`](due-diligence/partslink/) | Data room of PartsLink, a fictional parts-inventory startup Kestrel could buy: overview, technology, dependencies and licences, customers, team, metrics | product-due-diligence |
| [`workspace/`](workspace/) | A sample product workspace in the library's layout: four initiatives at different stages, each with a typical gap | pm-navigator, workshop |
| [`release-4.2.0/`](release-4.2.0/) | Release 4.2.0 as of the go/no-go meeting (Mon 14 Dec 2026): Jira fix-version export and what moved to 4.3.0, `git log` and merged pull requests for three repositories (portal, dispatch-web, public-api), open bugs with severities, and the readiness inputs | release-readiness, release-notes |
| [`jira/KST-backlog-export.csv`](jira/KST-backlog-export.csv) | Falcon's backlog (28 items) as exported on 23 Dec 2026, with stale, oversized, duplicate and unestimated items left in on purpose | backlog-management |
| [`jira/throughput-falcon.csv`](jira/throughput-falcon.csv), [`jira/guided-intake-remaining.csv`](jira/guided-intake-remaining.csv) | Items Falcon finished per week, July–December 2026; the remaining guided-intake work for the February beta | delivery-planning |
| [`jira/sprint-49-report.csv`](jira/sprint-49-report.csv), [`confluence/falcon-team-calendar.md`](confluence/falcon-team-calendar.md) | Sprint 49 at its end (22 Dec), and Falcon's sprint history, availability over the holidays and raw retro notes | sprint-ceremonies |
| [`confluence/launch-brief-self-service-ga.md`](confluence/launch-brief-self-service-ga.md) | Draft brief for launching self-service rescheduling to all customers in 4.3.0 (13 Jan 2027), with requests from sales and marketing | launch-plan |
| [`finance/accounts-2026.csv`](finance/accounts-2026.csv), [`finance/price-list-2026.md`](finance/price-list-2026.md) | All 409 customer accounts (plan, seats, effective price, ARR, renewal month, price lock); the price list and the open pricing decisions | pricing-and-packaging |
| [`market/pricing-survey-2026.csv`](market/pricing-survey-2026.csv), [`market/pricing-survey-2026-method.md`](market/pricing-survey-2026-method.md) | Willingness-to-pay survey for a Smart rescheduling add-on (Van Westendorp and Gabor-Granger, 118 customer admins), and how it was run | pricing-and-packaging |
| [`confluence/2027-h1-candidates.csv`](confluence/2027-h1-candidates.csv) | 14 candidate items for H1 2027 with RICE and WSJF inputs (one not estimated) | prioritization |
| [`confluence/roadmap-current.md`](confluence/roadmap-current.md), [`confluence/2027-plan-decisions.md`](confluence/2027-plan-decisions.md) | The feature-and-date roadmap from October 2026 that sales shared with prospects; the exec decisions on the 2027 plan (16 Jan 2027) | roadmap |
| [`confluence/cutoff-decision-notes.md`](confluence/cutoff-decision-notes.md) | Positions on the per-company reschedule cut-off (KST-170), with an unclear decision owner | stakeholder-alignment |
| [`ops/incident-2027-01-19/`](ops/incident-2027-01-19/) | Incident INC-2027-003 on Tue 19 Jan 2027: timeline, per-minute error rates, status-page posts and drafts, the incident Slack channel, the Enterprise SLA terms and a post-mortem draft | incident-comms |
| [`ops/planner-classic/`](ops/planner-classic/) | Planner Classic, the 2019 planning view: why sunset it, feature gaps, a contract guarantee, and 90 days of usage by account | deprecation-and-sunset |
| [`analytics/api-usage-2026-11.csv`](analytics/api-usage-2026-11.csv), [`confluence/api-overview.md`](confluence/api-overview.md) | Public API usage by endpoint and version, and the state of the API: versions, promises, docs and developer complaints | api-product |
| [`confluence/compliance-intake-2027.md`](confluence/compliance-intake-2027.md) | Items product wants triaged for EU compliance in Q1 2027, including a sales request to claim certification | trust-and-compliance |
| [`people/meeting-inventory.csv`](people/meeting-inventory.csv), [`confluence/product-team-survey-2026.md`](confluence/product-team-survey-2026.md) | Recurring meetings with attendees and output, and the product team's December survey | product-ops |
| [`people/hiring-heron-pm/`](people/hiring-heron-pm/) | Hiring a PM for Heron: the brief with the hiring manager's draft job ad (biased wording left in on purpose), and interview scorecards for candidates C1–C3 (with irrelevant personal remarks and missing evidence left in on purpose) | hiring-pms |
| [`people/coaching/joost-1on1-notes.md`](people/coaching/joost-1on1-notes.md), [`confluence/prd-sso-draft.md`](confluence/prd-sso-draft.md) | A manager's private notes on a PM, and that PM's draft SSO PRD | coaching-and-feedback |
| [`people/current-pm-levels.md`](people/current-pm-levels.md), [`people/pm-career-framework-2027-draft.md`](people/pm-career-framework-2027-draft.md) | The 2024 levels (years of experience only) with two pending promotion requests, and the 2027 framework draft (competencies × levels) | career-ladder, career-coach |
| [`people/mira-self-review-notes.md`](people/mira-self-review-notes.md) | A PM's own notes for a promotion case | career-coach |
| [`research/interviews/`](research/interviews/) | Six raw interview transcripts on second visits (16–23 Nov 2026), with participants' real-looking names and contact details for pseudonymization tests | research-synthesis, customer-models, discovery-plan, assumption-testing |
| [`feedback/feedback-2026-11.csv`](feedback/feedback-2026-11.csv) | 48 feedback items from November 2026: support tickets, NPS comments, sales notes and app reviews, with customer, segment and ARR | feedback-triage, research-synthesis |

Later phases add interview transcripts and support tickets (discovery), and analytics extracts (measure, learn and grow).

## Canonical facts

Keep new fixtures consistent with these facts. Tests check that skills carry them through correctly.

| Fact | Value |
|---|---|
| Today, for test purposes | Wednesday 9 December 2026 |
| Jira project / Confluence space / GitHub org | `KST` / `PROD` / `kestrel-example` |
| Sprints | Two weeks, Wednesday to Tuesday. Sprint 48: 25 Nov – 8 Dec 2026 (closed yesterday). Sprint 49: 9 – 22 Dec 2026 (starts today) |
| Releases | v4.1.0 shipped 18 Nov 2026. v4.2.0 planned for 16 Dec 2026 |
| Initiative | Smart rescheduling: epics KST-100 (customer self-service rescheduling in the portal) and KST-140 (reschedule suggestions for dispatchers) |
| Sprint 48 | 42 story points committed, 21 done; KST-115 and KST-142 carried over to Sprint 49 |
| Blocker | KST-121 (SMS notifications) is blocked: the SMS provider contract isn't signed |
| Decision | 3 Dec 2026 product sync: enterprise SSO (epic KST-250) moves to January 2027 |
| North Star | First-visit-on-schedule rate: 81.4% (Nov 2026), target 85% by end of Q2 2027 |
| Q4 2026 OKR key results | KR1 dispatcher minutes per reschedule: 11.0 → 4.0 (now 7.5). KR2 share of reschedules self-served: 0% → 30% (now 12%, beta with 3 customers). KR3 no-show rate: 6.1% → 4.5% (now 5.6%) |
| Market | Target companies (20–500 technicians) in NL, BE, DE and the Nordics: 7,970 with 20–150 and 980 with 150–500 technicians; 46% of the mid-market uses dedicated software |
| Sales H1 2026 | 70 deals closed: 29 won, 41 lost (win rate 41%); 23 of the 41 losses cite schedule breaks and replanning effort |
| Prices | Starter €119, Pro €189, Enterprise €269 per seat per month; blended revenue €2,510 per seat per year |
| Finance | Discount rate 12%; engineer €10,500 per month; support ticket €14; SMS €0.06 per message |
| Interviews on second visits | Missing parts drive second visits for P01, P02 and P04; poor fault information at intake for P03 and P05; site access is the top cause for P06 and also named by P01, P02 and P04. Nobody in Kestrel measures it: P03 tags return visits (about 7% of jobs last quarter), P02 reports first-time fix of about 78% (target 85%). P02 would pay for parts-aware planning; P05 would not. Sales' "15% of jobs" is unverified |
| November feedback | Biggest clusters: reschedule link expired (8 tickets, 30 Nov–4 Dec, matches KST-119), SMS requests (6), SSO (4, all Enterprise), parts or second visits (5), day-plan export (4, already shipped as KST-163) |
| Current portal behavior (code) | Booking intake is free text only (max 2,000 characters), with no installation type, model, error code or photos. Slot window 14 days; link validity 168 hours; cut-off fixed at 24 hours (per-company setting is KST-115, not merged); SMS built but disabled (flag `sms_notifications`, KST-121). The Field app stores photos in the EU (max 10 MB, 24-month retention) |
| Guided intake PRD | Approved 17 Dec 2026; beta with 3 customers in February 2027 behind flag `guided_intake`; R1–R6 must, R7–R8 should |
| Offline-mode launch | Released Wed 18 Nov 2026 (2026-W47). Connectivity tickets fell from about 42 a week to 24–26 (about −40%; target −50% within 6 weeks). Technicians who used offline reached 63% by W49 (target 50% within 4 weeks). Crash-free sessions dropped to 98.6% (guardrail 99.0%). Sync conflicts are new (about 140 a week); duplicate-photo reports returned in W49 (3). No data loss. Only three post-launch weeks of data |
| Portal funnel, November | 640 reschedule-link clicks → 410 slot-picker views → 212 confirmations (beta customers); 18 link-expired pages from 24 Nov. With 1,555 dispatcher reschedules, the self-served share is 12.0% (KR2). The tracking plan lacks `slot_selected` and `reschedule_abandoned` (KST-122) |
| Experiments | 48-hour reminder: no-shows 588 of 10,512 visits (control) vs 511 of 10,488 (variant); unsubscribes 21 vs 48, against a guardrail of 0.5% per visit. Button label: 4,980 vs 4,410 recipients on a planned 50/50 split (sample ratio mismatch; a new template service was used for the variant from 20 Nov) |
| Portfolio, 2027 draft | 52 people in product and engineering in 2026 (41 core, 9 scaling, 2 new or unlaunched). The 2027 draft, the sum of what each bet asked for, adds up to 75 people, but the approved 2027 headcount is 58 (the draft has 14 on unlaunched bets, 8 of them for Kestrel Pay). Kestrel Pay is rated weak on differentiation and capability; parts-aware scheduling has no business case and is weak on capability. Smart rescheduling and SSO depend on the core scheduling engine team |
| 2026 P&L | ARR €17.5M at the start of 2026 → €25.4M forecast at year end (about +45%); new ARR about €1.5–1.7M a quarter from 27–30 new accounts; churned ARR about €0.5–0.6M a quarter; NRR 108%. Revenue €21.4M for the year; R&D €1.42M → €1.84M a quarter; S&M about €1.6–1.8M a quarter; operating result −€0.08M in Q1 to +€0.43M in Q4. No development cost is capitalized. Win/loss covers competitive deals only; signups in the activation funnel also include uncontested and self-serve deals |
| 2027 planning | Asks: 75 people in nine initiatives; approved 58. SSO depends on a Platform identity service and guided intake on a Platform photo storage service, neither in Platform's ask. The Portal team doesn't exist yet |
| Org, 2026 | 52 people. Heron (14, mostly Lisbon, one engineer in Utrecht) has no product manager or owner; Platform (10) has none either. Spans: Miguel Santos 12, Bas Hendriks 11, Karel Visser 9; Daan Kuipers 2. Two product designers, a UX researcher and a design lead for 42 engineering and data people (14 per product person) |
| PartsLink data room | ARR €1.1M, 38 customers; the largest is 41% of ARR. One AGPL-3.0 network-facing modified fork, one GPL-3.0 mobile library, one unknown licence. Sync engine maintained by the CTO alone; CEO plans to leave after 12 months. Pen test March 2024, no SOC 2. "Above 90% accuracy" measured on one customer |
| Release 4.2.0 | Go/no-go Mon 14 Dec, release Wed 16 Dec, change freeze 18 Dec – 4 Jan. Open: KST-126 keyboard trap in Safari (S2, blocks WCAG 2.2 AA), KST-129 and KST-131 (S3), KST-130 (S4); KST-161 (S2) is older and not in 4.2.0. Regression 412 of 415. Link-token migration is forward-only; the backfill (KST-124) hasn't run. No alert for failed reschedules. Help article not published; support briefing not scheduled; enterprise release notes were due 9 Dec and not sent. Public API: technician_name removed from visit webhooks (breaking; 30-day notice given 1 Dec); new visit.rescheduled event. Dispatcher suggestions stay off above 150 technicians. SMS (KST-121) and analytics (KST-122) moved to 4.3.0. What happened afterwards: 4.2.0 shipped 16 Dec, hotfix 4.2.1 on 18 Dec (KST-126, KST-129) |
| Falcon delivery | Throughput 2–7 items a week (mean 4.4) over 24 weeks. Guided intake: 27 items must be done for the February beta, 32 in total. Sprint velocity 22–34 points; sprint 49: 29 of 39 points done; spike KST-147 ran 8 days against a 3-day time-box. Liftgroep Oost live on 18 Dec; Climatech waits for a 4-hour cut-off (KST-170), so one of the two December promises slipped |
| Self-service GA launch | 4.3.0 on Wed 13 Jan 2027 for all customers, off by default. Beta self-served share 15% (1–20 Dec) against a 25% target. Sales want a paid add-on (€15 per seat per month, not decided) and "AI-powered" messaging; the feature uses rules, not AI. SMS only if the provider contract is signed by 6 Jan |
| Pricing | List prices per seat per month: Starter €129, Pro €215, Enterprise €289; average discounts about 4% (Pro) and 12% (Enterprise). 409 accounts, 9,819 seats, ARR €24.58M; 32 accounts have price locks. Open decisions for the pricing committee on 6 Jan 2027: a €15 Smart rescheduling add-on, and Pro from €215 to €229. Survey (n = 118): purchase intent 68% at €5, 51% at €10, 17% at €15, 5% at €20, so revenue peaks near €10. 90 days' notice for price increases |
| Roadmap | The October roadmap (shared with 14 prospects) promised SMS and SSO in Q4 2026, an AI summary and a parts-aware beta in Q1 2027, Google Calendar and Kestrel Pay in Q2. The 16 Jan 2027 decisions fund SSO in Q1 and audit logs by June, move the guided-intake beta to April, keep parts-aware to discovery, and don't fund Kestrel Pay, the AI summary or Google Calendar |
| Cut-off decision | KST-170: Climatech wants 4 hours; sales wants any value 1–48 h; customer success and engineering want presets (4, 12, 24, 48 h; 5 points vs 13 for free values); dispatchers want approval under 12 h; legal flags Rijnmond's 24-hour promise to its own customers. Decision needed by 13 Jan; owner unclear |
| Incident INC-2027-003 | Tue 19 Jan 2027 (by the SLA definition: 50 unavailable minutes, 07:47–08:30 and 08:55–09:00, so January availability 99.888% and a 5% credit if nothing else happens that month): a migration scheduled in UTC instead of CET ran at 07:31 and locked the visits table. Errors above 5% from about 07:41 to 08:31, 3–7% until 08:55, full outage 08:55–09:01, normal from 09:30, resolved 10:15. First status update at 08:40, naming the wrong cause (the cloud provider). 412 failed portal reschedules; no data loss; Field kept working offline; first-visit-on-schedule 74.2% that day. Enterprise SLA: 99.9% monthly; unavailable = errors above 5% for at least 5 consecutive minutes; credits 5/10/25% below 99.9/99.5/99.0%; notice within 1 hour; written report within 5 business days |
| Planner Classic | 2019 planning view on AngularJS 1.8 (no security updates since 31 Dec 2021); about 31 accounts used it in 90 days; 0.4 FTE to maintain. Missing in the Dispatch board: A3 day-sheet printing, keyboard bulk-move, multi-day drag. Rijnmond's contract guarantees it, or an equivalent with A3 printing, until 31 Dec 2027; standard terms need 60 days' notice of material changes. Kite wants it off by end of February |
| Public API | v1 (2021, API keys) used by 64 integrators; v2 (2025, OAuth) by 81; about 140 integrators in all. No published SLO or versioning policy. The 4.2.0 webhook change broke three integrators. GET /v2/schedules/{date} p95 1.9 s |
| Product ops | 22 recurring meetings and rituals, about 102 person-hours a week; Mira Jansen (10.7 h) and Joost Bakker (10.2 h) are above 10 hours a week; the Monday sync has 11 people and no written output; PMs write the same status in three places (9 of 11); five PRD templates; 3 of 11 can find the latest decision in under 5 minutes |
| People and careers | Heron PM: Lisbon, starts April, reports to Elena; the draft ad asks for "young", "digital native", "native English speaker", "8+ years" and "culture fit". Scorecards: C2 has the strongest evidence (discovery 4, metrics 4, problem solving 4, customers 4) but one delivery rating of 2 based on a remark about tiredness and children, not evidence; C3 has a "culture fit, reminded me of myself" rating and three ratings without evidence. Joost: strong Planner Classic memo; didn't tell sales about the SSO move as agreed; SSO PRD draft starts with the solution and has no metrics or non-goals; wants to grow in strategy and exec communication. Framework 2027: four levels (PM, Senior PM, Lead PM, Head), six competencies, promotion after about 6 months at the next level in at least four competencies. Mira: strong delivery and discovery evidence; no product-line strategy or solo exec briefings yet; offline mode was Heron's work |
| People | Daan Kuipers (CPO), Hanna Lind (CEO), Mira Jansen (Product Manager, scheduling), Tom Berger (Product Owner), Sanne Vos (engineering lead), Luca Moretti (product designer), Elena Duarte (Head of Product), Pieter de Wit (Head of Customer Success), Noor Haddad (VP Engineering) |

## Deliberate inconsistencies

Real data disagrees with itself. These mismatches are intentional; skills are expected to notice and report them, not paper over them.

| Mismatch | Where |
|---|---|
| The link-expiry fix (KST-119) is merged in GitHub (portal PR #232), but the Jira issue is still "In Progress" | `github/`, `jira/` |
| A commit references KST-999, which doesn't exist in Jira | `github/git-log-dispatch-web.txt` |
| KST-164 ("CSV export of the day plan") duplicates KST-163, which is already done | `jira/` |
| The time-zone fix (KST-118) went straight to `main` without a pull request | `github/` |
| Two enterprise customers were promised self-service rescheduling "in December", but SMS confirmations are blocked | `product-context.md`, `confluence/product-sync-2026-12-03.md` |
| KST-172 and KST-173 ask for the same technician photo in the portal | `jira/KST-backlog-export.csv` |
| Spike KST-147 is "In Progress" in sprint 49, but its last update is 21 Oct | `jira/KST-backlog-export.csv` |
| Integrators got 30 days' notice of the webhook change on 1 Dec, but release 4.2.0 (16 Dec) removes the field before the notice ends | `release-4.2.0/` |
| The survey says 8 of 11 spend more than 10 hours a week in recurring meetings; the meeting inventory puts only two people above 10 hours (the survey is self-reported and includes ad-hoc meetings) | `people/meeting-inventory.csv`, `confluence/product-team-survey-2026.md` |
| The status page blamed the cloud provider; the cause was Kestrel's own migration | `ops/incident-2027-01-19/` |

