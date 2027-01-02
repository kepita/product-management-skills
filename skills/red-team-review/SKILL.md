---
name: red-team-review
description: >-
  Stress-tests a product document before it meets its real audience: strategy
  pages, business cases, PRDs, roadmaps, one-pagers, OKRs, stakeholder updates
  or board material. Reviews it from the perspectives that matter (exec, finance,
  engineering, design, sales, support, legal and privacy, the customer), audits
  its evidence against Jira, Confluence and the context file, and returns a
  verdict with the few fixes that matter most. Use this whenever someone asks to
  review, critique, poke holes in, sanity-check or pressure-test a document, or
  is about to present one. Not for writing the document itself (use the skill for
  that artifact).
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2027-01-02"
  shared-scripts: "atlassian_fetch"
---

# Red-team review

Find the objections, gaps and weak evidence in a document before the real audience does, and say plainly which few fixes would change the outcome. A useful review is specific (it quotes the line), honest (it doesn't soften a weak case), and prioritized (it doesn't drown the author in nitpicks).

## Before you start

- **Read the document in full**, plus `product-context.md` if it exists: goals, stakeholders and what they care about, metrics, constraints.
- **Establish three things,** inferring where you can and asking at most three questions:
  1. **The decision or reaction it must earn:** approval, budget, alignment or a go/no-go.
  2. **The audience:** who reads it and how senior they are.
  3. **The moment:** an early draft that needs direction, or a final version that needs polish.
- **Coach mode:** if the user wants to get better at anticipating objections, ask them first to list the three hardest questions they expect, then compare with yours.

## Altitude

| Altitude of the audience | Depth of the review | Perspectives that usually matter |
|---|---|---|
| Team (PO, PM) | Light: is it clear, complete and buildable? | Engineering, design, the customer, support |
| Product line (Lead PM, Head) | Full: does it hold up against goals, trade-offs and other teams? | Exec, engineering, sales or CS, finance, the customer |
| Company (VP, CPO, board) | Deep: money, risk, strategy fit, what could sink it | CFO or finance, CEO or board, legal and compliance, competitors, the customer |

## Workflow

1. **Classify the document** and load its checklist from [references/checklists.md](references/checklists.md): strategy, business case, PRD or spec, roadmap, OKRs, one-pager or initiative brief, stakeholder update, or board or exec material. If none fits, use the general checklist.
2. **Choose four to six perspectives** that matter for this decision and audience. [references/perspectives.md](references/perspectives.md) gives each one's core questions. Include the customer whenever the document affects customers.
3. **Audit the evidence.** List the claims the decision rests on: numbers, customer statements, dates, dependencies.
   - Check each against the sources you can reach: the context file, Jira (`python scripts/atlassian_fetch.py jira-search` or an export), Confluence (`confluence-page`), GitHub (`gh`), or the files given.
   - Give each claim one of these five labels, word for word:
     - **supported:** a source you read confirms it; name the source
     - **out of date:** a newer source has another value; give both
     - **cited, not checked:** the document names a source you couldn't open
     - **unsupported:** no source given or found
     - **contradicted:** a source says otherwise
   - Never mark something contradicted without citing the conflicting source.
4. **Review through each perspective.** For each one, give the hardest question that person would ask, the concern behind it, and a severity:
   - **blocker:** would stop the decision
   - **major:** would weaken support
   - **minor:** worth fixing if cheap
5. **Run the document-type checklist** for gaps the perspectives missed, such as missing non-goals, no do-nothing option, or no owner for a risk.

   **For a stakeholder update, answer three questions in your reply, even in a quick check,** because a rewrite alone doesn't show the author what went wrong:
   - **Is the status honest?** Compare it with the open blockers and dates.
   - **Where does the worst news sit?** If a blocker is at the end, or has no impact, owner or date, say so and move it under the status.
   - **What does it ask of its readers?** If there's no ask or decision, say so, and draft one (who, what, by when).
6. **Note the real strengths** briefly: what the author should keep, and why. This is calibration, not cushioning.
7. **Decide the verdict:**
   - **Ready:** no blockers or majors.
   - **Ready with fixes:** majors that can be fixed quickly.
   - **Not ready:** blockers, or a weak core argument.
   Then pick the **top three to five fixes** by their impact on the decision, each with a concrete suggestion (what to add, cut or change, and where).
8. **Write the review** with [assets/review-template.md](assets/review-template.md). Quote the exact lines you're commenting on.
9. **Offer next steps:** draft the pre-emptive answers to the hardest questions, or revise the document with the relevant skill.

## Output

The review in Markdown, ready to paste into a Confluence comment or page:

- verdict and top fixes first
- then the evidence audit, the findings per perspective, the checklist gaps and the strengths

Keep it to about a page for team documents and two for company-level ones.

## Quality bar

- The verdict and top fixes come first, and the fixes are ranked by impact on the decision, not by order of appearance.
- Every finding points to a specific line or section (quoted) and comes with a concrete fix.
- The evidence audit cites a source for every "supported" and "contradicted" mark.
- Perspectives fit the audience and decision; no generic list of every function.
- Blockers are called blockers. Praise is specific and brief.
- Nothing is invented: when you can't verify a claim, label it "cited, not checked" or "unsupported", not wrong.
- Style nitpicks appear only where they hurt clarity.

## Anti-patterns

- **The compliment sandwich:** softening a blocker until it reads as optional.
- **The laundry list:** forty comments of equal weight; the author can't tell what matters.
- **Generic critique:** "consider risks", "add more data". Say which risk, which data, where.
- **Reviewing a different document:** critiquing the strategy when the author asked whether the update is clear. Stay on the decision at hand; mention bigger concerns once.
- **False certainty:** calling a number wrong without a source that shows it.

## Hand-offs

- The skill for the reviewed artifact (`prd`, `business-case`, `product-strategy`, `stakeholder-update`, …): revise it with the fixes.
- `stakeholder-alignment`: when the review shows a stakeholder conflict rather than a document problem.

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
