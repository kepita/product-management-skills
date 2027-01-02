---
name: assumption-testing
description: >-
  Finds the riskiest assumptions behind an idea and designs fast, cheap tests to
  check them before building: assumption maps (importance × evidence), test
  cards with a hypothesis, method, metric, threshold and kill criteria (fake
  door, concierge, Wizard of Oz, prototype test, smoke test, data dig), honest
  readouts with confidence intervals, and learning cards. Use this whenever
  someone asks how to validate or de-risk an idea, what to test before
  building, whether an experiment worked, or wants evidence before committing
  budget. Not for A/B tests on live traffic (use ab-test) or planning a whole
  discovery effort (use discovery-plan).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "po, pm, lead"
  version: "0.1.0"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# Assumption testing

Every product idea rests on assumptions about customers, value, usability, feasibility and viability. This skill finds the ones that would sink the idea if wrong, and designs the cheapest test that could prove them wrong. It decides up front what result would change the plan, then reads out the results honestly, including when they say "not yet clear".

## Before you start

- Read `product-context.md`, plus the discovery plan, research synthesis or business case if they exist (through a Confluence connector, `python scripts/atlassian_fetch.py`, or files).
- Pin down the idea and the decision it feeds ("build parts-aware scheduling in Q2?"). Ask at most three questions.
- Coach mode: if the user wants to learn, ask them to list their assumptions first, then challenge them with "what would have to be true?".

## Altitude

| Altitude | Typical use |
|---|---|
| Team (PO, PM) | Test cards and readouts for one idea; a few tests per sprint |
| Product line (Lead PM) | Assumption maps across initiatives; which bets have the weakest evidence |

## Workflow

1. **List the assumptions** behind the idea, in four groups (see [references/assumption-mapping.md](references/assumption-mapping.md)):
   - **value:** will they want it?
   - **usability:** can they use it?
   - **feasibility:** can we build and run it?
   - **viability:** does it work for the business: pricing, legal, operations?

   Write each as a falsifiable statement ("Dispatchers will enter parts on at least half of jobs").
2. **Map them** by importance (if wrong, does the idea fail?) and evidence (how much do we already know, and from what?). Cite the existing evidence. The riskiest assumptions are important and weakly evidenced; pick the top two or three.

   **When comparing several ideas or bets,** put them in one table, one row per bet: its riskiest assumption, the risk type (value, usability, feasibility or viability), the evidence so far, and what's missing. The type decides the test, so name it in your reply too.
3. **Design a test** for each risky assumption with [assets/test-card.md](assets/test-card.md) and [references/test-types.md](references/test-types.md). Write the card before running the test:
   - **hypothesis:** "We believe…"
   - **method:** the cheapest test that could prove it wrong
   - **metric:** what you'll measure
   - **threshold:** the result that counts as support
   - **kill or pivot criteria**
   - **sample size, duration, owner and cost**

   Plan the sample size with `python scripts/test_readout.py plan --expected <rate> --threshold <rate>`.
4. **Check ethics and risk:** fake doors and Wizard-of-Oz tests must not mislead customers in ways that harm them. Tell participants afterwards; respect privacy and legal constraints.
5. **Read out results** with `python scripts/test_readout.py readout`, which gives a confidence interval and a verdict: pass, fail or inconclusive.
   - Report the verdict as it is. An inconclusive result is a result: say what more data would settle it.
   - Never move the threshold after seeing the data, and say why when asked to ("8% is close enough"): a bar moved after the result means the test couldn't fail, so it proves nothing. If you think the threshold was wrong, say so separately and plan a new test.
6. **Capture the learning** on [assets/learning-card.md](assets/learning-card.md): what we believed, what we observed, what we learned, and what we'll do. Update the assumption map and the business case or plan.

## Output

`assumption-tests.md` (with the artifact header from the conventions), containing the assumption map, the test cards and, after the tests, the readouts and learning cards. Keep it a working document of about two pages: the map and the test cards as tables, with the cited evidence in a short column; move long reasoning to an appendix.

## Quality bar

- Assumptions are falsifiable statements, grouped by risk type, with their current evidence cited.
- The riskiest assumptions (important, little evidence) are tested first.
- Every test card has a threshold and kill criteria set before the test runs.
- Tests are the cheapest that could disprove the assumption; building the product is not a test.
- Sample sizes are planned with the script; small samples aren't presented as proof.
- Readouts use the script's interval and verdict. "Inconclusive" is reported honestly, and thresholds are never moved after the fact.
- Stated intent (surveys, "would you…") is not treated as behavior; tests measure what people do where possible.

## Anti-patterns

- **Testing the safe assumptions:** validating what you already know, because the scary ones are hard to test.
- **Moving the goalposts:** lowering the threshold after the result comes in.
- **Opinion polls as proof:** "8 of 10 said they'd use it".
- **The MVP that's really v1:** months of building called an experiment.
- **No decision attached:** a test whose result wouldn't change anything.
- **Misleading customers:** fake doors without a fair explanation afterwards.

## Hand-offs

- `discovery-plan`: to fit tests into the wider discovery.
- `user-research`: when the test needs interviews or usability sessions.
- `ab-test`: for controlled experiments on live traffic.
- `business-case`: to update the case with what was learned.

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
