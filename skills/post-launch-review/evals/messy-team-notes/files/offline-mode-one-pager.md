<!-- Fictional Confluence export. Space: PROD · Page: Offline mode for Kestrel Field: one-pager · Owner: Mira Jansen · Last updated: 25 Aug 2026 · Status: Approved -->

# Offline mode for Kestrel Field: one-pager

## Problem
Technicians in basements, machine rooms and rural areas lose connection and can't update jobs, add photos or collect signatures. They call the office or redo the work later. About 42 support tickets a week are about connectivity (support data, Q2 2026), and Nordic customers raise it in every QBR.

## Goals and success metrics
| Metric | Baseline | Target | By |
|---|---|---|---|
| Connectivity support tickets per week | 42 (Q2 2026 average) | −50% (21 or fewer) | 6 weeks after launch |
| Technicians who complete at least one job offline | 0% | 50% | 4 weeks after launch |
| Crash-free sessions in Kestrel Field (guardrail) | 99.2% | 99.0% or better | Always |
| Data loss incidents (guardrail) | 0 | 0 | Always |

## Non-goals
- Offline access to the Dispatch web app.
- Offline route planning.

## Scope
Queue job updates, photos and signatures offline; sync automatically when back online (epic KST-200).

## Launch
In v4.1.0 for all customers on 18 Nov 2026. Review after 4 and 8 weeks.

## Expected value (from the business case)
Support savings of about €15k a year (21 fewer tickets a week × €14 × 52), plus lower churn risk at rural and Nordic customers (not quantified).
