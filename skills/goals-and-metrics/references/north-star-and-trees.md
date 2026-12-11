# North Star and metric trees

## A good North Star metric
- **Captures the value customers get,** not just revenue (revenue follows value).
- **Leads revenue:** when it rises, retention and growth follow.
- **Is influenced by product teams,** through a few input metrics.
- **Is a rate or count over time,** not a cumulative total.
- **Is understood by everyone** in one sentence.

Test it: "If this number doubles, are customers clearly better off, and does the business follow?" If you can raise it while customers are worse off, it's the wrong metric or it needs guardrails.

## Building the tree
1. Write the North Star with its definition.
2. Break it into three to five **input metrics** that together drive it: breadth (how many use it), depth (how much), frequency, and quality or efficiency.
3. Give each input an owner team and a current value (with source and date) or `[TBD]`.
4. Add **guardrails**: cost, quality, trust or support load must not get worse.
5. Show it as a tree:

```
North Star: first-visit-on-schedule rate (81.4%, Nov 2026)
├── Disruptions detected early (share of overruns flagged within 15 min)
├── Recovery speed (median dispatcher minutes per reschedule)
├── Customer self-service (share of reschedules done in the portal)
└── Customer availability (no-show rate)
Guardrails: dispatcher override rate of suggestions; support tickets per 1,000 visits
```

## At company altitude
- One North Star for the product organization, plus one input subtree per product or product line.
- Name the owner of each subtree, the review cadence (e.g. monthly metric review) and where the dashboard lives.
