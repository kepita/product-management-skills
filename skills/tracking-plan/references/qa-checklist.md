# Instrumentation QA checklist

For each event, in staging and again after release:
- [ ] It fires once per action (no duplicates on refresh, retry or back button).
- [ ] It fires at the documented moment (e.g. after the server confirms, not on click).
- [ ] All required properties are present, with the right types and plausible values.
- [ ] No personal data in any property.
- [ ] Counts reconcile with a source of truth (e.g. confirmed reschedules in the database).
- [ ] It appears in the dashboard with the documented formula.
- [ ] Failure and abandonment paths fire too.
