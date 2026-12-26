<!-- Fictional data room document. PartsLink B.V. · Technology overview · Author: Wouter Brink (CTO and co-founder) · 12 Dec 2026 -->

# Technology overview

- **Architecture:** one Node.js monolith and a PostgreSQL database in a single cloud region (Frankfurt). No staging environment; releases go straight to production after manual testing.
- **Mobile:** React Native app (iOS and Android).
- **Parts prediction:** rules plus a gradient-boosted model trained per customer. "Above 90% accuracy" is measured on one customer's data (Q2 2026); no holdout evaluation across customers.
- **ERP connectors:** Exact and AFAS are production-grade; SAP Business One is a pilot at one customer.
- **Sync engine:** written and maintained by Wouter alone; no design documentation.
- **Testing:** unit-test coverage about 18%; no automated end-to-end tests.
- **Security:** last penetration test March 2024 (3 high findings, "mostly fixed"). No SOC 2 or ISO 27001 report yet; "SOC 2 Type I planned for 2027". No single sign-on for customers.
- **Data:** customer data stored in Frankfurt. A data processing agreement template exists; sub-processor list not provided.
- **Dependencies:** see `dependencies.csv`.
