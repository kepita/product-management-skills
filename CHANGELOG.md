# Changelog

All notable changes to this library are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Onboarding:
  - [Getting started](docs/getting-started.md): install by role, product-context setup, one real piece of work in the first week, three rules, and a starter card with five prompts per role.
  - A [60-minute workshop kit](docs/workshop/README.md) on the fictional Kestrel data: facilitator notes, a participant handout, and the expected behavior for five trap prompts.
  - `pm-navigator` (in `pm-foundations`, built ahead of its phase): places an initiative in the lifecycle from its artifacts, names the gaps, and gives three next steps with an available skill and a paste-ready prompt; also answers "which skill for this?". `artifact_scan.py` reads the workspace. `tools/pmskills.py sync` generates its skill map from the catalog, and lint fails when the map is stale. Reference company gains a sample workspace.
- The rest of the `pm-leadership` pack, built ahead of its phase:
  - `product-financials`: unit economics, headcount cost and run-rate, product P&L allocations, ROI across bets, and an R&D capitalization primer; `unit_economics.py` computes CAC, payback, NRR, LTV with a capped life, and the Rule of 40.
  - `annual-planning`: process and calendar, top-down frame and bottom-up asks, a visible cut line with the floor funded first, dependency resolution and the plan narrative; `plan_reconcile.py` funds asks in rank order within capacity and flags broken dependencies and unfunded goals.
  - `product-org-design`: team types and trios, ratios and spans, decision rights, a maturity check, and reorg plans where people hear first from their manager; `org_metrics.py` reads the org chart and flags gaps.
  - `board-and-exec-comms`: board sections, narrative memos, QBRs and investor updates, with last meeting's commitments tracked, bad news stated plainly and a tough-questions bank.
  - `product-due-diligence`: a checklist, red flags with severity, information requests, a recommendation with conditions and a 100-day plan; `dd_checks.py` screens licences and customer concentration.
  - Reference-company data: the 2026 P&L, 2027 planning asks and draft goals, an org chart, board prep notes and the PartsLink data room. Signups in the activation funnel were rescaled to match win/loss.
- `portfolio-allocation`, the first skill of the `pm-leadership` pack, built from its brief ahead of its phase: a bet filter (needle, underserved, differentiated, capability, purpose), separable teams, a persistence test for struggling bets, a capacity-checked investment mix, and the leader's attention plan including culture. `portfolio_mix.py` reports the mix by stage and checks capacity, dependencies, missing business cases and weak filter ratings. Reference company gains a 2027 bet register, the Kestrel Pay proposal and a leadership time analysis.
- Phase 5 skills, in the `pm-grow` pack:
  - `post-launch-review`: results against the pre-launch targets, guardrails and business case, with attribution, early-read labels and a scale, iterate, stop or wait decision.
  - `tracking-plan`: question-led event design, naming and privacy rules, QA checklist and dashboard spec; `tracking_plan_lint.py` finds naming problems, duplicate meanings, personal data and unlinked events.
  - `ab-test`: experiment design with sample size and a pre-registered decision rule; `ab_test.py` sizes tests and reads them out, checking the traffic split (sample ratio mismatch) first.
  - `product-analytics`: precise metric definitions, funnels, cohorts and SQL patterns, reconciled with known totals; honest about tracking gaps and correlation.
  - `growth-and-retention`: a growth model, activation and cohort retention by segment, the main constraint, and levers with stated impact estimates.
  - Shared `metrics_tools.py` (funnel, cohorts, retention, before/after with targets).
  - Reference-company data for Phase 5: the offline-mode one-pager and weekly metrics, the current tracking plan, portal events, two experiments, retention cohorts and an activation funnel.
- Phase 4 skills, in the `pm-build` pack:
  - `prd`: one-pager, PRD, Shape Up pitch or PR/FAQ; reads current behavior from the code on GitHub; non-functional checklist (privacy, accessibility); critique mode; `prd_check.py` checks sections, metrics, requirement IDs and priorities, and owners of open questions.
  - `story-mapping`: backbone for every actor, stories traced to requirements, release slices from a walking skeleton, dependencies; exports to Jira CSV.
  - `user-stories`: INVEST stories with Given/When/Then acceptance criteria and edge cases, splitting patterns, definition-of-ready checks; estimates left to the team.
  - Shared `jira_csv.py`: validates stories (acceptance criteria, Given/When/Then, size, duplicates, epic keys) and writes a CSV for Jira's importer; it never writes to Jira.
  - Four test cases per skill; new reference-company data: a portal source snapshot and the approved guided-intake PRD.
- Skill brief for `portfolio-allocation` (`docs/briefs/portfolio-allocation.md`): bet filter, separable teams, persistence test, investment mix and leader attention, based on Andy Jassy's interview on the All-In podcast (16 Dec 2026).
- Phase 3 skills, in the `pm-discovery` pack:
  - `discovery-plan`: outcome, opportunity solution tree, riskiest assumptions, methods, timebox and decision criteria; also discovery standards for several teams.
  - `user-research`: interview guides on past behavior, screeners, usability-test plans, unbiased surveys, GDPR-aware consent, and multi-country research programs.
  - `research-synthesis`: coded observations, themes with participant IDs and confidence, verified quotes. Includes `pseudonymize.py` (names, companies, emails, phones) and `quote_check.py` (every quote must exist in the sources).
  - `assumption-testing`: assumption maps, test cards with thresholds and kill criteria, and readouts with `test_readout.py` (Wilson intervals; pass, fail or inconclusive; sample-size planning).
  - `feedback-triage`: problem-based tags, Jira links, close-the-loop replies, with `feedback_stats.py` (customers and ARR per tag, trends, duplicates, contact details to redact).
  - `customer-models`: jobs to be done, evidence-based personas without invented details, ideal customer profile and segments, journey maps and service blueprints.
  - Four test cases per skill; new reference-company data: six raw interview transcripts and a November feedback export.
- Phase 2 skills, in the `pm-strategy` pack:
  - `business-case`: v0 hypothesis, v1 investment case and v2 benefits tracking, with `npv_model.py` (NPV, IRR, ROI, payback, scenarios, sensitivity, break-even).
  - `goals-and-metrics`: North Star, metric trees, metric definitions, OKRs, critiques and check-ins, with `okr_progress.py` (computed status per key result).
  - `market-analysis`: bottom-up and top-down sizing with `market_sizing.py`, competitor teardowns, win/loss analysis and trends.
  - `product-strategy`: diagnosis, choices, coherent actions, vision, and the bad-strategy checklist.
  - Four test cases per skill, and new reference-company data: a market brief, competitor notes, a win/loss export and finance assumptions.
- First skills, in the `pm-foundations` pack:
  - `product-context`: creates and maintains `product-context.md` from Confluence, Jira and GitHub, then interviews for the gaps. Includes `context_check.py`, which flags missing sections, `[TBD]`s, stale metrics, ended goal periods and credentials.
  - `stakeholder-update`: status updates for team, stakeholders and execs, built from Jira, Confluence and GitHub. Includes `collect_status.py`, which counts sprint and epic progress and reconciles merged code with Jira.
  - `red-team-review`: multi-perspective critique of product documents, with an evidence audit, a verdict and ranked fixes.
  - Four test cases per skill, built on the reference company.
- Model test results in `docs/eval-results.md`: `stakeholder-update` 95% with the skill vs 73% without, `product-context` 95% vs 83%, `red-team-review` 95% vs 82%; `business-case` 100% vs 91%, `goals-and-metrics` 95% vs 84%, `market-analysis` 100% vs 95%, `product-strategy` 100% vs 84%; `discovery-plan` 100% vs 80%, `customer-models` 100% vs 78%, `assumption-testing` 100% vs 92%, `user-research` 100% vs 94%, `feedback-triage` 94% vs 83%, `research-synthesis` 89% vs 77%; `prd` 100% vs 69%, `story-mapping` 100% vs 83%, `user-stories` 94% vs 58%; `post-launch-review` 100% vs 81%, `tracking-plan` 100% vs 68%, `ab-test` 100% vs 94%, `product-analytics` 100% vs 100%, `growth-and-retention` 100% vs 83%; `portfolio-allocation` 100% vs 76%, `product-financials` 100% vs 88%, `annual-planning` 100% vs 76%, `product-org-design` 95% vs 71%, `board-and-exec-comms` 94% vs 76%, `product-due-diligence` 100% vs 100%; `pm-navigator` 100% vs 50%.
- The plan for the library ([PLAN.md](PLAN.md)): 52 skills in 10 domains, a 21-skill first wave, packs, role guides, quality approach and roadmap.
- Repository foundations (Phase 0):
  - skill catalog (`catalog.yaml`)
  - conventions (`docs/conventions.md`)
  - skill and skill-brief templates
  - the `tools/pmskills.py` maintenance tool with tests
  - CI and on-demand eval workflows
  - a contributor guide
- A shared, read-only Atlassian helper (`shared/scripts/atlassian_fetch.py`) that reads Jira and Confluence through their web APIs. It supports Cloud and Server/Data Center, outputs Jira results in the same columns as a CSV export, and comes with tests. The maintenance tool now copies shared scripts into the skills that declare them.
- Data-source order for Jira and Confluence in the conventions: connector, web API, browser, export.
- A fictional reference company for tests (`fixtures/reference-company/`), with Jira, Confluence and GitHub data.
- Apache License 2.0.
