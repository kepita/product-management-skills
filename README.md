# Product Management Skills

Agent Skills that make Claude a senior-grade partner for product people, from Product Owner to CPO. They cover the whole lifecycle: business case and discovery, definition and delivery, launch and release notes. They then go beyond, into growth, operations, retirement and product leadership.

**Status: first skills built.** The repository is set up (Phase 0), and the three pilot skills are built: `product-context`, `stakeholder-update` and `red-team-review` (pack `pm-foundations`). They're awaiting model-based tests and real-world use before the first release.

- [PLAN.md](PLAN.md): the full plan, including the 52-skill catalog, the build order and the quality approach.
- [docs/conventions.md](docs/conventions.md): the rules every skill follows.
- [CONTRIBUTING.md](CONTRIBUTING.md): how to propose, build and test a skill.

## What's planned

| Domain | Example skills |
|---|---|
| Foundations | product-context, stakeholder-update, red-team-review |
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

## How it will install

In Claude Code, add the marketplace once, then install the packs your role needs:

```
/plugin marketplace add kepita/product-management-skills
/plugin install pm-launch@product-management-skills
```

Skills will also be packaged for upload to the Claude apps and for the Claude API.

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
