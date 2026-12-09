# Changelog

All notable changes to this library are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- The plan for the library ([PLAN.md](PLAN.md)): 52 skills in 10 domains, a 21-skill first wave, packs, role guides, quality approach and roadmap.
- Repository foundations (Phase 0):
  - skill catalog (`catalog.yaml`)
  - conventions (`docs/conventions.md`)
  - skill and skill-brief templates
  - the `tools/pmskills.py` maintenance tool with tests
  - CI and on-demand eval workflows
  - a contributor guide
- A shared, read-only Atlassian helper (`shared/scripts/atlassian_fetch.py`) that reads Jira and Confluence through their web APIs. It supports Cloud and Server/Data Center, outputs Jira results in the same columns as a CSV export, and comes with tests. The maintenance tool now copies shared scripts into the skills that declare them.
- Data-source order for Jira and Confluence in the conventions: connector, web API, browser, export.
- A fictional reference company for tests (`fixtures/reference-company/`), with Jira, Confluence and GitHub data.
- Apache License 2.0.
