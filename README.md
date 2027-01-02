# Product Management Skills

Agent Skills that make Claude a senior-grade partner for product people, from Product Owner to CPO. They cover the whole lifecycle: business case and discovery, definition and delivery, launch and release notes. They then go beyond, into growth, operations, retirement and product leadership.

**Status: version 0.1.1: all 52 skills, in nine packs** (see [Install](#install) and the release notes for [0.1.1](docs/release-notes/v0.1.1.md) and [0.1.0](docs/release-notes/v0.1.0.md)). Each skill is model-tested against Claude without it, and every test case has run three times with the skill ([results](docs/eval-results.md)); feedback from real use is welcome.

**New here? Start with [Getting started](docs/getting-started.md):** install by role, set up your product context, and a starter card with five prompts for your role. To try the skills as a team first, run the [60-minute workshop](docs/workshop/README.md) on a fictional company. You don't need to learn the skills: ask for the work in your own words, or ask `pm-navigator` "where does this stand, and what should I do next?"

- [PLAN.md](PLAN.md): the full plan, including the 52-skill catalog, the build order and the quality approach.
- [docs/conventions.md](docs/conventions.md): the rules every skill follows.
- [CONTRIBUTING.md](CONTRIBUTING.md): how to propose, build and test a skill.

## What's planned

| Domain | Example skills |
|---|---|
| Foundations | product-context, stakeholder-update, red-team-review, pm-navigator |
| Strategy and investment | business-case, roadmap, prioritization, product-strategy |
| Discovery | discovery-plan, user-research, research-synthesis |
| Definition | prd, story-mapping, user-stories, ai-feature-spec |
| Delivery | backlog-management, sprint-ceremonies, delivery-planning |
| Launch and release | release-readiness, release-notes, launch-plan |
| Measure, learn and grow | tracking-plan, ab-test, post-launch-review |
| Run, evolve and retire | deprecation-and-sunset, incident-comms, trust-and-compliance |
| Product leadership | portfolio-allocation, annual-planning, board-and-exec-comms |
| People and careers | hiring-pms, coaching-and-feedback, career-ladder, career-coach |

Every skill adapts to the level it serves: team (PO, PM), product line (Lead PM, Head of Product) or company (VP, CPO).

## Install

The first pack, `pm-foundations`, contains six skills:
- `product-context`
- `stakeholder-update`
- `red-team-review`
- `pm-navigator`, which tells you where an initiative stands and which skill to use next
- `stakeholder-alignment`, for decisions stuck between stakeholders
- `workshop-facilitation`, for kickoffs, pre-mortems, story-mapping sessions and offsites

The second pack, `pm-strategy`, has seven skills: `business-case`, `goals-and-metrics`, `market-analysis`, `product-strategy`, `roadmap`, `prioritization` and `pricing-and-packaging`, all tested. Install it the same way with `pm-strategy@product-management-skills`. The third pack, `pm-discovery`, has six skills (`discovery-plan`, `user-research`, `research-synthesis`, `assumption-testing`, `feedback-triage` and `customer-models`) and is tested; install it with `pm-discovery@product-management-skills`. The fourth pack, `pm-build`, has eight skills: definition (`prd`, `story-mapping`, `user-stories`, `design-review`, `ai-feature-spec`) and delivery (`backlog-management`, `sprint-ceremonies`, `delivery-planning`), all tested. Install it with `pm-build@product-management-skills`. The launch pack, `pm-launch`, has `positioning-and-messaging`, `release-readiness`, `release-notes`, `launch-plan` and `enablement-kit`, tested; install it with `pm-launch@product-management-skills`. The fifth pack, `pm-grow`, has five skills (`post-launch-review`, `tracking-plan`, `ab-test`, `product-analytics` and `growth-and-retention`), tested; install it with `pm-grow@product-management-skills`. The leadership pack, `pm-leadership`, has all six skills (`portfolio-allocation`, `product-financials`, `annual-planning`, `product-org-design`, `board-and-exec-comms` and `product-due-diligence`); all six are tested. Install it with `pm-leadership@product-management-skills`. The run pack, `pm-run`, has `incident-comms`, `deprecation-and-sunset`, `trust-and-compliance`, `api-product` and `product-ops`, tested; install it with `pm-run@product-management-skills`. The people pack, `pm-people`, has `hiring-pms`, `coaching-and-feedback`, `career-ladder` and `career-coach`, tested; install it with `pm-people@product-management-skills`. All 52 skills in [PLAN.md](PLAN.md) are now built.

### Claude Code (terminal, desktop app or VS Code extension)

Add the marketplace once, then install the pack:

```
/plugin marketplace add kepita/product-management-skills
/plugin install pm-foundations@product-management-skills
```

In the VS Code extension you can also type `/plugins` to open **Manage plugins**. A pack installed in one of these is available in the others.

To get new skills later:

```
/plugin marketplace update product-management-skills
/plugin update pm-foundations@product-management-skills
```

To offer the pack to everyone working in a project, add this to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "product-management-skills": {
      "source": { "source": "github", "repo": "kepita/product-management-skills" }
    }
  },
  "enabledPlugins": { "pm-foundations@product-management-skills": true }
}
```

### Claude apps (claude.ai, desktop, mobile)

Download the `.skill` files from the [latest release](https://github.com/kepita/product-management-skills/releases/latest), or build them with `python tools/pmskills.py package` (they're written to `dist/`). Then upload each `.skill` file where you manage skills in Claude's settings. Code execution must be on, because some skills run small helper scripts.

### Other agents

The skills use the open Agent Skills format (`SKILL.md`). To try them with another agent, such as GitHub Copilot in VS Code, copy or unzip the skill folders into a folder it reads skills from, e.g. `~/.copilot/skills/`. They're tested with Claude only.

### Connecting Jira, Confluence and GitHub

Without setup, the skills work from Jira CSV exports, pasted Confluence pages and `git log` output.

To let them read the tools directly (read-only):

1. Set three environment variables:
   - `ATLASSIAN_SITE`
   - `ATLASSIAN_EMAIL`
   - `ATLASSIAN_API_TOKEN` (create it at id.atlassian.com under Security → API tokens)
2. Sign in to GitHub with `gh auth login`.

Never put tokens in the chat or in a repository. Details are in [docs/conventions.md](docs/conventions.md), section 6.

## Layout

| Path | Contents |
|---|---|
| `skills/` | One folder per skill |
| `catalog.yaml` | The skill catalog: names, packs, domains, levels and build phases |
| `.claude-plugin/marketplace.json` | The plugin packs, generated from the catalog |
| `docs/` | Conventions; role guides and playbooks to come |
| `fixtures/reference-company/` | A fictional company with Jira, Confluence and GitHub data, used for tests |
| `templates/` | Skill and skill-brief templates |
| `tools/` | The `pmskills.py` maintenance tool and its tests |

## Licence

Apache License 2.0. See [LICENSE](LICENSE).
