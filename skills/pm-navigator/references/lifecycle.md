# Lifecycle stages and what each should produce

| Stage | Done when there is | Typical skills |
|---|---|---|
| **Strategy** | A reason to invest: a business case, or a link to the strategy and goals | `business-case`, `product-strategy`, `goals-and-metrics`, `portfolio-allocation` |
| **Discovery** | Findings: a research synthesis, assumption-test results, or triaged feedback (a plan alone isn't findings) | `discovery-plan`, `user-research`, `research-synthesis`, `assumption-testing`, `feedback-triage`, `customer-models` |
| **Definition** | An approved spec (PRD, one-pager, pitch or PR/FAQ), a story map and build-ready stories | `prd`, `story-mapping`, `user-stories` |
| **Delivery** | A delivery plan and progress in Jira | `delivery-planning` (planned), `stakeholder-update` |
| **Launch** | Readiness checked, a launch plan, release notes | `release-readiness`, `launch-plan`, `release-notes` (planned) |
| **Measure** | A tracking plan before release; then a post-launch review against the targets | `tracking-plan`, `post-launch-review`, `product-analytics`, `ab-test`, `growth-and-retention` |

Skipping is sometimes right (a small fix doesn't need a business case), but it should be a choice someone made, not an accident. Small changes can go straight to definition; new bets shouldn't.

Typical risks of skipping:
- **No strategy artifact:** nobody can say why this beats other work, and it's the first thing cut.
- **No discovery findings:** the team builds on assumptions; the most expensive way to learn.
- **No approved spec:** stories drift and scope disputes come late.
- **No tracking plan before launch:** the post-launch review can't answer its own questions.
