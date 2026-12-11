# Defining a metric

Two analysts should get the same number from the same definition. Fill every field; use `[TBD]` for what's unknown.

| Field | Example |
|---|---|
| Name | Self-served reschedule share |
| Question it answers | Are end customers fixing their own scheduling problems? |
| Formula | Reschedules confirmed by end customers in the portal ÷ all confirmed reschedules |
| Filters | Customers with self-service enabled; excludes internal test accounts |
| Time window | Calendar month |
| Unit | % |
| Source | Portal analytics event `reschedule_confirmed` (actor = customer) and Dispatch event log |
| Owner | Product manager, scheduling |
| Cadence | Weekly check-in, monthly review |
| Segments | By plan (Pro, Enterprise), region, customer size |
| Baseline | 12% (Nov 2026, 3 beta customers) |
| Caveats | Low volume during beta; events incomplete until tracking ships |
| Guardrails | No-show rate; support tickets about rescheduling |

Common pitfalls: ratios without a defined denominator, mixing time zones, counting test data, and changing definitions without versioning them.
