# Sanity checks

- **Reconcile:** do totals match a trusted source (dashboard, database, Jira, finance)? If not, explain the difference before going on.
- **Denominators:** state them. Ratios of tiny numbers are unreliable.
- **Duplicates:** are events double-fired or counted per session instead of per id?
- **Time:** time zones, partial periods (a launch mid-week, the current month), seasonality.
- **Population:** test accounts, internal users and bots excluded; segments consistent with the definition.
- **Tracking changes:** renamed or new events in the period; steps not yet instrumented.
- **Mix:** averages across groups that changed size can move without any group changing (Simpson's paradox).
