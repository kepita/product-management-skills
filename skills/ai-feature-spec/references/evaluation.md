# Evaluation

- **Cases:** real past examples with known answers, labeled by people who know the domain; at least 30–50 to start, more for rare categories.
- **Categories:** one per main case type; report the pass rate per category, not only overall.
- **Edge cases:** mixed causes, missing data, contradictory data, very large inputs.
- **Adversarial cases:** instructions hidden in free text ("ignore previous instructions…"), personal data that must not appear in the output.
- **Pass criteria:** written before scoring; two reviewers on a sample to check agreement.
- **Held-out set:** cases not used while tuning prompts, to check you haven't overfitted.
- **Regression:** rerun the set on every prompt or model change.
