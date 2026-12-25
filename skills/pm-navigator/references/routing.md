# Routing: which skill for which request

Nearest siblings, and how to tell them apart:

| If they want… | Use | Not | Because |
|---|---|---|---|
| A status update for their manager or stakeholders | `stakeholder-update` | `board-and-exec-comms` | Board and exec comms is for boards, investor updates and exec memos |
| The board's product section, a QBR, an investor update | `board-and-exec-comms` | `stakeholder-update` | Different audience, format and level of scrutiny |
| To make sense of interviews or notes | `research-synthesis` | `feedback-triage` | Feedback triage is for volumes of tickets, NPS and sales notes |
| To sort lots of tickets, NPS comments, sales notes | `feedback-triage` | `research-synthesis` | |
| Personas, jobs to be done, journey maps | `customer-models` | `research-synthesis` | Models come after synthesis |
| To test an idea before building (fake door, concierge, prototype) | `assumption-testing` | `ab-test` | A/B tests need live traffic |
| A spec (PRD, one-pager, pitch, PR/FAQ) | `prd` | `user-stories` | The spec says why and what; stories are build-ready items |
| The whole journey sliced into releases | `story-mapping` | `user-stories` | |
| Build-ready stories with acceptance criteria | `user-stories` | `prd` | |
| Choose what to measure, OKRs | `goals-and-metrics` | `tracking-plan` | Tracking plans define the events behind the metrics |
| Analytics events for a feature | `tracking-plan` | `product-analytics` | |
| A question answered with data | `product-analytics` | `post-launch-review` | Post-launch review compares a launch with its targets |
| How a launch did against its promises | `post-launch-review` | `product-analytics` | |
| Whether to fund one initiative | `business-case` | `portfolio-allocation` | Portfolio allocation splits capacity across bets |
| Which bets to fund, persist or stop | `portfolio-allocation` | `annual-planning` | Annual planning fits team asks into capacity |
| Next year's plan within headcount | `annual-planning` | `portfolio-allocation` | |
| Costs, unit economics, the headcount plan's cost | `product-financials` | `business-case` | |
| Team structure, trios, decision rights, a reorg | `product-org-design` | `annual-planning` | |
| A company to buy, invest in or partner with | `product-due-diligence` | `market-analysis` | |
| Stress-testing a document before it goes out | `red-team-review` | | Works on any artifact |

Check the skill map for availability before recommending.
