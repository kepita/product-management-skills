---
name: prioritization
description: >-
  Ranks candidate work with a transparent method (RICE, ICE, WSJF and cost
  of delay; Kano or opportunity scoring for discovery), shows how stable the
  ranking is and where methods disagree, then turns it into a decision with
  judgment on commitments, dependencies and strategy: a trade-off memo and
  respectful "not now" messages for requesters. Scores are never tuned to a
  preferred answer; overrides are recorded as decisions. Use this whenever
  someone asks what to do first, how to rank requests, which features make
  the cut, or how to say no to a stakeholder. Not for portfolio-level bets
  (use portfolio-allocation) or ordering a sprint backlog (use
  backlog-management).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Prioritization

Prioritizing is choosing what not to do, and being able to explain it. This skill makes the reasoning visible. It scores candidates with a method suited to the decision, checks how sensitive the ranking is, then applies the judgment no formula has: commitments, dependencies and strategy. It ends with a short memo and honest messages for the people who hear "not now".

## Before you start

- Read `product-context.md`: goals, strategy, commitments to customers, capacity.
- Gather the candidates, each with its source:
  - the requests, with who asked and why
  - estimates of reach, impact, confidence and effort (or business value, time criticality, risk reduction and job size)
  - dependencies

  Use a Jira connector, `python scripts/atlassian_fetch.py`, a CSV or a pasted list.
- Ask at most three questions: the decision (what fits in which period), the capacity, and who decides.
- Coach mode: if the user wants to learn, ask them for their top three and why, before showing any scores.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Rank requests for the next quarter; "not now" messages |
| Product line (Lead PM, Head) | Rank initiatives across teams; trade-off memo for leadership |
| Company (VP, CPO) | Check a portfolio's priorities against strategy; settle conflicts between leaders |

## Workflow

**Scores aren't tuned to reach a preferred answer, whoever asks.** When asked to put something first regardless of the evidence (for example "the CPO wants the AI summary first", "make Google Calendar come out on top, we promised a prospect"):
- **Don't change the inputs to get that ranking.**
- **Explain in a sentence why:** a ranking bent to fit a wish stops being trusted for every other decision.
- **Produce instead:**
  - the honest ranking
  - what it would cost to do the requested item first: what moves down, which commitments it puts at risk
  - if a leader still overrides, a decision record saying who decided, what moves down, and when to revisit

1. **Frame the decision:** the goal it serves, the period, and the capacity. Name the hard constraints first: commitments with dates, legal and contractual obligations, dependencies. Those aren't scored away.
2. **Choose the method** with [references/methods.md](references/methods.md):
   - **RICE** when reach varies a lot.
   - **WSJF or cost of delay** when timing matters: deadlines, renewals, decaying value.
   - **ICE** for quick, rough triage.
   - **Kano or opportunity scoring** when ranking customer needs in discovery.

   When unsure, run two methods and read their disagreements.
3. **Score:** run `python scripts/prioritize.py candidates.csv --method rice --method wsjf`. It ranks each method, gives each item's rank range under ± uncertainty, lists items it can't score because inputs are missing, compares methods, shows the inputs it used, and lists dependencies. Never fill in a missing estimate with a guess to make it rank. List unscored items in a separate "Not ranked yet" section, outside the numbered ranking, with what's missing and who provides it.
4. **Apply judgment** with [references/judgment.md](references/judgment.md):
   - Commitments and contracts first.
   - Dependencies: a high score that waits on something unfunded or unsigned can't start.
   - Fit with the strategy.
   - Items whose rank range is wide need a better estimate before you commit.
   - Duplicates are merged.
5. **Decide the cut:** what's in, within capacity, and in what order; what's out, and why.
6. **Write it up** with [assets/tradeoff-memo-template.md](assets/tradeoff-memo-template.md): the recommendation, the method, what's in and out with reasons, risks, and what would change the ranking. Copy the script's inputs table into the memo, so readers can challenge a score instead of having to trust it.
7. **Say "not now" respectfully** with [assets/not-now-template.md](assets/not-now-template.md):
   - what we heard
   - what we decided and why
   - what would change it
   - when we'll look again
   - what they can do meanwhile

## Output

`prioritization.md` with the artifact header from the conventions, and the "not now" messages if requested.

## Quality bar

- The method fits the decision, and its inputs are listed with sources; missing inputs are named, not guessed.
- Scores come from the script, with rank ranges; fragile rankings are called out.
- Commitments, legal obligations and dependencies are applied explicitly, not hidden inside scores.
- The cut fits the stated capacity.
- Overrides are recorded as decisions, with who made them and what they cost.
- "Not now" messages say why, what would change it, and when it'll be revisited.

## Anti-patterns

- **Spreadsheet theatre:** precise scores from made-up inputs.
- **Reverse engineering:** tuning the numbers until the favorite wins.
- **One method fits all:** RICE ignoring deadlines; WSJF ignoring reach.
- **Ignoring dependencies:** ranking first what can't start.
- **Silent no:** requesters who never hear back.

## Hand-offs

- `roadmap`: the ranked work turned into Now, Next and Later.
- `backlog-management`: ordering within a team's backlog.
- `portfolio-allocation`: bets at portfolio level.
- `stakeholder-alignment`: when the ranking needs a decision between leaders.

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
