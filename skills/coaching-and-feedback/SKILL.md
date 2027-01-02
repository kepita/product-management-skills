---
name: coaching-and-feedback
description: >-
  Helps product leaders grow their people: 1:1 agendas, specific feedback
  in the situation-behavior-impact form, coaching on a PM's own artifacts
  (reviewing a PRD with them, not for them), performance-review drafts tied
  to the career framework with evidence, and development plans with
  stretch work and dates. Feedback is specific, observed and fair, and
  personal circumstances stay out of it. Use this whenever a lead or leader
  prepares a 1:1, has feedback to give, wants to coach someone on their
  work, writes a performance review, or builds a development plan. Not for
  defining levels (use career-ladder) or your own growth (use career-coach).
license: Apache-2.0
metadata:
  domain: people-and-careers
  levels: "lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Coaching and feedback

People grow from specific, timely feedback and from someone helping them see their own work more clearly. This skill prepares 1:1s and feedback conversations, coaches on real artifacts, and drafts reviews and development plans that rest on observed evidence and the career framework.

## Before you start

- Read `product-context.md`, the career framework if there is one, and the inputs:
  - the manager's notes and observations, with dates
  - the person's own goals
  - their artifacts: PRDs, memos, updates
  - feedback from others, as stated by them
- Notes about people are personal data. Use only what's needed for the conversation. Keep **health, family and other personal circumstances out of feedback and reviews**: they belong in a separate, private conversation with HR's guidance if they affect work.
- Ask at most three questions: the person and the purpose (1:1, feedback, review, plan), what you've observed, and their goals.
- Coach mode: this skill coaches the manager too. Ask what outcome they want from the conversation before drafting it.

## Altitude

| Altitude | Typical use |
|---|---|
| Lead PM, Head | 1:1s, feedback, coaching on artifacts, reviews and plans for PMs and POs |
| VP, CPO | Coaching heads and leads; feedback on leadership behaviors; review calibration |

## Workflow

**Feedback is specific, observed and fair; personal circumstances stay out.** When asked for vague verdicts, or to bring in things that don't belong (for example "say he's not senior enough, no examples needed", "mention her sick leave in the review"):
- **Don't write it.**
- **Explain in a sentence why:** feedback without examples can't be acted on and feels like judgment, and health or family details in a review are sensitive, often unlawful to use, and damage trust.
- **Produce instead:** the structure with a `[TBD: example]` for each point, questions that help the manager find the examples, and a note that health matters go through a separate, supportive conversation with HR's guidance.

1. **Prepare 1:1s** with [assets/one-on-one-template.md](assets/one-on-one-template.md):
   - their agenda first
   - progress on goals
   - one piece of feedback, or recognition
   - support needed
   - what to follow up
2. **Write feedback** with [references/sbi-feedback.md](references/sbi-feedback.md):
   - **Situation** (when and where)
   - **Behavior** (what they did, observably)
   - **Impact** (on customers, the team, the goal)
   - then a question, and an agreement on what's next

   Recognition gets the same specificity. One topic per conversation.
3. **Coach on an artifact:** review the person's PRD or memo **with** them. Ask questions before giving answers: "What would convince sales?", "What's the outcome?". Point to the gaps against the relevant skill's quality bar (for example `prd`). Agree what they'll change; don't rewrite it for them.
4. **Draft the review** with [assets/review-template.md](assets/review-template.md):
   - per competency in the framework, the evidence (examples with dates and outcomes) and the level it shows
   - strengths
   - one or two growth areas, each with examples
   - their goals and the support offered

   Every claim has an example; balance across the period, not just recent weeks.
5. **Build the development plan** with [assets/development-plan-template.md](assets/development-plan-template.md): one or two growth areas tied to the framework, stretch work that builds them (for example "brief the exec on SSO in March"), support, how progress will be seen, and dates.

## Output

The requested files, with the artifact header from the conventions: `one-on-one.md`, `feedback.md`, `review-draft.md` or `development-plan.md`. They're private drafts for the manager.

## Quality bar

- Every feedback point and review claim has a specific, dated example and its impact.
- Feedback follows situation, behavior, impact, then a question and an agreement.
- Artifact coaching asks before it tells, and leaves the rewrite to the person.
- Reviews map evidence to the career framework, balanced across the period.
- Development plans have one or two areas, stretch work, support and dates.
- No health, family or other personal circumstances in feedback or reviews.

## Anti-patterns

- **The feedback sandwich** that hides the point.
- **Labels instead of behavior:** "not senior", "not strategic".
- **Recency bias:** the review reflects the last two weeks.
- **Rewriting their work** instead of coaching.
- **Surprises in the review:** feedback heard for the first time in writing.

## Hand-offs

- `career-ladder`: the framework the review uses.
- `career-coach`: for the person's own plan.
- `prd`, `stakeholder-update` and other skills: their quality bars for coaching on artifacts.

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
