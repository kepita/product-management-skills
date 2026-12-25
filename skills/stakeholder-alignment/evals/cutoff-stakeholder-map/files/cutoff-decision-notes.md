<!-- Fictional Confluence export. Space: FALCON · Page: Per-company reschedule cut-off (KST-170): notes and positions · Owner: Mira Jansen · Last updated: Tue 5 Jan 2027 -->

# Per-company reschedule cut-off (KST-170): notes and positions

> Fictional test data.

## The question
Today end customers can reschedule up to 24 hours before a visit, the same for every customer company. Should each company set its own cut-off and, if so, how?

**Needed by:** Wed 13 January, to make 4.4.0 (10 February).

## Positions, from conversations on 4–5 January
| Who | Position | Why |
|---|---|---|
| Climatech (customer, €720k ARR, renewal in June) | A 4-hour cut-off | Their end customers are facility managers who change plans the same day; promised "January" by sales |
| Head of Sales | Any value from 1 to 48 hours, set by the customer; ship it for Climatech first | Climatech was promised January; two prospects asked for "flexible rules" |
| Pieter de Wit, Head of Customer Success | Presets: 4, 12, 24 or 48 hours | Easy to explain; fewer support questions; worried that dispatchers get last-minute holes |
| Sanne Vos, engineering lead | Presets are fine (about 5 points); free values are about 13 points and touch the slot search; below 4 hours conflicts with the suggestions' recompute window | Risk to the suggestions work (KST-147) in the same sprints |
| Dispatcher council (dispatchers from 3 customers, call on 4 Jan) | Short cut-offs only with dispatcher approval under 12 hours | A visit moved 4 hours before leaves a gap they can't refill |
| Legal (email, 5 Jan) | Check customer contracts: Rijnmond Facilitair's contract with its own customers promises "changes up to 24 hours before the visit" | Kestrel's setting must not let a customer breach its own contracts by accident |
| Tom Berger, PO | Wants a decision before sprint 52 planning (20 Jan) | |

## Who decides?
Not settled. Mira (PM, scheduling) assumed it was hers. Sales escalated to Elena Duarte on 5 January. Pieter thinks customer success should approve any customer-facing setting.

## Slack, #falcon, 5 January (excerpt)
> **Head of Sales:** We told Climatech January. Just ship 4 hours for them as a one-off and we sort out the rest later.
> **Sanne Vos:** A one-off for one customer is a fork we'll maintain forever. Presets, please.
> **Pieter de Wit:** +1 presets. And let's not forget the dispatchers.
