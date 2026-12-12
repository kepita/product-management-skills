# Test types

Choose the cheapest test that could prove the assumption wrong.

| Test | What it tests | How | Watch out for |
|---|---|---|---|
| Data dig | Size of the problem, current behavior | Analyze existing data: tickets, logs, CRM | Data that measures something slightly different |
| Interviews about the past | Whether the problem is real and frequent | Ask about the last time it happened (see user-research) | People predicting their own future behavior |
| Fake door | Demand: will people try to use it? | A button or menu item that leads to "coming soon"; measure clicks per exposure | Explain honestly afterwards; measure exposures, not just clicks |
| Smoke test | Demand and willingness to pay | Landing page, waitlist or pre-order | Sign-up is cheaper than paying |
| Concierge | Value: does the outcome matter? | Deliver the result manually for a few customers | Doesn't test scalability |
| Wizard of Oz | Value and usability of an automated experience | Customers use a front end; people do the work behind it | Ethics: don't deceive in harmful ways |
| Prototype test | Usability and comprehension | Clickable prototype, 5–8 participants per round | Tests usability, not demand |
| Technical spike | Feasibility | Timeboxed build or proof of concept | Proves it can work, not that it scales |
| Pricing probe | Willingness to pay | Offer real prices in sales conversations; Van Westendorp survey | Stated prices are optimistic |

## Thresholds
Set the threshold from what the decision needs: "below 10% click-through, the feature can't pay back the build". Not from what you hope to see. Plan the sample size so the test can reach a verdict, with `scripts/test_readout.py plan`.
