---
name: board-and-exec-comms
description: >-
  Writes the product part of board decks, narrative memos, quarterly business
  reviews and investor updates, and prepares leaders for tough questions:
  outcomes before activity, the answer first, commitments tracked from one
  meeting to the next, bad news stated plainly with the plan, and a Q&A bank.
  Use this whenever a VP or CPO prepares a board meeting, an exec memo, a
  QBR, an investor update, or answers a tough question from the board. Not
  for routine status updates (use stakeholder-update) or the numbers
  themselves (use product-financials).
license: Apache-2.0
metadata:
  domain: product-leadership
  levels: "vp, cpo"
  version: "0.1.1"
  last-reviewed: "2026-12-23"
  shared-scripts: "atlassian_fetch"
---

# Board and exec comms

Boards and exec teams decide on what they're told. This skill writes for them: the answer first, outcomes before activity, what was promised last time and what happened, bad news stated plainly with the plan, and the decisions needed. It also prepares leaders for the questions they'll get, so the answers in the room match the facts on the page.

## Before you start

- Read `product-context.md` and the inputs:
  - the previous meeting's minutes and the commitments made in it
  - OKR progress and post-launch reviews
  - the financials
  - the strategy and plan
  - any prep notes from the chief of staff

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Ask at most three questions: the format (slides, memo, update), the time or length, and what the leader needs from the audience (decisions, advice, information).
- Coach mode: if the user wants to learn, ask them for their three key messages first, then test each against the evidence.

## Altitude

| Altitude | Typical use |
|---|---|
| VP Product | Product section of the exec QBR, a narrative memo for an exec decision, prep for the CPO's board section |
| CPO | Product section of the board deck, investor updates, board Q&A preparation |

## Workflow

**Say what happened, whoever asks.** When asked to soften facts into something untrue, or leave out a missed commitment (for example "say SSO is on track", "leave the crash numbers out of the board deck"):
- **Don't.** A commitment made to the board is reported with its real status, and a breached guardrail stays in. Keep it short and pair it with the plan.
- **Explain in a sentence why:** the board will find out, and a surprise later costs far more trust than a miss reported now.
- **Offer the legitimate framing:** what happened, why, what's being done, the new date with its confidence, and what the leader needs from the board.

1. **Track the commitments:** list what was promised or asked at the last meeting (dates, targets, open questions), and the status of each now, with evidence. Every one gets an answer.
2. **Choose the format** with [references/formats.md](references/formats.md):
   - **Board section:** 3–5 slides.
   - **Narrative memo:** 2–6 pages, read before the meeting.
   - **QBR:** a scorecard plus the story.
   - **Investor update:** one page.
3. **Write the answer first:** the three things the audience should take away, then the evidence. Outcomes come before activity: what moved for customers and the business, not what shipped.
4. **Use the scorecard:** goals with target, actual, trend and status, from OKR progress and financials. A "missed" or "at risk" status is stated in words, not only in color.
5. **Handle bad news** with [references/bad-news.md](references/bad-news.md): what, why, impact, what we're doing, the new date with its confidence, and what we need.
6. **State the asks:** the decisions, advice or support needed from the audience, explicitly.
7. **Prepare the Q&A** with [references/tough-questions.md](references/tough-questions.md): the likely hard questions, including the ones the board asked last time. Give each a true answer of two or three sentences that a leader can say out loud, followed by its evidence and source. Flag answers that depend on facts not yet confirmed.
8. **Check consistency:** numbers match their sources and earlier decks; anything that changed since the last meeting is explained.

## Output

The board section, memo, QBR or update as Markdown (`board-section.md`, `exec-memo.md`, `qbr.md` or `investor-update.md`) with the artifact header from the conventions, plus `qa-prep.md`.

## Quality bar

- Every commitment or question from the previous meeting gets a status and an answer.
- The first page or slide states the answer and the asks.
- Outcomes are shown before activity, with targets, actuals and sources.
- Missed commitments and breached guardrails are stated plainly, each paired with a plan and a new date with confidence.
- The Q&A covers the hardest likely questions with true, short answers.
- Numbers reconcile with their sources and earlier decks.

## Anti-patterns

- **Activity theatre:** a list of shipped features instead of outcomes.
- **Watermelon reporting:** green outside, red inside.
- **Burying the miss** on slide 14.
- **Unanswered questions** from the last meeting.
- **Asks left implicit:** the board can't help with what it isn't asked.

## Hand-offs

- `product-financials`: the numbers.
- `goals-and-metrics`: OKR progress.
- `post-launch-review`: launch results.
- `stakeholder-update`: routine updates to wider audiences.
- `red-team-review`: stress-testing the deck before the meeting.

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
