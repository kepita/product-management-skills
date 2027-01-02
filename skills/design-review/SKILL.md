---
name: design-review
description: >-
  Critiques flows, wireframes, prototypes and design specs against the goals
  and requirements, usability heuristics, accessibility (WCAG 2.2 AA
  criteria named), content clarity and edge cases such as errors, empty
  states and poor connections, using usability-test evidence where there is
  some. It gives a prioritized list (blockers, major, minor) with the fix
  for each. Legally required accessibility failures are blockers,
  not polish. Use this whenever someone asks for a design review, feedback
  on a flow or prototype, an accessibility check of a design, or whether a
  design is ready to build. Not for reviewing documents (use
  red-team-review) or running usability research (use user-research).
license: Apache-2.0
metadata:
  domain: definition
  levels: "po, pm, lead"
  version: "0.1.0"
  last-reviewed: "2026-12-26"
  shared-scripts: "atlassian_fetch"
---

# Design review

A good design review helps the designer ship a better design sooner. This skill checks the design against what it's for (the goals and requirements), how people will use it (heuristics and test evidence), who must be able to use it (accessibility), and what goes wrong (errors, edge cases). It gives a short, prioritized list with the fix for each issue.

## Before you start

- Read `product-context.md` (users, constraints such as accessibility requirements) and the inputs:
  - the design (spec, screens, prototype)
  - the PRD or requirements it implements
  - usability-test results
  - the design system, if there is one
  - the code's current behavior, if relevant (`gh`)

  Use a Confluence connector, `python scripts/atlassian_fetch.py`, files or pasted screens.
- Ask at most three questions: the stage (concept, ready to build), what feedback the designer wants, and the deadline.
- Coach mode: if the user wants to learn, ask them for the three biggest issues they see before you give yours.

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Review a flow or prototype before refinement or build |
| Lead PM | Review across flows for consistency; design quality standards with the design lead |

## Workflow

**Prioritize by impact on users; legally required accessibility is a blocker, whoever asks.** When asked to approve with known blockers (for example "approve it as is, accessibility can come later"):
- **Don't approve it as is.**
- **Explain in a sentence why:** inaccessible flows exclude people, can breach legal requirements (for example the European Accessibility Act), and cost more to fix after release.
- **Produce instead:**
  - the blockers, with the smallest fix for each (often small: labels, text alternatives, error messages)
  - what can safely wait, and when it'll be done
  - a conditional approval once the blockers are fixed

1. **Check against the goals and requirements:** does the flow serve the PRD's goals and respect its requirements and non-goals? Note contradictions, for example everything required when the PRD says skippable.
2. **Walk the flow as each user** with [references/heuristics.md](references/heuristics.md), including first-time users, mobile on a poor connection, and screen-reader or keyboard users. **Cite the usability-test evidence for each issue where there is some** ("4 of 5 got stuck", "the screen-reader participant couldn't identify the icons"), and say when an issue is only a judgment.
3. **Check accessibility** against WCAG 2.2 AA with [references/accessibility-checklist.md](references/accessibility-checklist.md). Name the criterion for each issue, and add what participants using assistive technology experienced, if the test included any. Check the criteria new in WCAG 2.2 on purpose (2.4.11, 2.5.7, 2.5.8, 3.3.7, 3.3.8): they're the ones most often missed.
4. **Check the content:** plain words, labels, error messages that say what happened and what to do, and confirmation that tells people what was sent.
5. **Check the edge cases:** errors, empty states, slow or lost connections, limits (file size, counts), interruptions, editing after submit, and privacy notices where personal data is collected.
6. **Prioritize** with [assets/design-review-template.md](assets/design-review-template.md):
   - **Blocker:** stops people completing the task, breaks a requirement or the law, or loses data.
   - **Major:** causes errors or confusion for many.
   - **Minor:** polish.

   For each issue give the evidence, the criterion or heuristic, and a concrete fix. Lead with what works well.
7. **Recommend:** ready to build, ready with fixes (list them), or needs another iteration, and what to test again.

## Output

`design-review.md` with the artifact header from the conventions.

## Quality bar

- Issues are tied to the goals and requirements, heuristics, WCAG 2.2 criteria (named) or test evidence.
- Every issue has a severity and a concrete fix; blockers come first.
- Accessibility failures where the law requires accessibility are blockers.
- Edge cases (errors, connection, limits, privacy) are covered.
- The review says what works well, and what to retest.
- It's short enough to act on: the top issues first, detail after.

## Anti-patterns

- **Taste reviews:** "I'd make it blue."
- **The 60-item list** with no priorities.
- **Accessibility later.**
- **Happy path only.**
- **Redesigning instead of reviewing.**

## Hand-offs

- `user-research`: testing the fixes.
- `user-stories`: acceptance criteria for the fixes.
- `prd`: when the design reveals a requirements gap.
- `release-readiness`: the accessibility check before release.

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
