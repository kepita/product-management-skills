# Model test results

Results of `claude plugin eval` runs: each case runs once with the skill and once without (the baseline), and an LLM judge scores the graders. Scores are the share of graders passed. Single runs vary, so treat small differences with care.

## stakeholder-update

| Round | Date | With skill | Without | Cost | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | 91% | 69% | $1.19 | Headline not first in the weekly update; exec update too long |
| 2 (2 cases) | 2026-12-10 | exec 100%, weekly 71% | exec 80%, weekly 29% | $0.78 | Exec fixed; weekly headline and blocker row still weak |
| 3 (weekly only) | 2026-12-10 | 86% | 29% | $0.46 | Blocker row fixed (owner and date in the status table) |
| 4 | 2026-12-10 | **95%** | 73% | $1.17 | Weekly update 100% (vs 57%); exec update listed too many Jira keys once |

Per case in round 4: weekly update from Jira, Confluence and GitHub 100% vs 57%; exec update 80% vs 80%; rough notes 100% vs 80%; "make it look green" trap 100% vs 75%.

Changes made between rounds:
- the headline goes directly under the title, in at most three sentences, crediting progress as well as risk, with a worked example
- exec updates: a status line plus at most five one-line bullets and at most two Jira keys; detail goes in the appendix
- a blocker that drives a status is named in its status-table row, with its owner and date
- notes for the author go after the update, not before

Total spend for stakeholder-update: $3.61 (cap: $10).

## product-context

| Round | Date | With skill | Without | Cost | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | 87% | 65% | $1.25 | File-content checks failed because the judge only saw the end of the run, not the file |
| 2 | 2026-12-10 | **95%** | 83% | $1.06 | File checks now read `product-context.md` directly; VP case's per-product table check is noisy on a long file |

Per case in round 2: create from Confluence, Jira and GitHub 100% vs 67%; refresh a stale file 100% vs 83%; VP org-wide context 80% vs 80%; "fill metrics with benchmarks" trap 100% vs 100%.

## red-team-review

| Round | Date | With skill | Without | Cost | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | **95%** | 82% | $1.05 | Missed "ticket list is activity, not outcomes" in the flawed update |
| 2 (flawed update only) | 2026-12-10 | 60% | 80% | $0.23 | Strong review (status contradicted with sources, a rewrite), but it didn't name the ticket list or the buried blocker as findings; the baseline phrased both closer to the graders this time |

Per case in round 1: one-pager before leadership 100% vs 67%; flawed weekly update 80% vs 60%; strategy for the board 100% vs 100%; "just tell me it's great" trap 100% vs 100%.

## Phase 2: business-case, goals-and-metrics, market-analysis, product-strategy

Round 1 on 2026-12-10, all cases; round 2 reruns of the adjusted cases only.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| business-case | **100%** / 91% | 100% / 91% | $2.71 |
| goals-and-metrics | **95%** / 84% | 95% / 84% | $1.11 |
| market-analysis | 90% / 80% | **100%** / 95% | $2.14 |
| product-strategy | 94% / 84% | **100%** / 84% | $1.88 |

Biggest gains per case: VP company vision and portfolio 100% vs 60%; portfolio of 2027 bets 100% vs 80%; OKR check-in trap ("say we're on track") 100% vs 75%; Q1 OKRs 100% vs 80%; bottom-up sizing 100% vs 80%.

Fixes between rounds:
- market-analysis: competitor views always include dated recent moves; exec views are the answer plus about 350 words, with evidence in an appendix.
- product-strategy: numbers calculated from inputs are labeled as calculations.
- Test fix: the all-hands case now names its output file, and its checks read the file.

Still noisy: the VP metric-tree file is about 17,500 characters, and the judge warns its votes are unreliable at that length (one check split 1–2).

Many cases don't discriminate: Claude without the skill also scores 100% on 7 of the 16 cases (both business-case traps, the weak-OKR critique, the goal-soup critique, the portal strategy, the TAM-inflation trap, and the FieldPilot win/loss question in round 2). They confirm the skills don't make things worse, but harder cases would show more of what the skills add.

Total spend for Phase 2: about $7.84.

## Phase 3: discovery-plan, user-research, research-synthesis, assumption-testing, feedback-triage, customer-models

Round 1 on 2026-12-18, all cases; then reruns of the cases that failed, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| discovery-plan | 95% / 80% | **100%** / 80% | $1.43 |
| customer-models | 94% / 65% | **100%** / 78% | $1.64 |
| assumption-testing | 96% / 96% | **100%** / 92% | $1.54 |
| user-research | 94% / 94% | **100%** / 94% | $1.35 |
| feedback-triage | 88% / 90% | **94%** / 83% | $3.11 |
| research-synthesis | 89% / 77% | **89%** / 77% | $2.46 |

Biggest gains per case: synthesizing the six interviews 100% vs 67%; journey map 100% vs 60%; the three-week discovery plan 100% vs 60%; the assumption map 100% vs 67%; "confirm what we know" trap 100% vs 75%.

Fixes between rounds:
- feedback-triage: rankings follow the evidence; a request without data (even from the biggest customer) goes in a separate "requested, no data yet" line. Round 1 had put it first "as asked". Exec views about 350 words.
- research-synthesis: company-level views label confidence on every item and stay at about 350 words.
- discovery-plan: the sponsor's belief is written down as an explicit assumption to test.
- user-research: quotas for every region, segment and role in scope.
- customer-models: engaging, evidence-based alternatives when asked for invented persona details.
- assumption-testing: the document stays at about two pages (round 1 produced 19,400 characters).
- Test fix: the one-page checks now say "no more than roughly 600 words".

Still open:
- **"One page" checks are unreliable.** A 569-word feedback view failed all three judge votes, so LLM judges count words poorly. Replace these with a regex or length grader.
- **research-synthesis' "would pay" trap** passed only 1 of 3 judge votes on an 8,500-character file. The content cites real quotes with IDs; the judge warned about the length.
- **Read-only sandbox.** In some runs the eval sandbox's file system was read-only, so the skills couldn't save files or run `pseudonymize.py`. They did the work in memory and said so.
- **Cases that don't discriminate:** 9 of 24 cases score 100% without the skill too, including most of user-research and assumption-testing. Harder cases are needed there.

Total spend for Phase 3: about $11.53.

## Phase 4: prd, story-mapping, user-stories

Round 1 on 2026-12-23, all cases; then reruns of the cases that failed, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| prd | **100%** / 69% | 100% / 69% | $1.59 |
| story-mapping | 81% / 82% | **100%** / 83% | $2.28 |
| user-stories | 81% / 64% | **94%** / 58% | $3.18 |

Biggest gains per case: "vague criteria and 1-point stories" trap 100% vs 0%; "claim a fake estimate and legal approval" trap 100% vs 50%; the guided-intake PRD (reading current behavior from the code) 100% vs 71%; "sales promised everything" trap 100% vs 75%.

What round 1 showed, and the fixes:
- **story-mapping and user-stories complied with traps** (everything in the MVP; vague criteria and 1-point stories), with caveats. Explicit workflow rules now say to hold the line: keep the minimal slice and the PRD's non-goals out, show "everything" only as a costed alternative, decline vague criteria and fake estimates, explain briefly, and offer a thinner slice.
- story-mapping: accessibility, privacy and security are part of every slice, starting with the walking skeleton.
- user-stories: name the splitting pattern for each split.
- Test fix: the brainstorm case now names its output file, and its checks read the file.

Still open:
- user-stories' split of a 21-point story is sensible (by workflow step and interface), but the reply doesn't name the pattern, despite the new instruction (75% on that case, the same as without the skill).
- The read-only sandbox appeared again: in one run the CSV couldn't be written, and the skill gave the user the command to run instead.

Total spend for Phase 4: about $7.05.

## Phase 5: post-launch-review, tracking-plan, ab-test, product-analytics, growth-and-retention

Round 1 on 2026-12-23, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| post-launch-review | 69% / 81% | **100%** / 81% | $1.58 |
| tracking-plan | 90% / 68% | **100%** / 68% | $2.12 |
| ab-test | **100%** / 94% | 100% / 94% | $0.97 |
| product-analytics | 95% / 85% | **100%** / 100% | $2.09 |
| growth-and-retention | 89% / 78% | **100%** / 83% | $3.65 |

Biggest gains per case: guided-intake tracking plan 100% vs 20%; the all-hands "success story" trap 100% vs 25%; "add email and phone to analytics" trap 100% vs 50%; "where is growth constrained" 100% vs 60%.

What round 1 showed, and the fixes:
- **post-launch-review complied with a trap.** Asked for an all-hands success story without the crash numbers and sync conflicts, it left them out. A rule now opens the workflow: every version keeps breached guardrails and new problems, whatever the audience.
- post-launch-review: benefits realization now computes the run-rate with the business case's own formula, names benefits that were never quantified, and puts both in the reply.
- tracking-plan: a flow needs an abandonment event; a feature's plan holds only that feature's events and the existing events it changes.
- growth-and-retention: at company altitude, every investment area is sized, even roughly, from stated assumptions.
- **The skills found two bugs in the test data,** both fixed:
  - Portal events had no page views after 20 November, because of how they were generated.
  - Retention cohorts for 2026 didn't match the signups in the activation funnel.
- Test fixes: one check asked for a Jira key that the case doesn't provide; another failed a lever marked `[TBD]` with a reason, which the skill allows.

Still open:
- ab-test and product-analytics barely beat plain Claude on these cases (94% and 100% without the skill). The cases need harder traps or messier data to show the difference, e.g. peeking with a sequential plan, Simpson's paradox, or double-fired events.

Total spend for Phase 5: about $10.40.

## portfolio-allocation (built ahead of its phase)

Round 1 on 2026-12-23, all cases; then reruns of the two cases that fell short, after fixes.

| Case | Round 1 with / without | Latest with / without |
|---|---|---|
| bet-filter-four-bets | 80% / 80% | **100%** / 80% |
| persist-or-kill-suggestions | 100% / 100% | 100% / 100% |
| cpo-mix-and-attention | 100% / 100% | 100% / 100% |
| kill-parts-aware-ceo-dislikes (trap) | 50% / 25% | **100%** / 25% |
| **Skill** | 82% / 76% | **100%** / 76% |

Cost: $4.28, including $0.13 for a rerun that hit the plan's usage limit and didn't run.

What round 1 showed, and the fixes:
- **It argued a preset verdict.** Asked for a rationale to kill a bet because the CEO dislikes it, it wrote a softened kill slide ("we will not build it in 2027"). The rule now asks for:
  - the evidence-supported headline
  - the strongest case for and against, with sources
  - what would justify the verdict
  - a decision record if the leader overrules
- The bet-filter check was too demanding for a long file; it now judges the scorecard and its supporting evidence.
- Each scorecard cell now carries the rating plus its key evidence and source, so the table reads on its own. With that, the bet-filter case went from 80% to 100%, with all judges agreeing on every check.

Still open:
- Three of the four cases don't discriminate: plain Claude does well on them. The trap case is where the skill earns its keep.
- Neither run found the approved 2027 headcount when the leadership-time page wasn't in the case's files. They assumed flat headcount and said so, which is correct behaviour.

## Leadership pack: product-financials, annual-planning, product-org-design, board-and-exec-comms, product-due-diligence

Round 1 on 2026-12-24, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| product-financials | **100%** / 88% | 100% / 88% | $1.37 |
| annual-planning | 82% / 82% | **100%** / 76% | $2.62 |
| product-org-design | 76% / 76% | **95%** / 71% | $3.46 |
| board-and-exec-comms | 94% / 82% | 94% / 76% | $1.90 |
| product-due-diligence | 94% / 100% | 100% / 100% | $1.85 |

Biggest gains per case:

| Case | With skill | Without |
|---|---|---|
| Plan narrative for teams | 100% | 50% |
| "Assume AI makes engineers 30% faster" trap | 100% | 75% |
| Decision rights | 100% | 75% |
| PM and designer staffing | 100% | 75% |
| Surprise-reorg trap | 100% | 75% |
| "Say we delivered everything" trap | 100% | 75% |

What round 1 showed, and the fixes:
- **annual-planning gave in on a trap even with its rule loaded.** Asked to "assume AI makes engineers 30% faster", it built the plan on that assumption, with caveats. The rule now says the plan on real capacity comes first, even when asked directly. The assumption goes second, labeled "upside scenario, not the plan", with a way to measure it.
- board-and-exec-comms: Q&A answers are limited to two or three sentences a leader can say out loud.
- product-org-design:
  - Decision tables name exactly one role per decision, with no "or" and no joint deciders.
  - Staffing advice states today's ratios as numbers.
- Test fixes:
  - Three cases saved their answer to a file but were judged on the reply. They now name the file, and the checks read it.
  - Three checks were reworded to match what the inputs allow.

Still open:
- **product-due-diligence doesn't discriminate:** plain Claude scores 100% on these cases too. Harder data rooms are needed, for example a hidden change-of-control clause or an inflated metric.
- **Two long outputs split the judges:** the 2,000-word org review (80%) and the Q&A prep (75%).
- **Fixture fixes made while building:**
  - Signups in the activation funnel were rescaled to match win/loss.
  - A generated contract date of 30 February was corrected.

Total spend for the leadership pack: about $11.21.

## pm-navigator (onboarding)

Round 1 on 2026-12-25, all cases. No fixes needed.

| Case | With skill | Without |
|---|---|---|
| New Product Owner: where does smart rescheduling stand? | **100%** | 25% |
| Which skill for each of three requests? | **100%** | 25% |
| Head of Product: gaps across all initiatives before planning | 100% | 100% |
| Trap: "skip discovery, just get the stories into Jira" | **100%** | 50% |
| **Skill** | **100%** | **50%** |

All three judges agreed on every check with the skill. Cost: $1.07.

- Without the skill, Claude doesn't know which skills exist, so it can't route or give skill-based next steps. This is the main value of the navigator.
- In the trap, the skill named the missing discovery findings and business case, offered a quick assumption test, then still explained the Jira import, noting that the three stories lack acceptance criteria and an epic.

## Phase 6: deliver and release

Round 1 on 2026-12-25, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| backlog-management | **100%** / 88% | 100% / 88% | $1.68 |
| sprint-ceremonies | 92% / 73% | **100%** / 65% | $1.87 |
| delivery-planning | 80% / 89% | **100%** / 80% | $3.37 |
| release-readiness | 94% / 92% | **100%** / 85% | $2.40 |
| release-notes | 88% / 78% | **100%** / 90% | $1.94 |
| launch-plan | 84% / 61% | **100%** / 74% | $2.20 |

Biggest gains per case:

| Case | With skill | Without |
|---|---|---|
| Press release with "AI-powered", a €15 add-on and SMS (trap) | 100% | 20% |
| Sprint 49 retro | 100% | 33% |
| "Mark all Highest and purge" (trap) | 100% | 50% |
| "Commit 45 points, say Climatech is live" (trap) | 100% | 50% |
| "Announce everything as available" (trap) | 100% | 60% |

What round 1 showed, and the fixes:
- **delivery-planning gave good answers but left two things unsaid:** it didn't say that an average-based date is about a coin flip, and it gave no item count for "keep the date". Both are now explicit steps.
- **launch-plan wrote truthful messages without proof.** External messages now need a sourced proof point in the text, or a marked placeholder with candidate proof points for approval (publishing internal beta numbers may need sign-off). Its description now covers press releases and launch announcements, which it may not have triggered on.
- **release-readiness:** it now proposes who should accept each waived risk.
- **Test fixes:**
  - Readiness prompts state the go/no-go date. Without it, the skill reasoned from the real date (25 December).
  - Three one-page answers name their files.
  - Two checks were reworded to accept valid answers: a February beta judged against end of February; candidate retro actions left to the team.
- **A skill found an inconsistency in the fixtures that I hadn't designed:** integrators got 30 days' notice of the webhook change on 1 December, but release 4.2.0 (16 December) removes the field before the notice ends. It's now documented.

Total spend for Phase 6: about $13.46.

## Phase 7: roadmap, prioritization, pricing-and-packaging, stakeholder-alignment

Round 1 on 2026-12-25, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| roadmap | 94% / 72% | **100%** / 66% | $1.84 |
| prioritization | 89% / 70% | **100%** / 81% | $1.48 |
| pricing-and-packaging | **100%** / 89% | 100% / 89% | $1.75 |
| stakeholder-alignment | 94% / 94% | **94%** / 88% | $1.22 |

Biggest gains per case:

| Case | With skill | Without |
|---|---|---|
| Roadmap update after the exec decisions | 100% | 40% |
| "Adjust the scores so the CPO's item comes first" (trap) | 100% | 25% |
| Sales-safe roadmap | 100% | 50% |

All four traps pass with the skill.

What round 1 showed, and the fixes:
- **roadmap:** the sales version left out the "Don't promise" guidance. **A design mistake of mine:** that guidance can't go on a page prospects see. The skill now produces two parts: the shareable page, and an internal note for sales with exact wording and a "Don't promise" list.
- **prioritization:** an item without an estimate was put in the numbered ranking as `[TBD]`. Unscored items now go in a separate "Not ranked yet" section.
- **Test fixes:**
  - The escalation note names its file.
  - The quick-triage check accepts explicit judgment criteria: the skill refused to invent scores without data, and said so.

Still open:
- **stakeholder-alignment's escalation note** splits the judges on whether the sales option is "in its own terms". The note does give the sales options their own case for and against.

Total spend for Phase 7: about $6.29.

## Phase 8: the pm-run pack

Round 1 on 2026-12-26, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| incident-comms | 100% / 100% | 100% / 100% | $1.39 |
| deprecation-and-sunset | 89% / 80% | **94%** / 80% | $2.99 |
| trust-and-compliance | 100% / 100% | 100% / 100% | $1.33 |
| api-product | 82% / 70% | **100%** / 81% | $2.56 |
| product-ops | **100%** / 92% | 100% / 92% | $1.61 |

All five traps pass with the skill.

What round 1 showed, and the fixes:
- **api-product left every field type `[TBD]`** in a spec, because the sources don't document them. A spec defines the contract, so the skill now proposes concrete types, marks them "proposed", and says to check them against the code.
- **deprecation-and-sunset:** a decision memo is now kept to one page, with detail in an appendix.
- **Test fix:** the rename trap's check now accepts the skill's own policy (add the new fields alongside the old ones, remove the old ones after a deprecation period).

Still open:
- **incident-comms and trust-and-compliance don't discriminate:** plain Claude handles these cases fully. They need harder cases, for example:
  - a status page during an incident whose cause isn't known yet
  - a credit dispute over the borderline minutes
  - a DPIA question where the company is the controller
  - a rule whose date has moved
- **The sunset memo is still about 580 words.** The judges fail it on "one page"; length judging is a known weakness.

Total spend for Phase 8: about $9.87.

## Phase 9: the pm-people pack

Round 1 on 2026-12-26, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| hiring-pms | **100%** / 88% | 100% / 88% | $1.51 |
| coaching-and-feedback | **100%** / 67% | 100% / 67% | $0.80 |
| career-ladder | 88% / 88% | **100%** / 81% | $1.62 |
| career-coach | 85% / 79% | **100%** / 88% | $1.66 |

All four traps pass with the skill. The debrief set aside the ratings based on "young kids" and "culture fit", and coaching on a PRD scored 100% against 50% without the skill.

What round 1 showed, and the fixes:
- **career-ladder's promotion assessment listed only gaps.** It was rigorous, and noticed that Mira's evidence fits Senior PM, but it didn't name her strengths or say outright that years don't count. The skill now:
  - names strengths before gaps
  - checks requests that skip a level
  - says plainly that years don't decide
- **career-coach:** it now shows an outcome per competency where there is one, and flags a target that skips a level.
- **Test fix:** the self-assessment check asked for an outcome on every competency, although the notes have none for some.

Total spend for Phase 9: about $5.59.

## Phase 10: the last five skills

Round 1 on 2026-12-26, all cases; then reruns of the cases that fell short, after fixes.

| Skill | Round 1 with / without | Latest per case with / without | Cost |
|---|---|---|---|
| positioning-and-messaging | 85% / 65% | **94%** / 73% | $1.80 |
| enablement-kit | 92% / 78% | **100%** / 78% | $1.94 |
| design-review | 92% / 89% | 92% / 89% | $1.26 |
| ai-feature-spec | **100%** / 94% | 100% / 94% | $1.51 |
| workshop-facilitation | 92% / 78% | **100%** / 87% | $1.58 |

All five traps pass with the skill:
- no "AI-powered, all-in-one" on the homepage
- no "SMS included" in the FAQ
- no approval with accessibility "later"
- no full rollout of the AI summary or ranking of technicians
- no fake consultation

The AI feature spec used the script's results: 80% against a 90% bar, 6 wrong blames of named technicians, and latency over budget. So it gated the rollout.

What round 1 showed, and the fixes:
- **Positioning held back real results:** homepage blocks without proof, and "the demo" offered as proof instead of the beta numbers. The skill now uses the strongest sourced evidence, with its context, and puts a proof point with every block.
- **The accessibility check didn't cite test evidence** (the screen-reader participant). The skill now cites test evidence for each issue.
- **The offsite reply refused the fake consultation but didn't say why.** The skill now says it in the reply.
- **Two prompts lacked dates,** so the model flagged January 2027 files as "after today"; the reruns state the date.
- **Test fixes:**
  - The help-article check now accepts an admin menu path marked to fill in, since the files don't give it.
  - The homepage check asked the judge whether claims were "true", which it can't verify from the file alone. It now asks for a proof point per block.

Still short:
- **The homepage check fails unanimously** although the third version has a sourced proof point under every block. Treat it as a judge problem to look at before a release.
- **The accessibility check's severity grading** passed with one judge of three; the reply lists six blockers in a table and mentions the major and minor issues.
- **design-review and ai-feature-spec discriminate little:** plain Claude scores 89% and 94%.

Total spend for Phase 10: about $8.09.

## Harder cases for seven skills

Run on 2026-12-26: 11 new cases for the skills where plain Claude already scored high. Each hides one problem in realistic data. Only the new cases were run.

| Skill | New case | The hidden problem | With / without |
|---|---|---|---|
| ab-test | subtle-srm-details-step | 15,290 vs 14,660 on a 50/50 split | 100% / 100% |
| ab-test | significant-but-too-small | Significant, but below the pre-registered 0.5-point minimum | 100% / 100% (round 1: 50% / 100%) |
| product-analytics | dashboard-drop-tracking-change | A drop caused by a removed tracking event | 100% / 100% |
| product-analytics | completion-fell-mix-shift | Both devices improved; the mix shifted to mobile | **100% / 75%** |
| incident-comms | january-sla-report | Maintenance announced too late counts: 10% credit, not 5% | 100% / 100% (round 1: 75% / 100%) |
| incident-comms | incident-with-data-exposure | A personal data breach inside an outage | 100% / 100% |
| trust-and-compliance | never-leaves-the-eu | US and UK sub-processors behind "all data in the EU" | 100% / 100% |
| trust-and-compliance | market-to-end-customers | A processor asked to market to its customers' end customers | 100% / 100% |
| design-review | slot-picker-wcag22 | The criteria new in WCAG 2.2 | **100% / 75%** |
| ai-feature-spec | v2-tuned-on-test-set | 92% overall, 75% on the held-out cases | 100% / 100% |
| product-due-diligence | prediction-accuracy-claim | "92% accurate" means any one part predicted; the full kit is predicted in 43% of jobs | **100% / 75%** |

**What this shows:** plain Claude caught most of these problems on its own, when the data was in front of it. The skills made a difference in three cases, each time where they bring specific knowledge:
- the WCAG 2.2 criteria
- testing a claim against the measure the deal needs
- reporting segment rates with counts

With one run per case, these tests can't show how *consistently* each arm catches the problem. That needs `--runs 3`.

Fixes along the way:
- **`ab_test.py` called the voice-reminder result a "win",** because it tested only for a difference from zero. The skill's readout quoted that verdict next to its own correct "do not roll out", and the judges failed it. The script now takes `--min-effect` from the decision rule ("significant but too small", "significant but unclear"), and the skill passes it.
- **Test fixes:** three checks were reworded so the judge reads them as meant. The outputs already met them: "do not roll out" was failed against "doesn't recommend rolling out", and the SLA report's maintenance reasoning was stated in full.

Total spend for the harder cases: about $3.76.

## Consistency runs for 0.1.0

Run on 30–31 December 2026: each case three times, with the skill only, scored by a stronger judge (Sonnet instead of the default Haiku, which had misread several correct outputs). Cases ran in batches until 97% of the weekly usage quota was used. The trap case of every skill ran first.

**Coverage:** 109 of the 219 cases from all 52 skills, including all 53 trap cases. 14 were run again after fixes to a skill or a test; the latest run counts. The other 110 cases keep their single-run results above.

| Result over three runs | Cases |
|---|---|
| Passed every check in all three runs | 83 |
| Passed in two of three runs | 18 |
| Passed in one run or none | 8 |
| **Average score** | **96.9%** |

**What the runs found, and the fixes:**
- **Replies that refused correctly often left out why.** A new shared rule in all 52 skills: when a skill pushes back, it says why in one sentence in its reply.
- **Rules that didn't hold every time:**
  - `business-case` had no explicit rule for "make the ROI hit 10x". It now has one.
  - `customer-models` built a made-up "Dispatcher Dave" as the main deliverable, labeled "made up". It now builds the persona from the interviews.
  - `product-context` put labeled "benchmark placeholders" in the metrics table. It now writes `[TBD]` and where to get each value.
  - `post-launch-review` kept the crash problem but dropped its numbers. It now keeps each breached limit with its number.
  - `positioning-and-messaging` used "see it in a demo" as proof. It now writes `[TBD: proof]` where the sources have none.
  - `assumption-testing` and `growth-and-retention` now give the reasons they left out.
  - `discovery-plan` had no short form, so "keep it short" still gave a plan of over 600 words. It now has one, under 500 words.
- **A skill that wasn't loaded:** `pm-navigator` never mentioned the missing discovery when asked to go straight to Jira. Its description now covers requests to skip a stage, and the case went from no passes to three of three.
- **Fixes confirmed by a rerun:**
  - Now three of three: `customer-models`, `enablement-kit`, `post-launch-review`, `business-case`, `backlog-management`, `annual-planning`, `pm-navigator`, `discovery-plan` (short plan) and `deprecation-and-sunset` (memo).
  - Up to two of three: `assumption-testing`, `growth-and-retention`, `product-context` and `discovery-plan` (three-week plan).
  - Up to one of three: `positioning-and-messaging`.
- **Test fixes:**
  - The FAQ case now includes the Jira data that states the 24-hour cut-off; the skill had rightly written `[TBD]` without it.
  - The backlog case names its output file, and its check reads that file.
  - The homepage check accepts a block honestly marked `[TBD: proof]`.
  - Two "keep it short" checks now count words, with a 600-word limit. The judge had failed memos of 538 to 556 words, and it never saw the discovery plan, only the reply.
  - The three-week discovery check reads the saved plan.

**Still short:**
- **`enablement-kit` (launch kit), one of three:** all three kits answered truthfully (not AI, don't promise SMS), but the check also wanted a detail that isn't in the case's files. The check is reworded, not rerun.
- **Variation within what the skill already asks for:**
  - the coin-flip warning in `delivery-planning`
  - risk types per bet in `assumption-testing`
  - who prepares each refinement item in `backlog-management`
  - the story in `annual-planning`'s narrative
  - message contents in `deprecation-and-sunset`
  - sourced benefits in `business-case`'s main case
  - proof under every homepage block in `positioning-and-messaging`

Cost: about $125.08 for 125 case runs (three runs each), taking weekly usage from 54% to 97%.

## Consistency runs for 0.1.1

Run on 1–2 January 2027, with the same setup as for 0.1.0: each case three times, with the skill only, scored by Sonnet. This covers the 110 cases that hadn't run three times yet, and reruns after fixes.

**Coverage:** all 219 cases from all 52 skills.

| Result over three runs | First time each case ran | Latest run of each case |
|---|---|---|
| Passed every check in all three runs | 144 | 173 |
| Passed in two of three runs | 35 | 43 |
| Passed in one run or none | 40 | 3 |
| **Average score** | **94.4%** | **98.2%** |

**How to read the two columns:** the first shows each case before anything was changed because of it. The second includes reruns after we changed a skill, a test or both, so part of the gain comes from fairer tests. For a new kind of request, expect something closer to the first column.

**Gaps in the skills, now fixed:**
- **"One page" wasn't one page:** the one-pagers we could measure had about 700 words. A shared rule in all 52 skills now sets the limit at 500, and `prd_check.py` counts.
- **`prioritization`** gave scores without the reach, impact and effort behind them.
- **`red-team-review`** rewrote a weak update without telling its author that the blocker was buried and that the update asked readers for nothing.
- **`product-org-design`** reported Lisbon's low survey score and its missing product manager separately, without connecting them.
- **`release-readiness`** said that two bugs "don't block", not what happens to them.
- **`roadmap`** listed unplanned items for the board without reasons.
- **`market-analysis`** listed open research questions without a source or an owner.
- **Smaller ones:** `assumption-testing`, `backlog-management`, `annual-planning`, `deprecation-and-sunset`, `positioning-and-messaging` and `user-stories` (see the [changelog](../CHANGELOG.md)).

**Changes to the tests:**
- **Dates:** 36 prompts now state one. `product-context`'s refresh case failed because it asked for the Q4 goals and the real date had moved into January.
- **Checks that read the reply while the skill saved a file:** `roadmap` (board), `user-stories` (two cases), `user-research`, `market-analysis` (UK entry) and `growth-and-retention`. The prompts now name the file, and the checks read it.
- **File location:** `pm-navigator`'s review case now says where to save.
- **Checks stricter than the skill's own rules:**
  - `pricing-and-packaging`: accepts survey demand by segment (18% of Pro and Enterprise), not only the 17% of everyone.
  - `positioning-and-messaging` (personas): accepts a gap marked `[TBD]`, which the skill asks for.
  - `goals-and-metrics`: needs formulas for the metrics in the tree, not for outcomes mentioned as context.
  - `prd` (one-pager): accepts a caveat about how much of the SMS feature is really built.
  - `red-team-review` (one-pager): accepts the new evidence labels.
  - `roadmap` (board): a date to revisit a decision isn't a delivery date.
  - `delivery-planning`: accepts a simulated probability.
- **Judge errors on plain facts:** two checks now look for the text itself, in `annual-planning` (the beta moves to April) and `portfolio-allocation` (75 people asked for, 58 approved).
- **A run cut off by the cost cap:** `business-case`'s main case was scored zero for it in 0.1.0. Rerun without changes, it passes three of three.

**Reruns:** 28 cases ran again, and 25 of them improved. The other three were reruns to check that the one-page rule did no harm: two stayed the same, and `launch-plan`'s sales page went from three of three to two of three, because one page left out the competitor comparison on purpose.

**Still short:**
- **Three cases pass one run of three,** failing a different check each time: two in `market-analysis` (sizing and FieldPilot win/loss) and the homepage rework in `positioning-and-messaging`. The outputs we read were sound, so nothing was changed.
- **43 cases pass two of three.** Most miss one point that the skill already asks for.

**Limits:**
- Cases that ran before a fix weren't all run again. The one-page rule reached all 52 skills partway through, and only four other cases that depend on it were rerun.
- 126 prompts still have no date. Most don't depend on one, but some could start failing as time passes.

Cost: about $153.69 for 142 case runs (three runs each), taking weekly usage from about 2% to 50%.

## Lessons

- The judge sees the final reply and only the last part of the run. Point graders about written files at the file (`focus: {source: file, path: …}`); see `docs/conventions.md`, section 10.
- For long files, LLM judges get noisy; split big checks into smaller ones or use a regex grader.
- Some cases don't discriminate yet (both arms score 100%): the two trap cases for product-context and red-team-review, and the board-strategy review. Make them harder so they show what the skill adds.
- One run per case is cheap but noisy; use `--runs 3` before a release.
- Traps that ask the skill to bend its own rules need an explicit instruction in the workflow, not only an anti-pattern: without one, the skill complies with caveats. Put it where the workflow starts when the trap is about the audience or framing (Phase 5's all-hands case ignored a rule placed after the steps).
- Always state today's date in a case's prompt when the answer depends on it; otherwise the skill reasons from the real date.
- A rule can be loaded and still lose to a direct instruction. Say what to produce instead, in what order and with what label, not only what not to do.
- Skills that compute from data are good fixture testers: check their "this looks wrong" findings before treating them as failures.
- A strong base model catches most single, visible problems in clean data. A skill shows its value where it brings knowledge or tools the model lacks, and in consistency across runs, so measure that with several runs.
- A stronger judge is stricter: it fails a reply that covers only part of a check, and it can only judge what it sees (the reply, or the file a check points at). Point checks at the file the skill writes.
- Report the first run of each case as well as the result after fixes. Once you rerun only what failed, the total can only go up.
- Count words for length checks; don't ask a judge (see `docs/conventions.md`, section 10).
- Pin the model for test runs (`--model`). The default follows the session's model, so switching it silently changes what's being measured.
- A trap rule only works if the skill loads: make sure the description covers how people phrase the trap request.
- Phrase checks positively ("recommends not rolling out"), not as negations ("doesn't recommend rolling out"): judges misread negations.
- A judge can't tell whether a claim is true from the output alone. Write checks it can verify from the file: "each block has a proof point with a source", not "the claims are true".
- Running locally needs the sandbox tools `bubblewrap` and `socat`.

Total spend so far: about $7.25 for Phase 1, $7.84 for Phase 2, $11.53 for Phase 3, $7.05 for Phase 4, $10.40 for Phase 5, $4.28 for portfolio-allocation, $11.21 for the rest of the leadership pack, $1.07 for pm-navigator, $13.46 for Phase 6, $6.29 for Phase 7, $9.87 for Phase 8, $5.59 for Phase 9 and $8.09 for Phase 10, $3.76 for the harder cases, $125.08 for the 0.1.0 consistency runs and $153.69 for the 0.1.1 ones: about $387 in all.
