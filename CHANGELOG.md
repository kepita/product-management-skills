# Changelog

All notable changes to this library are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.1] - 2027-01-02

Every one of the 219 test cases has now run three times with its skill, and the weak ones led to these fixes. See the [release notes](docs/release-notes/v0.1.1.md).

### Changed
- **A new shared rule in all 52 skills:** "one page" means under 500 words, with the rest in an appendix.
- `prioritization` shows the inputs behind each score, in the script's report and in the memo.
- `prd`: `prd_check.py` reports the word count, and flags a one-pager over 500 words.
- `red-team-review` tells the author of an update whether the status is honest, where the worst news sits and what the update asks for. Its evidence audit has two more labels: "out of date" and "cited, not checked".
- `release-readiness` gives every open bug one of three outcomes: it blocks, ships as a known issue, or is unrelated to the release.
- `product-org-design` connects low survey scores to gaps in the team's structure.
- `roadmap`: a board version says what isn't planned, and why.
- `user-stories` proposes acceptance criteria for each issue that has none when it checks the definition of ready.
- `market-analysis` names a likely source and an owner for each open research question.
- `assumption-testing` lists bets in a table with their risk types.
- `backlog-management` names who prepares each refinement item.
- `annual-planning` gives the reason for each change in the plan's story.
- `deprecation-and-sunset` makes every customer message complete on its own.
- `positioning-and-messaging` needs proof that supports each block's own claim.
- `growth-and-retention` keeps its one-page view under 500 words.

### Tests
- 36 prompts now state a date that fits their files. One case had started failing because the quarter it asked about ended.
- Checks that were stricter than the skill's own rules, or that read the reply instead of the saved file, are corrected. Each one is listed in [eval-results.md](docs/eval-results.md#consistency-runs-for-011).

## [0.1.0] - 2026-12-31

The first release: 52 skills in nine packs, from Product Owner to CPO. Each skill is tested against plain Claude, with three-run consistency checks on 109 cases. See the [release notes](docs/release-notes/v0.1.0.md).

### Changed
- Fixes from the consistency runs:
  - a shared "say why when you push back" rule
  - firm trap rules in `business-case`, `customer-models` and `product-context`
  - stricter rules in `post-launch-review` and `positioning-and-messaging`
  - reasons added to `assumption-testing` and `growth-and-retention`
  - a broader `pm-navigator` description, so it loads when someone asks to skip a stage
  - a short form in `discovery-plan`, under 500 words
  - word-count checks for length in the tests
- Each pack carries version 0.1.0 in the marketplace.

### Added
- Harder test cases for seven skills where plain Claude already scored high: `ab-test`, `product-analytics`, `incident-comms`, `trust-and-compliance`, `design-review`, `ai-feature-spec` and `product-due-diligence` (11 cases, with new reference-company data). What the skills gained along the way:
  - `ai_eval.py` judges on held-out cases (`--split-col`, `--judge-on`), and `ai-feature-spec` says to use it when cases were used for tuning.
  - `design-review`'s accessibility checklist adds WCAG 2.2's 2.4.11, 2.5.7 and 3.3.8.
  - `incident-comms` counts maintenance that misses the contract's exclusion rules, and handles personal data breaches as their own track.
  - `trust-and-compliance` checks transfers against the sub-processor list and states what a processor may not do with customer data.
  - `product-due-diligence` tests each management claim's definition, data and fit with the deal thesis.
- Phase 10, the last five skills (built ahead of their phase), completing the plan's 52:
  - `positioning-and-messaging` (pm-launch): alternatives including the status quo, unique attributes with evidence, best-fit customers, the category, a messaging house, value propositions per persona and naming options; only provable claims.
  - `enablement-kit` (pm-launch): a facts table, FAQ, objection handling, battlecards, demo script, help articles, support macros and training, accurate to what's available today, with corrections for what's been said.
  - `design-review` (pm-build): critique against requirements, heuristics, WCAG 2.2 AA (criteria named), content and edge cases, prioritized with fixes; legally required accessibility is a blocker.
  - `ai-feature-spec` (pm-build): task and quality bar, an evaluation set, guardrails and human oversight, cost and latency budgets, risk triage and a rollout gated by results. Script: `ai_eval.py` (budgets, and scoring by category with zero-tolerance failures).
  - `workshop-facilitation` (pm-foundations): outcome-first agendas and scripts for kickoffs, inceptions, story-mapping sessions, design sprints, pre-mortems, retros and offsites, with remote and hybrid adaptations; honest about what's open.
  - Reference-company data:
    - the current website copy
    - sales questions and objections
    - the guided-intake v2 design spec, with a usability test
    - the AI summary brief, with 40 prototype results
- Phase 9, the new `pm-people` pack (built ahead of its phase):
  - `hiring-pms`: role scorecards, fair job ads, structured interview loops with case rubrics, evidence-based debriefs and 30/60/90-day onboarding. Scripts: `jd_check.py` (exclusionary wording) and `scorecard_tally.py` (sets aside ratings without evidence or based on personal remarks).
  - `coaching-and-feedback`: 1:1 agendas, situation-behavior-impact feedback, coaching on a PM's own artifacts, evidence-based review drafts and development plans; personal circumstances kept out.
  - `career-ladder`: competencies × levels with observable behaviors (no years), a leveling guide, promotion packets and a calibration guide with bias checks.
  - `career-coach`: self-assessment against the framework, a growth plan, an honest promotion case, interview preparation and a first-90-days plan.
  - Reference-company data:
    - the Heron PM hiring brief, with a draft ad and candidate scorecards
    - coaching notes and a draft PRD
    - the 2024 levels and the 2027 framework draft
    - a PM's promotion notes
- Phase 8, the new `pm-run` pack (built ahead of its phase):
  - `incident-comms`: status updates by stage, the customer email and incident report, exec briefings, SLA impact by the contract's definition, product follow-ups from post-mortems. Script: `sla_calc.py`.
  - `deprecation-and-sunset`: decision memo, impact by segment and heavy users, gaps and migration paths, contract and data checks, a notice timeline checked against minimum notice, and a staged shutdown. Script: `sunset_impact.py`.
  - `trust-and-compliance`: EU-first triage (GDPR and DPIA triggers, EAA and WCAG, AI Act, CRA, NIS2, DSA) with dated sources, requirements, questions for legal and safe statements; not legal advice.
  - `api-product`: developer journeys and DX standards, specs, a versioning and deprecation policy with Deprecation and Sunset headers, and SLOs from usage. Script: `api_usage.py`.
  - `product-ops`: rituals calendar, meeting load with scenarios, one template per artifact, tracker rules, a decision log, and a team-level weekly digest. Script: `meeting_load.py`.
  - Reference-company data:
    - incident INC-2027-003 with per-minute error rates and SLA terms
    - Planner Classic usage, contract and gaps
    - API usage and state of play
    - a compliance intake
    - the product team's meeting inventory and survey
- Phase 7, built ahead of its phase:
  - `roadmap`: outcome-based Now, Next and Later, versions per audience, and roadmap-change notes; commits only to what's funded.
  - `prioritization`: RICE, ICE and WSJF with rank ranges and method comparison, judgment for commitments and dependencies, trade-off memos and "not now" messages; scores never tuned to a preferred answer. Script: `prioritize.py`.
  - `pricing-and-packaging`: value metric, packaging, Van Westendorp and Gabor-Granger analysis, price-change impact with notice periods and price locks, monetization tests. Script: `pricing_research.py`.
  - `stakeholder-alignment`: stakeholder maps, one named decider, decision records with real positions and dissent, communication plans and escalation notes.
  - Reference-company data:
    - all 409 accounts, matching the canonical totals
    - the price list and open pricing decisions
    - a willingness-to-pay survey
    - H1 2027 candidates with scoring inputs
    - the October roadmap shared with prospects
    - the 2027 plan decisions
    - positions on the per-company cut-off decision
- Phase 6, deliver and release (built ahead of its phase):
  - In `pm-build`:
    - `backlog-management`: health audit, ranked top with reasons, proposed (never silent) cleanup, refinement agenda. Script: `backlog_health.py`.
    - `sprint-ceremonies`: capacity-based planning proposals and sprint goals, honest reviews, retro formats, Kanban and Shape Up adapters.
    - `delivery-planning`: Monte Carlo forecasts with likelihoods, scope-versus-date options, RAID logs. Script: `forecast.py`.
  - In the new `pm-launch` pack:
    - `release-readiness`: go/no-go checklist, bug triage with legal constraints, reversibility, named waivers.
    - `release-notes`: notes per audience from Jira, pull requests and commits; API changelog with migrations; only what users can use. Script: `changelog_build.py`.
    - `launch-plan`: tiers, launch metrics, claims review, cross-team checklist and runbook.
  - Reference-company data:
    - release 4.2.0 as of its go/no-go meeting: Jira, git log and pull requests for three repositories, bugs, readiness inputs
    - a backlog export with planted problems
    - Falcon's throughput history and remaining guided-intake scope
    - the sprint 49 report and team calendar
    - a launch brief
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
- Model test results in `docs/eval-results.md`: `stakeholder-update` 95% with the skill vs 73% without, `product-context` 95% vs 83%, `red-team-review` 95% vs 82%; `business-case` 100% vs 91%, `goals-and-metrics` 95% vs 84%, `market-analysis` 100% vs 95%, `product-strategy` 100% vs 84%; `discovery-plan` 100% vs 80%, `customer-models` 100% vs 78%, `assumption-testing` 100% vs 92%, `user-research` 100% vs 94%, `feedback-triage` 94% vs 83%, `research-synthesis` 89% vs 77%; `prd` 100% vs 69%, `story-mapping` 100% vs 83%, `user-stories` 94% vs 58%; `post-launch-review` 100% vs 81%, `tracking-plan` 100% vs 68%, `ab-test` 100% vs 94%, `product-analytics` 100% vs 100%, `growth-and-retention` 100% vs 83%; `portfolio-allocation` 100% vs 76%, `product-financials` 100% vs 88%, `annual-planning` 100% vs 76%, `product-org-design` 95% vs 71%, `board-and-exec-comms` 94% vs 76%, `product-due-diligence` 100% vs 100%; `pm-navigator` 100% vs 50%; `backlog-management` 100% vs 88%, `sprint-ceremonies` 100% vs 65%, `delivery-planning` 100% vs 80%, `release-readiness` 100% vs 85%, `release-notes` 100% vs 90%, `launch-plan` 100% vs 74%; `roadmap` 100% vs 66%, `prioritization` 100% vs 81%, `pricing-and-packaging` 100% vs 89%, `stakeholder-alignment` 94% vs 88%; `incident-comms` 100% vs 100%, `deprecation-and-sunset` 94% vs 80%, `trust-and-compliance` 100% vs 100%, `api-product` 100% vs 81%, `product-ops` 100% vs 92%; `hiring-pms` 100% vs 88%, `coaching-and-feedback` 100% vs 67%, `career-ladder` 100% vs 81%, `career-coach` 100% vs 88%; `positioning-and-messaging` 94% vs 73%, `enablement-kit` 100% vs 78%, `design-review` 92% vs 89%, `ai-feature-spec` 100% vs 94%, `workshop-facilitation` 100% vs 87%.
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

[Unreleased]: https://github.com/kepita/product-management-skills/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/kepita/product-management-skills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/kepita/product-management-skills/releases/tag/v0.1.0
