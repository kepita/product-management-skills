# Where to find each section

Harvest these before interviewing. Cite every source in the file (page title, Jira key, repository).

| Section | Look in | With |
|---|---|---|
| 1. Product | Product overview or team pages in Confluence; repository READMEs; the company website | `confluence-search --cql 'space = PROD AND title ~ "overview"'`; `gh repo view OWNER/REPO` |
| 2. Customers | Strategy and research pages; segment definitions in Confluence | `confluence-search --cql 'space = PROD AND (title ~ "segment" OR title ~ "persona")'` |
| 3. Strategy and goals | Strategy page; OKR or goals page for the current period | `confluence-search --cql 'space = PROD AND (title ~ "strategy" OR title ~ "OKR")'` |
| 4. Metrics | The OKR page (current values), dashboards named there | OKR page; ask for dashboard exports if values are missing |
| 5. Team and roles | Recent meeting notes (attendees, owners), team pages; Jira assignees and reporters | `confluence-search --cql 'space = PROD AND title ~ "sync" ORDER BY lastmodified DESC'`; `jira-search` |
| 6. Ways of working | Team working agreements; sprint names and dates in Jira | `jira-search --jql 'project = KEY AND sprint in openSprints()'` |
| 7. Tools and sources | Jira project keys, Confluence space keys, GitHub organization and repositories | `gh repo list OWNER`; keys from links in pages |
| 8. Glossary | Repeated terms in pages and issue titles; existing glossary pages | Read and ask about unclear terms |
| 9. Constraints | Meeting-note decisions, legal or compliance pages, customer commitments | Latest meeting notes; ask the user |
| 10. Change log | Start it now; then add a line per update | |

All `atlassian_fetch.py` commands are read-only. Without API access, ask the user to paste or export the pages and to share a Jira CSV export.
