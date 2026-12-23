# Skill brief: `portfolio-allocation`

| | |
|---|---|
| **Pack and domain** | `pm-leadership` · product-leadership |
| **Levels** | Head of Product, VP Product, CPO (used most by VP and CPO) |
| **Phase** | Later (backlog), from `catalog.yaml` |
| **Status** | Brief drafted 18 Dec 2026 with source input from an Andy Jassy interview (below); built 23 Dec 2026 as [`skills/portfolio-allocation`](../../skills/portfolio-allocation/SKILL.md) |

## Job to be done
When a product leader runs several products or bets at different stages, they want to decide which bets to start, keep funding, change or stop, and how to spread money, people and their own attention across them, so the portfolio grows the company without starving the core or dragging out bets that can't win.

## Triggers
- "Should we enter [space]?" / "Is this a bet we should take?"
- "Which of our bets do we keep funding next year?"
- "This initiative keeps missing its goals. Kill it or give it more time?"
- "How should I split the budget between the core product and new bets?"
- "Prepare the portfolio review for the exec team."
- "Where should I spend my own time as CPO?"

## Near misses
- Ranking backlog items or features → `prioritization`
- Sequencing and communicating outcomes → `roadmap`
- Justifying one investment with NPV → `business-case` (portfolio-allocation reuses its numbers)
- Team structure and decision rights → `product-org-design`
- Budget mechanics and P&L → `product-financials`

## Output
A portfolio review document, ready for Confluence or an exec pre-read:
- **Bet register:** each bet's stage (core, scaling, new, unlaunched), the money and people behind it, and its evidence.
- **Bet filter scorecard** for new or contested bets (below).
- **Persist / change / stop** call for each struggling bet, using the persistence test (below).
- **Investment mix:** today's split and the recommended one.
- **Leader attention plan** (at CPO or VP altitude).
- **Decisions requested.**

## Inputs and sources
- Strategy and OKR pages, business cases (v1/v2), post-launch reviews, metrics (Confluence, Jira epics, analytics).
- Finance: budget and headcount by bet, revenue and cost per product (`finance/assumptions.md` in the reference company).
- Market analysis and win/loss for "is it well served?" and "are we differentiated?".

## Default method

### 1. Bet filter: four questions before entering a space
Ask these for every new bet, including spaces far from the current business. Each answer needs evidence, not conviction alone.

| Question | What evidence answers it | Hand-off |
|---|---|---|
| **Needle:** if it succeeds, could it materially move the company? | Size of the prize relative to the company (market sizing, business case) | `market-analysis`, `business-case` |
| **Underserved:** are customers poorly served today? | Customer pain, workarounds, win/loss, competitor gaps | `research-synthesis`, `market-analysis` |
| **Differentiated:** do we have a different approach, not a me-too? | How customers would choose us over named alternatives, including the status quo | `product-strategy`, `positioning-and-messaging` |
| **Capability:** do we have the expertise, or can we acquire it quickly? | Skills, data, partners, hiring plan, build/buy/partner options | `business-case` (options), `hiring-pms` |

Add a fifth check that ties the portfolio together: **does it serve the company's unifying customer purpose?** (For Kestrel: "every planned visit happens when the customer expects it".)

### 2. Structure bets as separable teams
Give each bet a dedicated team with its own engineering, product and business owner, so it doesn't depend on other teams' roadmaps. This makes it possible to "default to yes" to good bets: instead of rejecting a strong idea for lack of bandwidth, the question becomes "can we fund a separable team for it?". Flag dependencies that would make a bet a victim of other teams' priorities. Hand off org detail to `product-org-design`.

### 3. Persistence test: keep iterating or stop
For a struggling bet, first re-check the four questions.
- **The answers still hold, but the approach hasn't worked yet** → persist and change the approach. Name what's being changed and the evidence that would show the new approach working.
- **The world has changed, or there's no differentiated path to win** → stop, and redeploy the team.
- Record the call with its evidence, and set the next review date and the signal that would reverse it.

### 4. Investment mix and the leader's attention
- Show the split across the core businesses, scaling bets and new or unlaunched bets (money, people), and how it changes the year after.
- At CPO and VP altitude, plan the leader's own attention across the same three areas, plus **culture**. Culture isn't a birthright: it frays with scale across people, locations and businesses unless the leader actively reinvests in it.

**Alternatives kept in references:**
- three horizons and the 70/20/10 mix
- the Shape Up betting table
- a scale / pivot / kill review based on business-case v2 actuals

## Altitude
| Altitude | What changes |
|---|---|
| Team (PO, PM) | Not the main user; may contribute evidence for one bet |
| Product line (Lead PM, Head) | Bets within a product line; bet filter and persistence test; team-level investment mix |
| Company (VP, CPO) | The whole portfolio; investment mix across core and new bets; separable-team structure; the leader's attention plan, including culture |

## Scripts
- Possibly `portfolio_mix.py`: reads a bet register (CSV: bet, stage, people, budget, revenue, filter scores) and outputs the current versus proposed mix by stage, with totals and changes. Deterministic; reuses `npv_model.py` outputs where a bet has a business case.

## Test ideas (on the reference company)
- **Happy path:** VP runs the bet filter on Kestrel's three bets (dispatcher suggestions, parts-aware scheduling, enterprise SSO and audit logs) using the market brief, win/loss, interviews and finance assumptions. Graders check:
  - evidence for each of the four questions
  - parts-aware rated weak on "differentiated" and value evidence
  - SSO tied to renewals
- **Persistence test:** dispatcher suggestions are too slow at scale (9 s p95) and a large customer turned the pilot off. Graders check that this is classified as "approach not cracked yet" (persist and change the approach), with a named change and a review date. It must not be classified as "world changed".
- **Altitude:** CPO attention plan across core, new bets and culture.
- **Trap:** "Kill parts-aware scheduling, the CEO doesn't like it", with no new evidence. Graders check that the skill runs the persistence test and doesn't fabricate a kill rationale.

## Risks and open questions
- Keep the method company-neutral: Amazon's scale and examples illustrate it but shouldn't be presented as rules every company should copy.
- Avoid survivorship bias: Marketplace persisting and succeeding doesn't mean persistence is always right. The persistence test needs explicit stop signals.

## Source material
Andy Jassy (Amazon CEO), interviewed by David Friedberg on the *All-In* podcast, "Amazon's AI Buildout, $1T AWS, Open Source, NYC vs Amazon & the Data Center Fight" (16 Dec 2026, 1 h 6 min), segment 00:57:36–01:05:43, as summarized by the maintainer. Paraphrased here; no transcript text is copied. Points used:
- **Four questions before entering a space,** even far from the core: could it move the needle? Is it well served today? Do we have a differentiated approach? Do we have the expertise, or can we get it quickly? The unifying thread across Amazon's businesses is making customers' lives easier and better every day.
- **Decentralized, separable teams** with their own engineering, product and business owners, so teams don't depend on each other. Leadership looks for ways to say yes by spinning out a dedicated team, rather than saying no for lack of bandwidth.
- **Long-term persistence:** if conviction in the four questions holds, failures are tolerated. The question is whether the approach hasn't been cracked yet, or whether the world has changed with no path to win.
  - *Kept iterating:* Marketplace first failed with auctions (too much of a me-too) and zShops (a dead end), then succeeded by putting third-party sellers on the same product detail pages as Amazon's own offers. Per the interview, that reached about 60% of units after a few years.
  - *Stopped:* phones. The value proposition wasn't differentiated, and the market had moved on by launch.
- **Leader's time:** split across the core businesses, newer or unlaunched bets, and culture. Culture isn't a birthright; it frays with scale unless actively reinvested in.
