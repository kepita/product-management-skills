---
name: market-analysis
description: >-
  Sizes markets and maps competitors with every number sourced: TAM, SAM and
  SOM from the bottom up and the top down, competitor teardowns, positioning
  maps, win/loss analysis and trend scans, ready for a strategy, business case
  or exec discussion. Use this whenever someone asks how big a market or
  segment is, who the competitors are and how we compare, why we win or lose
  deals, whether to enter a new market, or needs market numbers for a deck.
  Not for writing positioning or messaging (use positioning-and-messaging) or
  the strategy itself (use product-strategy).
license: Apache-2.0
metadata:
  domain: strategy-and-investment
  levels: "pm, lead, head, vp, cpo"
  version: "0.1.1"
  last-reviewed: "2027-01-02"
  shared-scripts: "atlassian_fetch"
---

# Market analysis

Give decision-makers a clear, defensible picture of the market: how big the opportunity is, who else is in it, and where you win or lose. The value is in the method and the sources. A market number without a formula and a source is an opinion, and an inflated one damages trust in everything else you present.

## Before you start

- Read `product-context.md`: segments, ideal customer profile, prices, regions, strategy.
- Gather inputs through the first route that works:
  - **Confluence:** market and competitor pages, through a connector, `python scripts/atlassian_fetch.py confluence-search` and `confluence-page`, or pastes.
  - **CRM:** win/loss exports.
  - **Other files** the user provides.
  - **Web research,** if available: cite the URL and the date read for every fact.
- Confirm, inferring where you can and asking at most three questions:
  1. the question to answer (size, competition, win/loss, entry)
  2. the scope (regions, segments, time horizon)
  3. the audience
- Coach mode: if the user wants to learn, have them write their sizing formula first, then check it together.

## Altitude

| Altitude | Typical question | Output |
|---|---|---|
| Team (PM) | Which segment hurts most? Who do we lose to on this feature? | Segment view, feature-level teardown, win/loss cut |
| Product line (Lead PM, Head) | Where should this product line grow? | Sized segments, competitor landscape, positioning map |
| Company (VP, CPO) | Which markets do we enter or exit? Are we winning? | One-page market view: size and growth, share, threats, implications for strategy |

## Workflow

1. **Define the market precisely.** Who pays, for what, in which regions, measured in which unit (seats, sites, companies). Fuzzy definitions make every number wrong.
2. **Size it bottom-up** with [references/sizing-methods.md](references/sizing-methods.md):
   - Fill [assets/segments-template.csv](assets/segments-template.csv): one row per segment, with customers, units per customer, price, serviceable share, obtainable share and source. Use low|base|high ranges where uncertain.
   - Run `python scripts/market_sizing.py segments.csv`.
   - Add a top-down figure (`--top-down-total`, `--top-down-share`) when one exists, and **explain any gap** between the two. A large gap often means one is "potential at our price" and the other "current spend"; both can be right.
3. **Map the competition** with [references/competitor-teardown.md](references/competitor-teardown.md):
   - Cover the direct competitors, the adjacent ones, and the status quo (spreadsheets, in-house tools, doing nothing). The status quo is often the biggest competitor.
   - For each, give target customers, strengths, weaknesses, price, recent moves and evidence. Include every named competitor's **recent moves with their dates** whenever the inputs have them, even when the question is about wins and losses: they tell readers whether the picture is about to change.
4. **Analyze wins and losses** if there's CRM data. Count losses by competitor and by reason, and win rate by segment, with a short script or spreadsheet; give exact counts, not impressions. Separate what the data shows from what sales believes.
5. **Scan trends** that could change the picture (regulation, technology, buyer behavior, competitor moves), each with a source and a date.
6. **Write the analysis** with [assets/market-analysis-template.md](assets/market-analysis-template.md). Lead with the answer and the "so what" for the strategy or decision. For execs (company altitude), the main view is the answer plus about 350 words; put evidence tables, method and research plans in an appendix after a clear break. Execs read the top and stop. Put the method, sources and assumptions where readers can check them. [references/sources.md](references/sources.md) covers evidence standards.
7. **Run the quality bar.** Offer hand-offs to `product-strategy` or `business-case`.

## Output

Markdown that pastes into Confluence (`market-analysis.md` when saving, with the artifact header from the conventions), plus the segments CSV used for sizing.

## Quality bar

- The answer and its implication come first.
- Every number has a source and a date, or is labeled an estimate with its formula. Ranges are shown where inputs are uncertain.
- TAM, SAM and SOM are defined for this market, not quoted from elsewhere.
- Bottom-up and top-down figures are reconciled or the gap is explained.
- Competitors include the status quo. Each claim about a competitor has evidence and a date.
- Win/loss findings use exact counts from the data.
- Facts not in the inputs (or unverifiable) are `[TBD]` or listed as research to do, never invented. Each research item says what to find out, the likely source (a statistics office, a trade body, competitor price pages, customer interviews) and who does it.
- Nothing is inflated to impress: the number is the honest estimate, with its range.
- **Exec views** (company altitude): the main view is the answer plus about 350 words; evidence tables and method go in an appendix.

## Anti-patterns

- **The 1% fallacy:** "if we get just 1% of a €10B market…" with no path to customers.
- **Borrowed TAM:** an analyst headline for a broader market presented as yours.
- **Feature-matrix tunnel vision:** comparing checkboxes instead of why customers choose.
- **Ignoring the status quo:** forgetting that most prospects use spreadsheets or nothing.
- **Stale intelligence:** competitor facts without dates.
- **Big numbers for decks:** inflating the market because someone wants a bigger slide.

## Hand-offs

- `product-strategy`: where to play and how to win, based on this analysis.
- `business-case`: sizing feeds the benefit lines.
- `positioning-and-messaging`: competitive alternatives and differentiation.
- `red-team-review`: an exec or board read before presenting.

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
