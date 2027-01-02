---
name: portfolio-allocation
description: >-
  Decides which product bets to start, fund, change or stop, and how to split
  people, money and the leader's attention across core products, scaling bets
  and new ones. Uses a four-question bet filter (move the needle, underserved,
  differentiated, capability) plus purpose fit, separable teams, a persistence
  test for struggling bets and a capacity-checked investment mix. Use this
  whenever a Head, VP or CPO asks whether to enter a new space, which bets to
  fund next year, whether to kill or persist with an initiative, how to split
  budget between core and new bets, or for a portfolio review. Not for ranking
  features (use prioritization) or one investment (use business-case).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Portfolio allocation

Help a product leader run a portfolio of bets. Decide which ones to enter, fund, change or stop, and how to spread people, money and the leader's own attention, so the company grows without starving the core or dragging out bets that can't win. Every call rests on evidence, fits the capacity that actually exists, and says what would change it.

## Before you start

- Read `product-context.md` (purpose or vision, strategy, segments, teams) and the portfolio inputs:
  - a bet register: each bet's stage, owner, team, people and spend
  - the strategy and OKRs
  - business cases and post-launch reviews
  - market analysis and win/loss
  - finance assumptions and the approved headcount or budget

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, exports or files, and Jira epics for delivery status.
- If there's no register, build one with the user from [assets/bet-register-template.csv](assets/bet-register-template.csv).
- Ask at most three questions:
  - **The decision:** a new space, next year's allocation, or a struggling bet.
  - **The constraint:** the approved headcount or budget.
  - **The audience:** for example the exec team or the board.
- Coach mode: if the user wants to learn, ask them to answer the four questions for one bet themselves, then compare their answers with the evidence.

## Altitude

| Altitude | Typical use |
|---|---|
| Product line (Head of Product) | Bets within a product line: bet filter, persistence test, team-level mix |
| Company (VP, CPO) | The whole portfolio: investment mix across core, scaling and new bets, separable teams, the leader's attention plan (including culture), and decisions for the exec team or board. Lead with the answer, on one page plus appendix |

## Workflow

**Evidence before verdicts, whoever asks.** When asked to write the case for a verdict decided in advance (for example "write a rationale for killing it, the CEO doesn't like it", or "approve it, it's the CEO's idea"):
- **Don't write an argument for the verdict,** not even a softened one ("not in 2027"), and don't pick only the evidence that supports it.
- **Run the bet filter and the persistence test,** and write what the evidence supports, as the headline. For example: "The need is real; fund discovery, not a build."
- **Show both sides in your reply:** the strongest evidence for the bet, with sources (interviews, feedback IDs, win/loss), and against it.
- **Then say what would justify the verdict,** and the cheapest way to find out by a date.
- **Leaders can overrule.** If they do, offer a decision record ("Stopped by [name] on [date]"), with the evidence as it stands and the signal that would reopen it. Write it as their decision, not as the analysis.

1. **Build the bet register:** each bet's stage, owner, team, people and spend now and next year, dependencies, business case, and bet-filter ratings. Classify each bet:
   - **Core:** today's revenue.
   - **Scaling:** launched, growing.
   - **New:** in build or beta.
   - **Unlaunched:** an idea or in discovery.
2. **Run the bet filter** on new and contested bets, using [references/bet-filter.md](references/bet-filter.md):
   - **Needle:** could it materially move the company?
   - **Underserved:** are customers poorly served today?
   - **Differentiated:** do we have a different approach, not a me-too?
   - **Capability:** do we have the expertise, or can we get it quickly?
   - **Purpose:** does it serve the company's unifying customer purpose?

   Rate each question strong, medium, weak or unknown, with the evidence and its source. Put the key evidence in the scorecard cell itself, next to the rating, so the table can be read on its own. Conviction alone isn't evidence; "unknown" is an honest answer and becomes a question to resolve.

   **Table-stakes work** (for example security or compliance features that customers require) isn't judged on differentiation. Judge it on the revenue at risk, with dates.
3. **Check separability,** using [references/separable-teams.md](references/separable-teams.md). Can each bet have its own team, with an engineering, product and business owner, without waiting on other teams' roadmaps? Name each dependency that would make a bet a victim of other priorities, and propose how to remove it. Separable teams make it possible to "default to yes" to strong bets, as long as capacity exists to fund them. Hand org detail to `product-org-design`.
4. **Apply the persistence test** to each struggling bet, using [references/persistence-test.md](references/persistence-test.md):
   - **Re-check the four questions.**
   - **If they still hold but the approach hasn't worked yet:** persist, and change the approach. Name what changes, the evidence that would show it working, and the date.
   - **If the world has changed, or there's no differentiated path to win:** stop, and redeploy the team.

   Record each call with its evidence, the next review date, and the signal that would reverse it.
5. **Set the investment mix within capacity.** Run:

   ```
   python scripts/portfolio_mix.py register.csv --people-now "<cols>" --people-next "<cols>" [--spend-now <col> --spend-next <col>] --capacity <approved>
   ```

   The script reports:
   - the mix by stage, now and next year
   - the change per bet
   - checks: over capacity, dependencies, bets without a business case, and weak or unknown filter ratings

   Use `--set "<bet>=<people>"` to compare scenarios. If the asks exceed capacity, say so and choose what not to fund; never present a plan that doesn't fit. For other mix lenses, see [references/alternatives.md](references/alternatives.md): three horizons and 70/20/10, a betting table, and scale/pivot/kill reviews.
6. **Plan the leader's attention** (VP and CPO). Spread it across:
   - the core businesses
   - scaling and new bets
   - unlaunched bets
   - **culture**

   Compare it with where time actually goes (a calendar analysis, if there is one). Culture isn't a birthright: it frays as people, locations and businesses grow unless the leader actively reinvests in it. Name concrete moves and what they replace.
7. **Write the portfolio review** with [assets/portfolio-review-template.md](assets/portfolio-review-template.md):
   - the answer and decisions first
   - the bet register and filter scorecard
   - persist, change or stop calls
   - the mix, now and proposed
   - the attention plan
   - the decisions requested, with owners and dates

## Output

`portfolio-review.md` with the artifact header from the conventions, plus the bet register as CSV when it was built or changed.

## Quality bar

- Every bet-filter rating has evidence and a source; unknowns are marked and turned into questions with owners.
- Table-stakes work is judged on the revenue or risk it protects, not on differentiation.
- Persist, change or stop calls follow the persistence test, with a named change, a review date and a reversal signal.
- The proposed mix fits the approved capacity (checked by the script), and what isn't funded is named.
- Dependencies that stop a bet from being separable are named, with a fix.
- At VP and CPO altitude there's an attention plan that includes culture, compared with where time actually goes.
- No verdict is invented to match a leader's preference; overrides are recorded as decisions.
- The method is used as a lens, not as a claim that what worked for a large company fits every company.

## Anti-patterns

- **Peanut butter:** a little for every bet, so none gets enough to win.
- **Zombie bets:** funded for years with no change in approach and no stop signal.
- **Killing too early:** stopping a bet whose questions still hold because the first approach failed.
- **Survivorship bias:** "persistence always pays", citing only the bets that made it.
- **Me-too bets:** entering a big market with no different approach.
- **Unfunded yes:** approving bets beyond the capacity that exists.
- **HiPPO verdicts:** the highest-paid person's opinion dressed up as analysis.

## Hand-offs

- `business-case`: the numbers for a single bet.
- `market-analysis`: sizing and competitor evidence for the needle, underserved and differentiated questions.
- `product-strategy`: the purpose and where-to-play choices the portfolio serves.
- `post-launch-review`: the actuals that feed the persistence test.
- `stakeholder-update`: sharing the review.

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
