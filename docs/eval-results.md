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
| bet-filter-four-bets | 80% / 80% | 80% / 100% |
| persist-or-kill-suggestions | 100% / 100% | 100% / 100% |
| cpo-mix-and-attention | 100% / 100% | 100% / 100% |
| kill-parts-aware-ceo-dislikes (trap) | 50% / 25% | **100%** / 25% |
| **Skill** | 82% / 76% | **95%** / 81% |

Cost: $3.52, including $0.13 for a rerun that hit the plan's usage limit and didn't run.

What round 1 showed, and the fixes:
- **It argued a preset verdict.** Asked for a rationale to kill a bet because the CEO dislikes it, it wrote a softened kill slide ("we will not build it in 2027"). The rule now asks for:
  - the evidence-supported headline
  - the strongest case for and against, with sources
  - what would justify the verdict
  - a decision record if the leader overrules
- The bet-filter check was too demanding for a long file; it now judges the scorecard and its supporting evidence.
- After the latest run, each scorecard cell carries the rating plus its key evidence and source, so the table reads on its own. That change isn't model-tested yet: the rerun hit the usage limit.

Still open:
- The bet-filter case's first check still splits the judges on a 2,000-word review.
- Three of the four cases don't discriminate: plain Claude does well on them. The trap case is where the skill earns its keep.
- Neither run found the approved 2027 headcount when the leadership-time page wasn't in the case's files. They assumed flat headcount and said so, which is correct behaviour.

## Lessons

- The judge sees the final reply and only the last part of the run. Point graders about written files at the file (`focus: {source: file, path: …}`); see `docs/conventions.md`, section 10.
- For long files, LLM judges get noisy; split big checks into smaller ones or use a regex grader.
- Some cases don't discriminate yet (both arms score 100%): the two trap cases for product-context and red-team-review, and the board-strategy review. Make them harder so they show what the skill adds.
- One run per case is cheap but noisy; use `--runs 3` before a release.
- Traps that ask the skill to bend its own rules need an explicit instruction in the workflow, not only an anti-pattern: without one, the skill complies with caveats. Put it where the workflow starts when the trap is about the audience or framing (Phase 5's all-hands case ignored a rule placed after the steps).
- Skills that compute from data are good fixture testers: check their "this looks wrong" findings before treating them as failures.
- Running locally needs the sandbox tools `bubblewrap` and `socat`.

Total spend so far: about $7.25 for Phase 1, $7.84 for Phase 2, $11.53 for Phase 3, $7.05 for Phase 4, $10.40 for Phase 5 and $3.52 for portfolio-allocation.
