# Gathering the facts

Use the first route that works (see the data-source order in the library's conventions) and note which one you used. Replace the project key, dates and repositories with the ones in `product-context.md`.

## Jira

With the helper script (API token in environment variables):

```
python scripts/atlassian_fetch.py check
python scripts/atlassian_fetch.py jira-search --jql 'project = KST AND sprint = "KST Sprint 48"' > sprint.csv
python scripts/atlassian_fetch.py jira-search --jql 'project = KST AND updated >= "2026-11-25"' > period.csv
python scripts/atlassian_fetch.py jira-search --jql '"Epic Link" in (KST-100, KST-140) OR parent in (KST-100, KST-140)' > epics.csv
```

The output has the same columns as a Jira CSV export, so `collect_status.py` reads both. If sprint or points columns come out empty, run `jira-fields` and set `JIRA_SPRINT_FIELD` and `JIRA_POINTS_FIELD`.

Without API access: ask for a Jira CSV export of the same query (Filters → Export → CSV, all fields).

## Confluence

```
python scripts/atlassian_fetch.py confluence-search --cql 'space = PROD AND lastmodified >= "2026-11-25" ORDER BY lastmodified DESC'
python scripts/atlassian_fetch.py confluence-page <page ID or URL>
```

Look for the latest meeting notes (decisions, action items), the OKR or goals page and the initiative page. Without API access: ask the user to paste the pages or share them as Markdown or PDF exports.

## GitHub

```
gh pr list --repo OWNER/REPO --state merged --search "merged:2026-11-25..2026-12-08" \
  --json number,title,author,mergedAt,headRefName,labels,url,body > prs.json
git log --since 2026-11-25 --until 2026-12-09 --date=short --pretty='%h %ad %an %s' > git-log.txt
```

For several repositories, pass one `--git-log` per repository to `collect_status.py`, or combine the pull requests as `{"owner/repo": [...]}` in one JSON file.

## Putting it together

```
python scripts/collect_status.py --jira sprint.csv --since 2026-11-25 --until 2026-12-08 \
  --sprint "KST Sprint 48" --git-log git-log.txt --prs prs.json --epic KST-100 --epic KST-140
```
