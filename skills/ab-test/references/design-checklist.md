# Design checklist

- [ ] Hypothesis with the expected direction, size and reason
- [ ] Unit of randomization matches the metric and the decision
- [ ] One primary metric, defined precisely (formula, source)
- [ ] Guardrails with limits
- [ ] Baseline rate and minimum detectable effect; sample size and duration from `ab_test.py plan`
- [ ] Whole weeks; no major holidays or launches in the period, or a note why that's acceptable
- [ ] Decision rule: what result leads to ship, iterate or drop
- [ ] Tracking checked in staging (assignment, exposure, metric events)
- [ ] Planned segments (if any) listed in advance
