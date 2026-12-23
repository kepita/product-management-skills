# Critiquing a spec

Check, in order of impact:
1. **Problem and evidence:** is the problem real, sourced and sized? Or is the spec a solution looking for one?
2. **Goals and non-goals:** clear, few, and with real exclusions?
3. **Success metrics:** measurable, with baselines (or a plan to get them), targets and dates?
4. **Current behavior:** checked against the code, or assumed?
5. **Requirements:** observable behavior, prioritized, with edge cases and failure paths? Anything ambiguous enough that two engineers would build it differently?
6. **Non-functional:** privacy and accessibility for customer-facing work; performance; security.
7. **Rollout and risks:** flag, beta, migration, dependencies, mitigations.
8. **Open questions:** owners and dates? Any claimed approval or estimate without a source?

For each finding: quote the line, explain the problem, propose the fix. Lead with the three that matter most.
