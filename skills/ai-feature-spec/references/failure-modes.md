# Failure modes and guardrails

| Failure | Guardrail |
|---|---|
| Invents facts or causes | Ground every statement in source events; show the evidence; abstain when evidence is missing |
| Blames a named person wrongly | Describe events and causes, not individuals' performance; no person-level rankings; human review |
| Leaks personal data | Send the minimum data; strip names and addresses where not needed; check outputs |
| Prompt injection from free text | Treat user-written text as data; filter instructions; constrain output format |
| Overconfidence | Show confidence or "not enough data"; let users flag and correct |
| Drift after model or data changes | Rerun the evaluation set; monitor flagged outputs weekly |
| Slow or costly | Batch where possible (for example a 10:00 summary); cache; smaller model for simple cases |
