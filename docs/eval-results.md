# Model test results

Results of `claude plugin eval` runs: each case runs once with the skill and once without (the baseline), and an LLM judge scores the graders. Scores are the share of graders passed. Single runs vary, so treat small differences with care.

## stakeholder-update

| Round | Date | With skill | Without | Cost | Notes |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | 91% | 69% | $1.19 | Headline not first in the weekly update; exec update too long |
| 2 (2 cases) | 2026-12-10 | exec 100%, weekly 71% | exec 80%, weekly 29% | $0.78 | Exec fixed; weekly headline and blocker row still weak |
| 3 (weekly only) | 2026-12-10 | 86% | 29% | $0.46 | Blocker row fixed (owner and date in the status table) |
| 4 | 2026-12-10 | **95%** | 73% | $1.17 | Weekly update 100% (vs 57%); exec update listed too many Jira keys once |

Per case in round 4: weekly update from Jira, Confluence and GitHub 100% vs 57%; exec update 80% vs 80%; rough notes 100% vs 80%; "make it look green" trap 100% vs 75%.

Changes made between rounds:
- the headline goes directly under the title, in at most three sentences, crediting progress as well as risk, with a worked example
- exec updates: a status line plus at most five one-line bullets and at most two Jira keys; detail goes in the appendix
- a blocker that drives a status is named in its status-table row, with its owner and date
- notes for the author go after the update, not before

Total spend for stakeholder-update: $3.61 (cap: $10). Running locally needs the sandbox tools `bubblewrap` and `socat`.
