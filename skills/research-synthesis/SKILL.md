---
name: research-synthesis
description: >-
  Turns raw research into evidence-backed insights: interview transcripts and
  notes, usability-test notes, survey answers, support tickets or sales notes
  become coded observations, themes with frequency and severity, verified
  quotes, confidence levels, contradictions and implications for the product
  decision. Pseudonymizes participants and checks every quote against the
  sources. Use this whenever someone has research material to make sense of,
  asks "what did we learn?", needs a research readout, or wants to know what
  customers really said about a problem. Not for the continuous stream of
  incoming feedback (use feedback-triage) or for building personas or journey
  maps (use customer-models).
license: Apache-2.0
metadata:
  domain: discovery
  levels: "po, pm, lead, head"
  version: "0.1.0"
  last-reviewed: "2026-12-12"
  shared-scripts: "atlassian_fetch"
---

# Research synthesis

Turn what people said and did into findings a team can trust and act on. Good synthesis is traceable (every insight points to evidence), honest (it reports what didn't support the hypothesis as clearly as what did), and decision-oriented (it says what the findings mean for the choice at hand).

## Before you start

- Read `product-context.md` and the research or discovery plan if there is one: the question and the decision it supports, and the hypotheses or assumptions being tested.
- Gather the material through the first route that works: files, Confluence research pages (connector or `python scripts/atlassian_fetch.py confluence-page`), or pastes. Note what's missing (e.g. "notes only, no recording").
- Ask at most three questions, and only if they can't be inferred:
  - What decision is this for?
  - Who will read it?
  - Are the participants already pseudonymized?
- Coach mode: if the user wants to learn synthesis, ask them to code one transcript first, then compare with yours.

## Altitude

| Altitude | Typical use | Shape of the readout |
|---|---|---|
| Team (PO, PM) | One study for one decision | Themes with evidence, implications, next research steps |
| Product line (Lead PM, Head) | Several studies or a research program | Cross-study themes, how confident we are, decisions affected across teams |
| Company (VP, CPO) | Customer understanding behind a strategy | One page of about 350 words: ranked problems, **each with a confidence label** (high, medium, low) and its main evidence, and what it changes; supporting detail goes in an appendix |

## Workflow

1. **Protect people first.** Run `python scripts/pseudonymize.py <transcripts> --out pseudonymized/ --mapping private/mapping.csv` before anything else.
   - It replaces participants' names, their companies and contact details with P01, P02 and so on.
   - Read the output for other names (colleagues, end customers) and rerun with `--extra-names`.
   - Work only from the pseudonymized copies from now on, and never paste the mapping into the synthesis.
2. **Code the material.** Go through each source and log observations in a table: participant, observation (what they said or did), type (pain, behavior, workaround, need, quote, contradiction) and location. Follow [references/coding-and-themes.md](references/coding-and-themes.md). Keep facts ("P04 says it happens 2–3 times a week") separate from interpretations.
3. **Build themes** from the observations, not from the hypothesis.
   - For each theme, give how many participants support it (and which), how strongly, and who contradicts it.
   - Look actively for evidence against the team's hypothesis, and for findings nobody asked about.
4. **Rate confidence** for each theme:
   - high: several participants, consistent, observed behavior
   - medium: several participants, stated rather than observed
   - low: one or two participants, or indirect
5. **Write insights,** not summaries. An insight says what's true, why it matters and what it implies; see [references/coding-and-themes.md](references/coding-and-themes.md). Answer the research question directly, including when the answer is "it depends" or "we don't know yet".
6. **Check every quote:** run `python scripts/quote_check.py synthesis.md --sources pseudonymized/`. Fix every quote it can't find: quote exactly, or paraphrase without quotation marks. Never invent or "tidy up" a quote.
7. **Write the readout** with [assets/synthesis-template.md](assets/synthesis-template.md): the answer first, then the themes with evidence, contradictions and surprises, implications, open questions and recommended next steps.

## Output

`synthesis.md` (or the name the user gives), starting with the artifact header from the conventions (`artifact: research-synthesis`, `upstream: …`). It pastes into Confluence. Mention the pseudonymized sources by participant ID only.

## Quality bar

- The research question is answered up front, including uncertainty.
- Every theme lists its supporting participants (by ID) and its contradictions; counts are exact ("4 of 6"), not vague ("many").
- Every quote passed `quote_check.py`, and quotes carry participant IDs.
- Confidence is rated for each theme, and the rating fits the evidence.
- Evidence against the hypothesis is reported as prominently as evidence for it.
- Unverified numbers from the sources (estimates, hearsay) are labeled as such.
- No real names, companies or contact details of participants or third parties appear.
- Implications connect to the decision; open questions say how to answer them.

## Anti-patterns

- **Confirmation bias:** collecting the quotes that support the plan and skipping the rest.
- **Counting as proof:** "5 of 6 said they'd use it" is a stated intention, not behavior.
- **The transcript dump:** pages of summaries per interview instead of themes across them.
- **Invented or polished quotes:** words a participant never said, or a paraphrase in quotation marks.
- **False precision:** percentages from six interviews.
- **Leaking identities:** names, companies or details that identify a participant.

## Hand-offs

- `customer-models`: personas, jobs to be done and journey maps built on these findings.
- `assumption-testing`: to test what interviews can't settle (behavior, willingness to pay).
- `business-case`: to update the v0 or v1 case with the evidence.
- `discovery-plan`: to plan the next round of research.
- `red-team-review`: before the readout goes to leadership.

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
