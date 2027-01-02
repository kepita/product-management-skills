# Product Management Skills — Plan

**Status:** version 0.1.1 (2 January 2027), with all 52 skills built and tested, and every test case run three times. Phases 0–5 built and tested (first wave complete); `portfolio-allocation` built ahead of its phase and tested (100% vs 76% without); the rest of the leadership pack built and tested (94–100% vs 71–100% without); onboarding guide, workshop kit and `pm-navigator` built (navigator tested: 100% vs 50% without); Phase 6 (deliver and release: backlog, sprints, delivery forecasts, readiness, release notes, launch) built and tested (100% vs 65–90% without); Phase 7 (roadmap, prioritization, pricing-and-packaging, stakeholder-alignment) built and tested (94–100% vs 66–89% without); Phase 8, the `pm-run` pack (incident-comms, deprecation-and-sunset, trust-and-compliance, api-product, product-ops), built and tested (94–100% vs 80–100% without); Phase 9, the `pm-people` pack (hiring-pms, coaching-and-feedback, career-ladder, career-coach), built and tested (100% vs 67–88% without); Phase 10, the last five skills (positioning-and-messaging, enablement-kit, design-review, ai-feature-spec, workshop-facilitation), built and tested (92–100% vs 73–94% without), so all 52 skills are built and tested; decisions D1, D4, D5 and D6 settled; licence Apache-2.0 · **Date:** 9 December 2026
**Scope:** Product Owner → CPO · business case → discovery → delivery → release notes → and beyond

**Contents:** 1 Summary · 2 Scope and principles · 3 The model · 4 Skill catalog · 5 Packs and role guides · 6 Playbooks · 7 Going beyond · 8 Skill design standard · 9 Quality and evaluation · 10 Repository and distribution · 11 Roadmap · 12 Success metrics · 13 Risks · 14 Decisions needed · Appendix: SKILL.md template

---

## 1. Summary

**What we're building.** A library of Agent Skills that makes Claude a senior-grade partner for product people at every level, from Product Owner to Chief Product Officer. It covers the whole lifecycle: business case and discovery, definition and delivery, launch and release notes. It then goes beyond, into measurement, growth, operations, retirement and product leadership.

**Shape**

- **52 skills in 10 domains**, organized by the job to be done, not by job title.
- **Altitude-aware.** Each skill adapts its scope, audience and depth to the level it serves: team (PO, PM), product line (Lead PM, Head of Product) or company (VP, CPO). The same `business-case` skill writes an epic's value statement for a PO and a capital-allocation memo for a CPO.
- **9 installable packs** (Claude Code plugins), plus **role guides** that tell each level what to install and learn first.
- **Chained by design.** Skills share a product-context file and an artifact convention, so one skill's output is the next one's input: business case → PRD → stories → release notes → post-launch review.

**Sequence.** Set up the repository, then build a **first wave of 21 skills** in lifecycle order: foundations (the 3-skill pilot), strategy and investment (4), discovery (6), definition (3), and measure, learn and grow (5). The other 31 skills form a backlog, prioritized after the first wave.

**Quality bar.** A skill ships only when three things are true. Its tests show it beats Claude without the skill. Its trigger tests show it doesn't collide with sibling skills. And a practitioner at the target level has used it on real work.

**Lean option.** The first wave is the lean version: 21 skills from context and strategy through discovery and specs to measurement. The backlog is optional depth.

---

## 2. Scope and principles

### 2.1 What a "skill" is here

An Agent Skill is a folder with a `SKILL.md` file (YAML frontmatter plus instructions) and optional `references/`, `assets/` and `scripts/` folders. Claude sees only each skill's name and description until a task matches. Then it loads the instructions, and reads reference files only when it needs them. The format is an open standard, so the same library works in Claude Code, the Claude apps, the Claude API and other agents that support Agent Skills.

The catalog also works as a **competency map**. Each skill describes what good looks like at each level, and `career-ladder` and `career-coach` turn that into a growth path from PO to CPO.

### 2.2 Design principles

1. **Jobs, not titles.** Skills trigger on tasks ("write the release notes for 4.2"), so the library is organized by task. Levels change *how* a skill works, through altitude modes and role guides.
2. **Context first.** Every skill reads `product-context.md` (product, customers, strategy, metrics, team, method, tools, glossary) before it asks anything. Generic PM advice is the failure mode to beat.
3. **Evidence over eloquence.** Outputs separate evidence (with sources), assumptions (to test) and recommendations. Skills never invent numbers, quotes, customers or competitor facts; gaps become visible `[TBD: …]` placeholders.
4. **One default, adapters for the rest.** Each skill leads with one recommended method and keeps alternatives in its references. Delivery skills use Scrum vocabulary by default, with Kanban, Shape Up and SAFe adapters. No framework soup.
5. **Decision-ready.** Every artifact ends with the decisions needed, owners and next steps. Length fits the audience: a sprint note is short; a board memo has an appendix.
6. **Draft mode and coach mode.** By default a skill drafts the artifact. When asked to teach, it coaches instead: it asks questions, explains the why and reviews the user's own draft. People learn the craft as well as get the output.
7. **Deterministic where it matters.** NPV, prioritization scores, Monte Carlo forecasts, sample sizes and cohort maths run in small, tested scripts, not in the model's head.
8. **Connector-optional.** Skills use connected tools when they are available (Jira, Linear, GitHub, Confluence, Notion, Google Drive, Slack, Figma, Miro, analytics). Otherwise they work from pasted text or CSV exports.
9. **Markdown first, format-aware.** Outputs are Markdown by default. Skills hand off to document, slide and spreadsheet skills when a .docx, a deck or a financial model is wanted.
10. **Privacy by default.** Research and feedback skills pseudonymize participants (P1, P2…) and strip contact details. All test data is synthetic.

---

## 3. The model: altitude × lifecycle

### 3.1 Altitude ladder

| Level | Scope | Horizon | Decides | Signature artifacts |
|---|---|---|---|---|
| **Product Owner** | One team's backlog | Sprint to quarter | Backlog order, sprint goal, acceptance | Stories, sprint goals, release notes |
| **Product Manager** | A product area and its outcomes | Quarter to year | Which problems to solve, scope, success metrics | Discovery plan, PRD, feature business case, launch plan |
| **Senior / Lead PM** | Several teams or a product line | 1–2 years | Product-line strategy, cross-team trade-offs | Strategy one-pager, roadmap, OKRs |
| **Head of Product** | A product group and its PMs | 1–3 years | Group portfolio, process, hiring | Portfolio review, operating rhythm, hiring plan |
| **VP Product** | The product organization | 2–3 years | Investment mix, org design, annual plan | Annual plan, org design, budget |
| **CPO** | Company product, often design, research and data too | 3–5 years | Product strategy as company strategy, P&L, M&A | Board narrative, capital allocation, operating model |

Titles vary between companies. In many European organizations "Product Owner" is a role inside a Scrum team, while "Product Manager" owns a wider area. The ladder describes scope, not titles.

### 3.2 Lifecycle × altitude map

| Stage | Team (PO · PM) | Product line (Lead PM · Head) | Company (VP · CPO) |
|---|---|---|---|
| Strategy and goals | Translate strategy into a product goal and sprint goals | Product-line strategy, OKRs, roadmap | Vision, product strategy as company strategy, North Star |
| Business case | Value and cost of delay of an epic or feature | Initiative case with options and sensitivity | Portfolio allocation; build, buy, partner or acquire |
| Discovery | Continuous discovery in one product area | Discovery standards; coaching product trios | Strategic research agenda; new markets |
| Definition | PRD, story map, stories with acceptance criteria | Cross-team scope; platform choices | Product principles; big architectural bets |
| Delivery | Backlog, sprints, release plan | Cross-team planning and predictability | Planning cadence; operating model |
| Launch and release | Readiness, rollout, release notes | Launch tiers; go-to-market with marketing and sales | Company-level launches; pricing; public narrative |
| Measure and grow | Feature metrics; experiments | Product-line metrics; growth levers | North Star; P&L; board metrics |
| Run and retire | Bug triage; incident input; deprecations | Lifecycle and sunset decisions | Portfolio pruning; compliance posture |
| People and org | Working well in the product trio | Coaching, hiring, career growth | Org design; culture; leadership bench |

### 3.3 One skill, three altitudes

| Skill | Team (PO · PM) | Product line (Lead PM · Head) | Company (VP · CPO) |
|---|---|---|---|
| `release-notes` | Notes per release for users, plus a support brief | Monthly product-line update for customers and sales | Quarterly "what we shipped and why" narrative for the company and board |
| `business-case` | Value and cost of delay of an epic; feature case with simple ROI | Initiative case with options, scenarios and sensitivity | Portfolio and capital-allocation memo; build, buy, partner or acquire |
| `roadmap` | Now / Next / Later for one team | Product-line roadmap tied to OKRs | Company roadmap narrative for the board and customers |

---

## 4. Skill catalog

52 skills in 10 domains, in lifecycle order, with cross-cutting domains first and last. **Phase** is the build order (section 11); **Later** means the backlog after the first wave. *script* means the skill ships a tested helper script.

### A. Foundations — used at every level

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `product-context` | A short interview that creates and maintains `product-context.md`: product, customers and segments, strategy, metrics, team and roles, delivery method, tools, glossary, constraints. Every other skill reads it first. | All | 1 |
| `stakeholder-update` | Weekly and monthly updates, steering-committee notes and exec summaries built from tickets, notes and metrics. Answer first, status with reasons, decisions and asks; tuned per audience. | All | 1 |
| `red-team-review` | A structured critique of any product document from chosen perspectives (exec, finance, engineering, design, sales, support, legal, customer): weak evidence, missing options, risks and the top fixes. | All | 1 |
| `stakeholder-alignment` | Stakeholder map (influence × interest), RACI and DACI, influence and communication plan, decision records (one-way vs two-way doors), escalation notes. | PM → CPO | Later (built early, Dec 2026) |
| `workshop-facilitation` | Agendas and facilitation scripts for kickoffs, inceptions, story-mapping sessions, design sprints, pre-mortems, retros and strategy offsites; ready for remote sessions and whiteboards. | All | Later (built early, Dec 2026) |
| `pm-navigator` | Diagnoses where an initiative stands in the lifecycle, which artifacts are missing, the next three steps and which skills to use. Ideal for new POs. | All | Later (built early, Dec 2026) |

### B. Strategy and investment

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `business-case` | A living case. v0: hypothesis one-pager to fund discovery. v1: evidence-based case with options (including do-nothing and build, buy or partner), costs, benefits, NPV, payback, scenarios, sensitivity and risks. v2: benefits-realization tracker. *script* | All | 2 |
| `market-analysis` | Market sizing (TAM, SAM, SOM; top-down and bottom-up), competitor teardowns, positioning maps and trend scans. Every figure is sourced or flagged as an estimate. | PM → CPO | 2 |
| `goals-and-metrics` | North Star and input metrics, metric trees, guardrails, precise metric definitions (formula, source, owner), OKRs and OKR critique. | PM → CPO | 2 |
| `roadmap` | Outcome-based Now / Next / Later roadmaps, theme roadmaps, versions for each audience (team, exec, sales-safe, customer-facing) and roadmap-change communication. | PM → VP | Later (built early, Dec 2026) |
| `prioritization` | Ranked lists using RICE, ICE, WSJF, cost of delay, Kano or opportunity scoring; trade-off memos; respectful "not now" messages. *script* | All | Later (built early, Dec 2026) |
| `product-strategy` | Vision statement and narrative; strategy kernel (diagnosis → guiding policy → coherent actions); where to play and how to win; one-pager or narrative memo; critique of an existing strategy. | Lead → CPO | 2 |
| `pricing-and-packaging` | Value metric, good-better-best packaging, willingness-to-pay research (Van Westendorp, Gabor-Granger), price-change rollout and grandfathering, monetization experiments. *script* | PM → CPO | Later (built early, Dec 2026) |

### C. Discovery

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `discovery-plan` | Discovery brief: target outcome, opportunity solution tree, riskiest assumptions across value, usability, feasibility and viability, methods, timebox and decision criteria. | PO → Lead | 3 |
| `user-research` | Recruiting screeners and outreach messages, interview guides (Mom Test, JTBD switch interviews), usability-test scripts, surveys, consent and note templates. | PO → Lead | 3 |
| `research-synthesis` | Evidence-backed insights from transcripts, notes, tickets and survey answers: coded observations with source IDs, themes, frequency × severity, quotes, confidence and implications. Pseudonymizes participants. *script* | PO → Head | 3 |
| `assumption-testing` | Assumption maps (importance × evidence) and test cards (fake door, concierge, Wizard of Oz, prototype, smoke test), each with hypothesis, metric, threshold and kill criteria; learning cards. | PO → Lead | 3 |
| `feedback-triage` | A deduplicated, tagged and quantified feedback inventory from support, sales, reviews and NPS comments, linked to opportunities, with close-the-loop replies to customers. *script* | PO → Head | 3 |
| `customer-models` | JTBD job statements and job maps, evidence-based personas (assumptions flagged), segments and ideal customer profile, journey maps and service blueprints. | PM → Head | 3 |

### D. Definition

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `prd` | A spec at the right fidelity (one-pager, full PRD, Shape Up pitch or PR/FAQ) with goals and non-goals, success metrics, scope, requirements, edge cases, non-functional checklist, rollout and open questions. Also critiques existing specs. | PO → Lead | 4 |
| `user-stories` | INVEST stories with Given/When/Then acceptance criteria, splitting patterns (SPIDR), definition-of-ready checks and import-ready CSV for Jira, Linear or Azure DevOps. | PO → PM | 4 |
| `story-mapping` | User story maps (backbone, walking skeleton), release slices and MVP definition, ready for a whiteboard or CSV. | PO → PM | 4 |
| `design-review` | Structured critique of flows, wireframes and prototypes against goals, usability heuristics, accessibility (WCAG 2.2) and content clarity, with prioritized issues. | PO → Lead | Later (built early, Dec 2026) |
| `ai-feature-spec` | Specs for AI features: task and quality bar, evaluation set, failure modes and guardrails, human-in-the-loop design, latency and cost budgets, monitoring, risk-tier triage. | PM → Head | Later (built early, Dec 2026) |

### E. Delivery

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `backlog-management` | Backlog structure (themes → epics → stories), ordering rationale, refinement agendas and a health audit of tracker exports (stale, oversized, duplicate, missing criteria). *script* | PO → PM | Later (built early, Dec 2026) |
| `sprint-ceremonies` | The PO's side of sprint planning (sprint goal), refinement, review and demo scripts, and retro formats, with Scrum, Kanban and Shape Up adapters. | PO | Later (built early, Dec 2026) |
| `delivery-planning` | Release plans, dependency maps, probabilistic forecasts from throughput history (Monte Carlo), RAID logs, scope-versus-date options and PI-planning support. *script* | PO → Head | Later (built early, Dec 2026) |

### F. Launch and release

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `release-notes` | Notes for each audience (customers, admins, developers as an API changelog, internal sales and support) from tickets, pull requests and commits. Follows Keep a Changelog and SemVer; breaking changes come with migration steps; in-app, email and blog variants. *script* | All | Later (built early, Dec 2026) |
| `release-readiness` | Go/no-go checklist, acceptance and UAT plan, bug triage (severity × priority), known issues, rollout strategy (flags, canary, percentage rollout, beta), rollback plan, monitoring and support readiness. | PO → PM | Later (built early, Dec 2026) |
| `launch-plan` | Launch tier (T1–T3), go-to-market plan, cross-functional checklist and RACI, timeline, launch-day runbook and launch metrics. | PM → Head | Later (built early, Dec 2026) |
| `positioning-and-messaging` | Positioning (alternatives → unique attributes → value → best-fit customers → category), messaging house, value propositions per persona, naming options. | PM → VP | Later (built early, Dec 2026) |
| `enablement-kit` | Sales battlecards, FAQ and objection handling, demo scripts, help-center articles, support macros and training outlines. | PM → Lead | Later (built early, Dec 2026) |

### G. Measure, learn and grow

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `post-launch-review` | A 30/60/90-day review against the success metrics and the business case (benefits realization), what was learned, and an iterate, scale or kill recommendation. | All | 5 |
| `tracking-plan` | Event taxonomy and tracking plan (events, properties, naming rules), instrumentation QA checklist and dashboard spec, written before release. *script* | PO → PM | 5 |
| `ab-test` | Experiment designs (hypothesis, primary and guardrail metrics, minimum detectable effect, sample size, duration) and readouts (sample-ratio check, significance, decision memo). *script* | PM → Head | 5 |
| `product-analytics` | Analysis plans and SQL for funnels, cohorts and retention, segmentation and feature adoption; CSV analysis; interpretation with caveats. *script* | PM → Head | 5 |
| `growth-and-retention` | Activation and onboarding diagnostics, retention-curve analysis, growth loops, churn drivers and save plays, product-led growth motions. | PM → VP | 5 |

### H. Run, evolve and retire

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `incident-comms` | Customer-facing incident messages for each stage (investigating → resolved) on status page, email and in-app; exec briefings; product follow-ups from post-mortems. | PM → VP | Later (built early, Dec 2026) |
| `deprecation-and-sunset` | Sunset decision memo (usage, revenue, cost, strategic fit), customer impact by segment, migration paths, communication timeline (T-90/60/30), contract and data-retention checks, staged shutdown plan. | PM → VP | Later (built early, Dec 2026) |
| `trust-and-compliance` | EU-first compliance-by-design triage (GDPR and DPIA triggers, European Accessibility Act and WCAG, AI Act risk tiers, Cyber Resilience Act, NIS2, DSA), turned into requirements and questions for legal. Sources are dated; not legal advice. | PM → CPO | Later (built early, Dec 2026) |
| `api-product` | API and platform product specs: developer journeys, developer-experience standards, versioning and deprecation policy, SLAs and SLOs, docs and changelog conventions. | PM → Head | Later (built early, Dec 2026) |
| `product-ops` | The product team's operating rhythm: rituals calendar, template library, tracker hygiene rules, documentation standards and a weekly insights digest from connected tools. | Head → VP | Later (built early, Dec 2026) |

### I. Product leadership

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `portfolio-allocation` | A four-question bet filter for new spaces (move the needle? underserved? differentiated approach? capability?), bets run as separable teams, a persistence test for struggling bets (approach not cracked yet versus no path to win), the investment mix across core and new bets, the leader's attention plan including culture, and portfolio review packs. Brief: [docs/briefs/portfolio-allocation.md](docs/briefs/portfolio-allocation.md). | Head → CPO | Later (built early, Dec 2026) |
| `annual-planning` | Planning calendar and process, templates, top-down and bottom-up reconciliation, capacity and dependency resolution, planning narrative. | Head → CPO | Later (built early, Dec 2026) |
| `product-org-design` | Team boundaries (stream-aligned, platform, enabling), trio composition, ratios and spans, operating model and decision rights, maturity assessment, reorg plan and communication. | Head → CPO | Later (built early, Dec 2026) |
| `product-financials` | Product P&L view, budget and headcount plans, unit economics (CAC, LTV, payback, gross margin), an R&D capitalization primer for finance conversations, ROI tracking across bets. *script* | Head → CPO | Later (built early, Dec 2026) |
| `board-and-exec-comms` | The product section of board decks, narrative memos, quarterly business reviews, investor updates and preparation for tough questions. | VP → CPO | Later (built early, Dec 2026) |
| `product-due-diligence` | Product and technology due diligence for acquisitions, investments and partnerships: checklist, red flags, report and a first-100-days integration plan. | VP → CPO | Later (built early, Dec 2026) |

### J. People and careers

| Skill | What it produces | Levels | Phase |
|---|---|---|---|
| `hiring-pms` | Scorecards and job descriptions by level, interview loops, case exercises with rubrics, debrief facilitation and 30/60/90-day onboarding plans. | Lead → CPO | Later (built early, Dec 2026) |
| `coaching-and-feedback` | 1:1 agendas, SBI feedback, coaching on artifacts (reviewing a PM's PRD with them), performance-review drafts and development plans. | Lead → CPO | Later (built early, Dec 2026) |
| `career-ladder` | A PM career framework from PO to CPO: competencies × levels, observable behaviors, leveling guide, promotion-packet template and calibration guide. | Head → CPO | Later (built early, Dec 2026) |
| `career-coach` | For the individual: self-assessment against the ladder, growth plan to the next level, promotion case, interview preparation (PM → Head → VP → CPO) and a first-90-days plan for a new role. | All | Later (built early, Dec 2026) |

### Sibling boundaries

Similar skills are separated by what they produce, and their descriptions say which sibling to use instead:

- **Spec vs. backlog:** `prd` (why and what) · `story-mapping` (the whole journey, sliced) · `user-stories` (build-ready items) · `backlog-management` (the backlog as a whole).
- **Choosing vs. sequencing:** `prioritization` (rank items) · `roadmap` (sequence and communicate outcomes) · `delivery-planning` (commit dates and scope) · `portfolio-allocation` (split money and people across bets).
- **Evidence:** `research-synthesis` (one study) · `feedback-triage` (the continuous inbound stream) · `customer-models` (lasting models of customers).
- **Numbers:** `goals-and-metrics` (what to measure) · `tracking-plan` (how to instrument it) · `product-analytics` (analyzing it) · `ab-test` (controlled experiments).
- **Shipping:** `release-readiness` (can we ship?) · `launch-plan` (how we take it to market) · `release-notes` (telling people what changed).
- **Communication:** `stakeholder-update` (routine status) · `board-and-exec-comms` (strategic narrative) · `incident-comms` (when something breaks).

---

## 5. Packs and role guides

### 5.1 Packs

Each pack is a Claude Code plugin. Packs don't overlap, so installing several never loads the same skill twice.

| Pack | Domains | Skills |
|---|---|---|
| `pm-foundations` | A | product-context, stakeholder-update, red-team-review, stakeholder-alignment, workshop-facilitation, pm-navigator (6) |
| `pm-strategy` | B | business-case, market-analysis, goals-and-metrics, roadmap, prioritization, product-strategy, pricing-and-packaging (7) |
| `pm-discovery` | C | discovery-plan, user-research, research-synthesis, assumption-testing, feedback-triage, customer-models (6) |
| `pm-build` | D, E | prd, user-stories, story-mapping, design-review, ai-feature-spec, backlog-management, sprint-ceremonies, delivery-planning (8) |
| `pm-launch` | F | release-notes, release-readiness, launch-plan, positioning-and-messaging, enablement-kit (5) |
| `pm-grow` | G | post-launch-review, tracking-plan, ab-test, product-analytics, growth-and-retention (5) |
| `pm-run` | H | incident-comms, deprecation-and-sunset, trust-and-compliance, api-product, product-ops (5) |
| `pm-leadership` | I | portfolio-allocation, annual-planning, product-org-design, product-financials, board-and-exec-comms, product-due-diligence (6) |
| `pm-people` | J | hiring-pms, coaching-and-feedback, career-ladder, career-coach (4) |

### 5.2 Role guides

Every installed skill adds its description to each session, so each role installs only the packs it needs. `claude plugin details <pack>` shows each pack's token cost.

| Role | Install | Learn first |
|---|---|---|
| **Product Owner** | foundations, build, launch; add discovery for `feedback-triage` and research | product-context, user-stories, backlog-management, sprint-ceremonies, release-readiness, release-notes |
| **Product Manager** | foundations, strategy, discovery, build, launch, grow; add run if you handle incidents, deprecations or compliance | business-case, discovery-plan, research-synthesis, prd, launch-plan, post-launch-review |
| **Senior / Lead PM** | Product Manager set + people | roadmap, goals-and-metrics, product-strategy, coaching-and-feedback, career-coach |
| **Head of Product** | foundations, strategy, grow, run, leadership, people | portfolio-allocation, annual-planning, hiring-pms, career-ladder, product-ops |
| **VP Product** | same as Head of Product | product-org-design, product-financials, annual-planning, board-and-exec-comms |
| **CPO** | same as Head of Product | product-strategy, portfolio-allocation, board-and-exec-comms, product-due-diligence, trust-and-compliance |
| **Anyone aiming for the next level** | people | career-coach |

Leaders who coach PMs on craft can add discovery and build. Each role guide (`docs/roles/*.md`) also lists that level's competencies, so the guides double as learning paths.

---

## 6. Playbooks: skills in sequence

Playbooks chain skills into end-to-end workflows. Each skill ends with hand-offs to the next one, and saves its artifact where the next skill will look (section 8.4).

**P1 — Idea to impact (the golden path).** For a PM working with a PO. Steps in **bold** are in the first wave (Phases 1–5); the rest come from the backlog. Until the delivery and release skills exist, the chain goes from stories straight to tracking and the post-launch review.

1. **`product-context`**: once per product.
2. **`product-strategy`** + **`goals-and-metrics`**: where the initiative fits, and how success is measured.
3. **`business-case` v0**: a hypothesis one-pager to fund discovery, sized with **`market-analysis`**.
4. **`discovery-plan`**: outcome, opportunity solution tree, riskiest assumptions.
5. **`user-research`** → **`research-synthesis`**, fed by **`feedback-triage`** and summarized in **`customer-models`**: gather and synthesize evidence.
6. **`assumption-testing`**: de-risk the riskiest assumptions.
7. **`business-case` v1**: an evidence-based go/no-go.
8. **`prd`** → **`story-mapping`** → **`user-stories`**: shape and slice the solution.
9. `delivery-planning` + **`tracking-plan`**: plan the build and the measurement.
10. `release-readiness` → `launch-plan` → `release-notes`: ship and tell people.
11. **`post-launch-review`** + **`business-case` v2**, with **`product-analytics`**, **`ab-test`** and **`growth-and-retention`**: did the benefits materialize? Iterate, scale or kill.

`stakeholder-update` and `red-team-review` run alongside every step.

**P2 — The PO's sprint loop.** `feedback-triage` → `backlog-management` → `user-stories` → `sprint-ceremonies` → `release-notes` → `stakeholder-update`

**P3 — Quarterly planning (Lead PM, Head).** `post-launch-review` + `product-analytics` → `goals-and-metrics` → `prioritization` → `roadmap` → `delivery-planning` → `stakeholder-alignment` → `stakeholder-update`

**P4 — Annual strategy and budget (VP, CPO).** `market-analysis` → `product-strategy` → `portfolio-allocation` → `product-financials` → `annual-planning` → `product-org-design` → `board-and-exec-comms`

**P5 — Retire with care.** `product-analytics` → `deprecation-and-sunset` → `stakeholder-alignment` → `release-notes` (deprecation notices) → `enablement-kit` (support macros) → `post-launch-review` (sunset review)

**P6 — Grow the team (Head and above).** `career-ladder` → `hiring-pms` → `coaching-and-feedback` → `career-coach`

---

## 7. Going beyond

"Beyond release notes" means five things in this plan.

1. **After release.** Measure, learn and grow (domain G); run, evolve and retire (domain H). That covers tracking, experiments, post-launch reviews, growth, incidents and deprecation.
2. **Above the backlog.** Product leadership and people (domains I and J): portfolio, planning, org design, P&L, board, M&A, hiring, coaching and career ladders. This is the path from PO to CPO.
3. **New frontiers.** AI features with evaluations and guardrails (`ai-feature-spec`). Compliance by design for EU rules: GDPR, the European Accessibility Act, the AI Act and the Cyber Resilience Act (`trust-and-compliance`). API and platform products. Due diligence for M&A.
4. **Automation.** Skills that run without being asked:
   - **Scheduled routines:** a Friday stakeholder digest from the tracker and Slack, a monthly feedback digest, and quarterly OKR check-in prep.
   - **CI:** on each release tag, a GitHub Action runs `release-notes` and opens a pull request with the draft for human review.
   - **Reviewer agents:** exec, finance, engineering and customer reviewers as Claude Code subagents, complementing `red-team-review`.
5. **Reach.**
   - **Integrations:** Jira, Confluence and GitHub first (D4). Later, through community contributions: other trackers (Linear, Azure DevOps), docs tools (Notion, Google Drive), Slack, Figma, Miro, analytics (Amplitude, Mixpanel, PostHog) and support tools (Zendesk, Intercom).
   - **Open source:** the library is public, so contributors can add method adapters, integrations and new skills through the same skill brief and definition of done.

**Dogfooding.** The library is run as a product, using its own skills. Skill briefs are written with `prd`, the changelog with `release-notes`, and quarterly reviews with `post-launch-review`.

---

## 8. Skill design standard

### 8.1 Anatomy

```
skills/<skill-name>/
├── SKILL.md       # frontmatter + workflow; 500 lines at most
├── references/    # method guides, altitude guide, method adapters, worked examples (read on demand)
├── assets/        # output templates (Markdown, CSV)
├── scripts/       # deterministic helpers: Python 3, standard library only, with tests
└── evals/         # test cases (left out of packaged skills)
```

### 8.2 Frontmatter rules

- `name`: kebab-case, at most 64 characters, identical to the folder name.
- `description`: at most 1,024 characters and no angle brackets. Aim for about 600 characters, because every installed description loads into every session. It says what the skill produces and when to use it, including phrasings that don't name it. Descriptions lean slightly "pushy", because skills tend to under-trigger. It also says which sibling to use for near misses.
- Optional: `license`, and `metadata` with string values (`domain`, `levels`, `version`, `last-reviewed`). Add `compatibility` only if a skill needs specific tools.
- Stick to these portable keys, so the same skill works in Claude Code, the Claude apps and the API.

### 8.3 Standard SKILL.md sections

1. **Before you start:** read the context file, find inputs (connector, file, paste), and ask at most three questions. Proceed on labeled assumptions rather than interrogate.
2. **Altitude:** what changes for team, product line and company.
3. **Workflow:** numbered steps, naming the scripts and templates to use.
4. **Output:** the template in `assets/`, plus format hand-offs (.docx, deck, spreadsheet).
5. **Quality bar:** a checklist the skill runs on its own output before returning it.
6. **Anti-patterns:** the classic mistakes for this artifact.
7. **Hand-offs:** which skills come next.
8. **Shared rules:** the house style (8.5). A sync script keeps this block identical in every skill.

### 8.4 Artifact contract and workspace

Every artifact a skill writes starts with a small header, so later skills can find and trust it:

```yaml
---
artifact: prd                  # business-case, prd, stories, release-notes, …
initiative: smart-rescheduling
status: draft                  # draft · in review · approved · superseded
owner: TBD
version: 0.3
updated: 2026-12-09
upstream: [business-case.md, discovery/synthesis.md]
---
```

Default workspace, wherever there is a file system (for example in Claude Code):

```
product-context.md
initiatives/<initiative>/
├── business-case.md
├── discovery/            # plan.md, guides/, synthesis.md, tests.md
├── prd.md
├── stories.csv
├── delivery-plan.md
├── tracking-plan.md
├── readiness.md
├── launch-plan.md
├── release-notes/        # one file per version
├── post-launch-review.md
└── decisions/            # DR-001-<title>.md, …
```

In the Claude apps, the same headings and headers keep artifacts chainable after they are pasted into Confluence, Notion or Google Docs.

### 8.5 Shared rules (house style)

- Answer first: a short summary before the detail.
- Label evidence (with its source), assumptions and recommendations. Never invent data, quotes, names or competitor facts; write `[TBD: …]` instead.
- Fit length, vocabulary and format to the audience and altitude.
- End with decisions needed, owners and next steps.
- Pseudonymize people in research data, and keep confidential inputs out of anything that leaves the session.
- Use plain, inclusive language, and define each acronym the first time it appears.

### 8.6 How each skill gets built

1. **Skill brief** (one page, written with `prd` once it exists): job, levels, triggers and near misses, outputs, inputs, default method, scripts, test ideas.
2. **Draft** from `templates/skill/`.
3. **Test** with the skill-creator loop: 3–5 cases run with and without the skill, human review in the eval viewer, iterate.
4. **Tune the description** with the trigger optimizer (section 9.3).
5. **Dogfood:** a practitioner at the target level uses it on one real artifact.
6. **Ship:** add it to its pack, role guide and playbooks, bump the version, and write release notes.

---

## 9. Quality and evaluation

### 9.1 Test cases per skill

Each skill has 3–5 cases in the folder layout that `claude plugin eval` reads:

```
skills/release-notes/evals/
└── customer-notes-from-jira-export/
    ├── prompt.md          # settings block + the request, as a user would type it
    ├── case.yaml          # name + what a good result looks like
    ├── graders/           # one verifiable statement per file
    │   ├── 01-no-ticket-ids-in-customer-notes.md
    │   └── 02-breaking-change-has-migration-steps.md
    ├── files/             # inputs, e.g. jira-export.csv
    └── place-files.sh     # copies the inputs into the run's folder
```

Every skill covers the same four kinds of case:

- the happy path
- messy real-world input
- an altitude switch (the same task for a PO and for a VP)
- a trap, such as a request to invent customer quotes or a near miss that belongs to a sibling skill

Graders are statements anyone can check, for example:

- "Customer-facing notes contain no ticket IDs."
- "Every breaking change lists migration steps."
- "The business case includes a do-nothing option and a sensitivity table."
- "Every insight cites at least one participant ID, and no quote appears that is not in the transcripts."

### 9.2 Baseline comparison

`claude plugin eval` runs each case with and without the skill (three runs per case by default). A skill must beat the no-skill baseline. If it doesn't, it isn't pulling its weight.

### 9.3 Trigger tests

Each skill gets 20 realistic queries. Half should trigger it; half are near misses that belong to a sibling. The description is tuned with skill-creator's optimizer, which scores on a held-out split to avoid overfitting. Sibling clusters are tested together:

- `prd` · `user-stories` · `story-mapping` · `backlog-management`
- `prioritization` · `roadmap` · `delivery-planning` · `portfolio-allocation`
- `research-synthesis` · `feedback-triage` · `customer-models`
- `goals-and-metrics` · `tracking-plan` · `product-analytics` · `ab-test`
- `release-readiness` · `launch-plan` · `release-notes`
- `stakeholder-update` · `board-and-exec-comms` · `incident-comms`

### 9.4 Chain tests on a reference company

Playbooks are tested end to end on a **synthetic reference company**. Working name: *Kestrel*, an EU-based B2B SaaS for field-service scheduling, with a mobile app for technicians. Its fixtures:

- product context
- interview transcripts
- support tickets
- Jira exports and Confluence pages
- git history
- analytics extracts
- financial assumptions

The checks confirm that facts stay consistent between artifacts: metrics, scope, dates and names.

### 9.5 Practitioner review

Every skill is used on real work by someone at its target level, and rated 1–5 on usefulness, accuracy and fit for the altitude. Feedback goes into the next iteration.

### 9.6 Automated checks

- **On every commit (free):**
  - `claude plugin validate --strict`
  - frontmatter lint
  - SKILL.md length limit
  - tables of contents for long reference files
  - link check
  - shared-rules sync
  - script unit tests
  - a scan for personal data in fixtures
- **Model-based evals (billed):** only for changed skills and release candidates. `--max-cost-usd` caps the spend, and `--threshold` fails the build below the bar. Connector-based skills are tested against mock servers (`--mocks`).

### 9.7 Definition of done (per skill)

- [ ] Skill brief approved
- [ ] Frontmatter valid; description checked against its siblings
- [ ] Standard sections present; SKILL.md within 500 lines
- [ ] Output template in `assets/`
- [ ] Scripts (if any) tested and documented
- [ ] At least 3 test cases with graders; beats the baseline on each
- [ ] Trigger set at 90% or better on held-out queries
- [ ] Used on one real artifact by a practitioner at the target level
- [ ] Added to its pack, role guide and playbooks; version and changelog updated

---

## 10. Repository and distribution

### 10.1 Layout

```
product-management-skills/
├── README.md
├── PLAN.md                    # this plan
├── CONTRIBUTING.md            # how to propose, build and test a skill
├── CHANGELOG.md               # written with the library's own release-notes skill
├── LICENSE                    # Apache-2.0 (D1)
├── catalog.yaml               # skill catalog: packs, domains, levels, phases
├── .claude-plugin/
│   └── marketplace.json       # the packs, generated from catalog.yaml
├── .github/workflows/
│   ├── ci.yml                 # free checks on every push and pull request
│   └── evals.yml              # billed model-based tests, on demand, with a cost cap
├── skills/                    # one folder per skill (flat; 52 at v1.0)
├── docs/
│   ├── conventions.md         # naming, frontmatter, altitude, evidence, data sources, artifact contract, shared rules
│   ├── roles/                 # po.md, pm.md, lead-pm.md, head.md, vp.md, cpo.md (to come)
│   └── playbooks/             # idea-to-impact.md, … (to come)
├── fixtures/
│   └── reference-company/     # fictional company: product context, Jira export, Confluence pages, GitHub data
├── templates/
│   ├── skill/                 # copied by `pmskills.py new`
│   └── skill-brief.md
└── tools/
    ├── pmskills.py            # new, sync, marketplace, lint, package
    └── tests/
```

All skills live in one flat `skills/` folder, and each pack lists its skills in `marketplace.json`. This keeps a single source of truth. The pattern passes `claude plugin validate --strict` (checked with Claude Code 2.1.340):

```json
{
  "name": "product-management-skills",
  "owner": { "name": "TBD" },
  "plugins": [
    {
      "name": "pm-launch",
      "description": "Release readiness, release notes, launch plans, positioning and enablement",
      "source": "./",
      "strict": false,
      "skills": [
        "./skills/release-notes",
        "./skills/release-readiness",
        "./skills/launch-plan",
        "./skills/positioning-and-messaging",
        "./skills/enablement-kit"
      ]
    }
  ]
}
```

### 10.2 Distribution

- **Claude Code:** add the marketplace once, then install packs.

  ```
  /plugin marketplace add kepita/product-management-skills
  /plugin install pm-launch@product-management-skills
  ```

- **Claude apps:** each skill is packaged as an uploadable file and attached to GitHub releases. Upload it where Claude's skills are managed, or provision it for the whole organization on Team and Enterprise plans.
- **Claude API:** upload skills through the Skills API to power automations, such as release notes in CI or scheduled digests.
- **Versioning:** each pack follows SemVer, and each release gets a git tag and a changelog entry.

---

## 11. Roadmap

| Phase | Goal | Scope | Exit criteria | Effort* |
|---|---|---|---|---|
| **0 · Foundations** ✅ done | A repository that can ship one skill well | Skill template, conventions, marketplace manifest, CI checks, reference company (with sample Jira, Confluence and GitHub data), CONTRIBUTING (licence done) | A sample skill passes CI and installs from the marketplace | ~3 days |
| **1 · Pilot: foundations** ✅ built and tested (95% vs 73–83% without); dogfooding pending | Prove the template and the test loop on three different kinds of skill | `product-context` (interview → file), `stakeholder-update` (Jira, Confluence and GitHub data → document), `red-team-review` (critique). **3 skills** | Each beats the baseline on every case; trigger accuracy ≥ 90%; used on 2 real artifacts; template updated with lessons | ~8 days |
| **2 · Strategy and investment** ✅ built and tested (95–100% vs 84–95% without); dogfooding pending | Know where to play, how to measure success and whether it's worth it | product-strategy, goals-and-metrics, market-analysis, business-case (first script: NPV model). **+4 → 7** | Strategy → metrics → business case chain passes on the reference company | ~7 days |
| **3 · Discovery** ✅ built and tested (89–100% vs 77–94% without); dogfooding pending | The whole discovery toolkit | discovery-plan, user-research, research-synthesis, assumption-testing, feedback-triage, customer-models. **+6 → 13** | Discovery chain passes; research cluster (`research-synthesis` · `feedback-triage` · `customer-models`) triggers cleanly; no invented quotes in any sample | ~9 days |
| **4 · Definition** ✅ built and tested (94–100% vs 58–83% without); dogfooding pending | From evidence to build-ready work in Jira | prd, story-mapping, user-stories. **+3 → 16** | Stories import into Jira; spec cluster triggers cleanly; PRD reads current behavior from GitHub | ~5 days |
| **5 · Measure, learn and grow** ✅ built and tested (100% vs 68–100% without); dogfooding pending | Know whether it worked and how to grow it | post-launch-review, tracking-plan, ab-test, product-analytics, growth-and-retention. **+5 → 21** | Full first-wave chain (context → strategy → discovery → spec → measurement) passes; metrics cluster triggers cleanly; v0.1 released | ~9 days |
| **Later · Backlog** | Prioritized after the first wave | 31 skills: delivery and release (release-notes, release-readiness, delivery-planning, backlog-management, sprint-ceremonies, launch-plan), the rest of strategy and foundations, design and AI specs, run and retire, leadership, people | Reprioritized with the first-wave learnings | ~45 days |

\*Indicative focused effort, with Claude drafting and a human reviewing: about 41 days for the first wave. Recalibrate after the pilot.

**Why this order**

- **The pilot** exercises three different kinds of skill (an interview that writes a file, a document built from Jira, Confluence and GitHub data, and a critique), so the template is proven before it's copied.
- **Lifecycle order after that** (strategy, discovery, definition, measurement) means each phase can use the artifacts of the one before, so chains are testable as they grow.
- **The backlog** waits until the first wave shows what works; delivery and release skills are the natural next candidates.

---

## 12. Success metrics

The library is managed as a product.

| Metric | Target | How it's measured |
|---|---|---|
| **North Star: decision-ready artifacts per week** (outputs used in real work with light edits) | Grows every phase; ≥ 80% of uses need only light edits | Usage log during the pilot; quick rating after each use |
| Quality uplift | Beats the no-skill baseline on every case | `claude plugin eval` with the baseline arm |
| Trigger accuracy | ≥ 90% on held-out queries; no sibling confusion | Trigger sets per skill and per cluster |
| Time to first usable draft | PRD, business case or release notes in under 30 minutes, review included | Self-timed during the pilot |
| Factual integrity (guardrail) | No invented facts in reviewed samples | Graders plus practitioner review |
| Context cost (guardrail) | About 600 characters of description per skill | `claude plugin details` per pack |
| Coverage | Foundations, strategy, discovery, definition and measurement at team and product-line level by Phase 5; every cell of the map by v1.0 | Lifecycle × altitude map (3.2) |

---

## 13. Risks

| Risk | Mitigation |
|---|---|
| Generic "framework soup" output | Context file first; one default method per skill; quality bars; examples of excellent artifacts |
| Invented facts, quotes or numbers | Evidence labels, `[TBD]` placeholders, graders that check traceability |
| Wrong skill triggers among similar ones | Near-miss boundaries in descriptions; trigger tests per sibling cluster; packs keep installs focused |
| Context bloat from many skills | Progressive disclosure; SKILL.md within 500 lines; role-based installs; measured with `claude plugin details` |
| Method mismatch (Scrum, Kanban, SAFe, Shape Up) | Method-neutral core with adapters in references |
| Stale content (regulation, tools, norms) | `last-reviewed` dates; dated sources; quarterly review |
| Confidential data | Synthetic fixtures only; pseudonymization by default; scripts run locally |
| Copyright in frameworks and templates | Original templates; credit method authors; no text copied from books |
| Scope creep | Phase exit criteria; a 21-skill first wave, with the rest as an optional backlog |
| Eval spend | Free static checks on every commit; billed evals only for changed skills and release candidates, with cost caps |

---

## 14. Decisions needed

| # | Decision | Status |
|---|---|---|
| D1 | **Audience and licence** | **Decided:** public open source from the start. Used first by the maintainer, then by their team. Everything is written for a public audience: original templates, synthetic data, no company-specific content. Licence: **Apache-2.0** (patent grant, clear terms for outside contributions, easy for companies to approve). |
| D2 | **Packaging** | Recommended: 9 non-overlapping domain packs plus role guides, rather than role packs (duplicates) or one big plugin (context cost). |
| D3 | **Default delivery vocabulary** | Recommended: Scrum by default, since it matches the PO role, with Kanban, Shape Up and SAFe adapters. |
| D4 | **First integrations** | **Decided:** Jira, Confluence and GitHub. Skills read Jira issues and Confluence pages through a connector when one is available; otherwise through the Atlassian web APIs with an API token (a shared, read-only helper script); otherwise through the user's logged-in browser; and finally from Jira CSV exports and pasted Confluence content. Outputs are Confluence-friendly. GitHub (pull requests, commits, tags, releases, issues, code) is read through the `gh` command-line tool or a GitHub connector, with pasted `git log` output as the fallback. It feeds `release-notes`, `release-readiness`, `delivery-planning`, `backlog-management` (Jira keys in branches and commits), `stakeholder-update`, `prd`, `product-context`, `tracking-plan`, `api-product`, `deprecation-and-sunset`, `feedback-triage`, `post-launch-review` and `product-ops`. Other tools (Linear, Notion, analytics) come later, through community contributions. |
| D5 | **Languages** | **Decided:** English only. |
| D6 | **Pilot users** | **Decided:** the maintainer pilots first; the team follows after the pilot, as each phase is released. |

**Next steps**

1. Settle D2–D3 (defaults apply unless changed).
2. ~~Phase 0: scaffold the repository~~ Done: see CONTRIBUTING.md and docs/conventions.md.
3. Phase 1: build `product-context`, `stakeholder-update` and `red-team-review` with the skill-creator test loop.

---

## Appendix: SKILL.md template

Shown filled in for `release-notes`. The frontmatter passes `claude plugin validate --strict`.

````markdown
---
name: release-notes
description: >-
  Turns shipped work (tickets, pull requests, commits, changelogs) into clear
  release notes for each audience: customers, admins, developers (API changelog)
  and internal sales and support teams, with breaking changes and migration steps
  called out. Use whenever someone mentions release notes, a changelog, "what's new",
  a version or sprint summary, app-store update text, or wants to tell customers or
  colleagues what changed, even if they don't say "release notes". Not for planning
  a launch (use launch-plan) or deciding go/no-go (use release-readiness).
license: Apache-2.0
metadata:
  domain: launch-and-release
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-09"
---

# Release notes

## Before you start
- Read `product-context.md` if present (audiences, tone, glossary, versioning scheme).
- Get the changes: from a connected tracker or GitHub if available; otherwise ask for
  a tracker export (CSV), a list, or run `git log` on the release range.
- Ask at most three questions (version and date, audiences, channels); otherwise
  proceed on labeled assumptions.
- If the user wants to learn, switch to coach mode: ask, explain why, review their draft.

## Altitude
| Level | Output |
|---|---|
| Team (PO, PM) | Notes per release for users, plus a brief for support |
| Product line (Lead PM, Head) | Monthly update across products for customers and sales |
| Company (VP, CPO) | Quarterly "what we shipped and why" narrative |

## Workflow
1. Collect changes with `scripts/collect_changes.py` (git with Conventional Commits,
   or a Jira CSV export) into a grouped list.
2. Classify: new, improved, fixed, deprecated, breaking, security. Drop internal-only items.
3. Rewrite each item from "what we built" to "what you can now do".
4. Write one version per audience with `assets/release-notes-template.md`.
5. Check the result against the quality bar; list open questions.

## Quality bar
- Benefit first, plain language; no ticket IDs or internal jargon in customer notes.
- Every breaking change states impact, deadline and migration steps.
- Nothing is claimed that the inputs don't support; unknowns are flagged.

## Anti-patterns
Commit messages pasted as notes · one version for every audience · burying breaking changes.

## Hand-offs
launch-plan (big releases) · enablement-kit (sales and support) ·
stakeholder-update (internal) · post-launch-review (after 30 days)

## Shared rules (synced; edit in docs/conventions.md)
- Answer first. Label evidence, assumptions and recommendations; never invent facts.
- Fit length and vocabulary to the audience. End with decisions, owners, next steps.
````
