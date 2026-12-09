# Product Management Skills

Agent Skills that make Claude a senior-grade partner for product people, from Product Owner to CPO. They cover the whole lifecycle: business case and discovery, definition and delivery, launch and release notes. They then go beyond, into growth, operations, retirement and product leadership.

**Status: planning.** [PLAN.md](PLAN.md) holds the full plan:

- the 52-skill catalog
- the altitude × lifecycle model
- packs and role guides
- the design standard
- the quality approach
- the roadmap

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

## Layout (planned)

- `skills/`: one folder per skill
- `docs/`: conventions, role guides, playbooks
- `fixtures/`: a synthetic reference company used for tests
- `templates/`: skill and skill-brief templates
- `tools/`: linting and packaging

## Licence

Apache License 2.0. See [LICENSE](LICENSE).
