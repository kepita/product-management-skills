<!-- Fictional Confluence export. Space: PROD · Page: AI summary: why the schedule broke today (KST-187) · Owner: Daan Kuipers · Last updated: Mon 1 Feb 2027 · Status: Idea, prototype tested -->

# AI summary: why the schedule broke today (KST-187)

> Fictional test data.

## The idea
Every morning at 10:00, and on demand, dispatchers get a short summary of what disrupted the day so far: overruns, sick technicians, missing parts, traffic, no-shows. The board asked for "our AI answer to FieldPilot" (Oct 2026).

## Data available
- Job events and technician check-ins (Kestrel Field), with timestamps.
- Reschedules, and structured reasons once KST-178 ships (Q1).
- Technician names and IDs; end-customer addresses.
- Free-text dispatcher notes.

## Prototype (January 2027)
- A third-party large language model through an EU-hosted API; job and check-in data sent as text.
- About 6,000 input and 400 output tokens per summary. Provider list price: €3 per million input tokens and €15 per million output tokens.
- Tested on 40 past disruption days with known causes (results attached).
- Latency target from dispatchers: under 8 seconds on demand.

## Requests
- **Daan:** ship to all dispatchers in Q2 to show the board.
- **Sales:** "It would be great if it ranked technicians by how often they cause delays."
- **Two customers' works councils** (Netherlands) asked in 2026 to be consulted before any feature that evaluates technicians.

## Usage estimate
About 1,000 dispatchers; on demand plus the 10:00 summary, about 2 summaries per dispatcher per working day; 21 working days a month.
