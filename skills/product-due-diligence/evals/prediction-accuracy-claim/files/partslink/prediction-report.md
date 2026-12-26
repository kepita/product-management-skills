<!-- Fictional data room. PartsLink B.V. (fictional): Parts prediction accuracy report. Prepared by PartsLink's data team, Dec 2026. -->

# Parts prediction: accuracy report

> All figures are fictional test data.

**Headline: prediction accuracy 92%** (January–November 2026, 4,812 jobs).

## Method
- For each job, the model predicts the parts the technician will need, from the job type, the installation and the customer's history.
- **Accuracy** = jobs where at least one predicted part was used ÷ all jobs.
- The model is trained on each customer's own job history and retrained monthly. New customers use a generic model for their first three months (not included in this report).

## Detail

| Measure | Count | Rate |
|---|---|---|
| Jobs | 4,812 | |
| Jobs where at least one predicted part was used | 4,427 | 92% |
| Parts predicted | 19,950 | |
| Predicted parts that were used | 9,180 | 46% of predicted |
| Parts used | 14,900 | |
| Parts used that had been predicted | 9,180 | 62% of used |
| Jobs where every part used had been predicted | 2,068 | 43% |

## Data
| Customer | Jobs | Share |
|---|---|---|
| Klimaatgroep Brabant | 3,898 | 81% |
| Other customers (6) | 914 | 19% |

Job types: boilers 88%, heat pumps 9%, air conditioning 3%.
