---
name: user-research
description: >-
  Prepares user research that gets honest answers: recruiting screeners and
  outreach messages, interview guides that ask about real past behavior instead
  of opinions about the future, usability-test scripts with tasks and success
  criteria, unbiased survey questionnaires, and consent and note-taking
  templates that respect GDPR. Also plans research programs across segments and
  countries. Use this whenever someone needs to talk to customers or users,
  write interview questions, run a usability test or survey, recruit
  participants, or fix leading questions. Not for synthesizing results (use
  research-synthesis) or planning the whole discovery (use discovery-plan).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "po, pm, lead"
  version: "0.1.1"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# User research

Good research depends on asking the right people the right way. People are poor at predicting their own behavior and kind enough to praise your ideas, so this skill designs research around what people actually did, observes rather than asks wherever possible, and removes the leading questions that make research confirm what the team already believes.

## Before you start

- Read `product-context.md` (segments, personas, tools) and the discovery plan if there is one: the research question and the decision it feeds. Get them through a Confluence connector, `python scripts/atlassian_fetch.py`, or files.
- Establish, asking at most three questions:
  - the research question
  - who to learn from (segments, roles)
  - the method you have in mind, and the timebox
- Coach mode: if the user wants to learn, ask them to draft five questions, then review each against the principles in [references/interview-principles.md](references/interview-principles.md).

## Altitude

| Altitude | Typical output |
|---|---|
| Team (PO, PM) | One study: screener, guide or script, consent and notes template |
| Product line (Lead PM) | A research program: segments and quotas, countries and languages, cadence, consent and data handling, a shared repository |

## Workflow

1. **Turn the research question into learning goals:** what you need to know for the decision. Then pick the method: interviews about past behavior, a usability test, a survey or a diary study. See [references/methods.md](references/methods.md).
2. **Define who.** Segments, roles and quotas (e.g. "4 dispatchers and 4 service managers, at least 2 Enterprise"), with quotas for **every region, segment and role in scope** (e.g. "3 per role in Germany, 3 per role in the Nordics"), plus inclusion and exclusion criteria. Include people who'll stretch your thinking, such as churned customers and accessibility needs. Write a screener with [assets/screener-template.md](assets/screener-template.md).
3. **Write the instrument:**
   - **Interviews:** [assets/interview-guide-template.md](assets/interview-guide-template.md), following [references/interview-principles.md](references/interview-principles.md). Ask about the last specific time, not "usually". Ask about behavior, not opinions. No pitching, no hypotheticals ("would you…"), no leading questions.
   - **Usability tests:** realistic tasks with success criteria, think-aloud instructions, and what to observe. Include assistive-technology users where relevant.
   - **Surveys:** neutral wording, balanced scales, one idea per question, "don't know" options, no double-barreled or loaded questions, and a sample-size note. See [references/methods.md](references/methods.md).
4. **Check every question** for bias: leading words, assumptions built into the question, hypotheticals, double questions, and jargon. Rewrite the ones that fail and show why.
5. **Prepare consent and data handling:** what's recorded and why, how long it's kept, who sees it, and how to withdraw. Use [assets/consent-template.md](assets/consent-template.md) (GDPR-aware). Plan pseudonymization before analysis (`research-synthesis` has a script).
6. **Write the outreach message:** short, honest about purpose and time, and clear about any incentive. Not a sales pitch.
7. **Deliver the kit:** research question, participants and quotas, screener, guide or script, consent, note template, and logistics.

## Output

The research kit as Markdown (`interview-guide.md`, `usability-test-plan.md`, `survey.md` or `research-plan.md`, with the artifact header from the conventions).

## Quality bar

- Questions ask about specific past behavior ("Tell me about the last time…") rather than opinions or predictions.
- No question pitches the idea, assumes the answer, or asks people to predict what they'd do or pay.
- Participants and quotas match the research question; the screener filters for them.
- Usability tasks are realistic, with clear success criteria, and accessibility is considered.
- Surveys are neutral, balanced and answerable, with a sample-size note.
- Consent covers recording, storage, access and withdrawal; personal data is minimized.
- The kit links back to the decision it informs.

## Anti-patterns

- **The pitch disguised as research:** "We're building X; would you use it?"
- **Future fiction:** "How much would you pay?", "Would you use…?"
- **Leading questions:** "How frustrating is…", "Don't you think…".
- **Talking to the friendliest customers only.**
- **Surveys for discovery:** asking hundreds of people questions you don't understand yet.
- **Recording without clear consent.**

## Hand-offs

- `research-synthesis`: to make sense of the results.
- `discovery-plan`: to fit the study into the wider plan.
- `assumption-testing`: when a question needs a behavioral test rather than talk.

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
