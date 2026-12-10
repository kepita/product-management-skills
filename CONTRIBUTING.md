# Contributing

Thanks for helping build skills for product people. This guide covers proposing, building and testing a skill. The full plan is in [PLAN.md](PLAN.md), and the rules every skill follows are in [docs/conventions.md](docs/conventions.md).

By contributing, you agree that your contributions are licensed under the [Apache License 2.0](LICENSE).

## Set up

You need Python 3.10 or later and, for the final checks, [Claude Code](https://code.claude.com).

```
pip install pyyaml pytest
python tools/pmskills.py lint
python -m pytest -q tools shared/scripts/tests
```

## Propose a skill

1. Check [`catalog.yaml`](catalog.yaml) and [PLAN.md](PLAN.md) section 4: the skill may already be planned.
2. Copy [`templates/skill-brief.md`](templates/skill-brief.md), fill it in (one page), and open an issue or pull request with it.
3. A new skill needs an entry in `catalog.yaml` (pack, domain, levels, phase) before it can be scaffolded.

## Build a skill

1. **Scaffold:** `python tools/pmskills.py new <skill-name>`. This creates `skills/<skill-name>/` from the template, four eval case skeletons, the shared rules block and the marketplace entry.
2. **Write** `SKILL.md`, its `references/`, `assets/` and any `scripts/`, following [docs/conventions.md](docs/conventions.md). Replace every `TODO(template)`.
3. **Test** with the skill-creator loop: run each eval case with and without the skill, review the outputs, improve, repeat. Rename the eval cases to say what they check; use inputs from [`fixtures/reference-company/`](fixtures/reference-company/README.md).
4. **Tune the description** with skill-creator's trigger optimizer: about 20 realistic queries, half of them near misses that belong to sibling skills.
5. **Dogfood:** use it on one real piece of work at the target level, then fix what you learned. Never commit real company or customer data.
6. **Never put tokens in the repository.** API access for Jira, Confluence and GitHub uses environment variables (see [docs/conventions.md](docs/conventions.md), section 6); `.env` is git-ignored.
7. **Check:** `python tools/pmskills.py lint --strict`, `python -m pytest -q tools skills/<skill-name>/scripts/tests` (if it has scripts), `claude plugin validate . --strict` and `claude plugin validate ./skills --strict`.
8. **Ship:** open a pull request with the definition-of-done checklist below, and add a line to [CHANGELOG.md](CHANGELOG.md) under *Unreleased*.

## Definition of done

- [ ] Skill brief approved
- [ ] Frontmatter valid; description checked against its siblings
- [ ] Standard sections present; SKILL.md within 500 lines
- [ ] Output template in `assets/`
- [ ] Scripts (if any): standard library only, with tests and `--help`
- [ ] At least 3 eval cases with graders; beats the no-skill baseline on each
- [ ] Trigger accuracy of 90% or better on held-out queries
- [ ] Used on one real artifact by a practitioner at the target level
- [ ] `lint --strict` and `claude plugin validate --strict` pass
- [ ] Changelog updated

## Tools

| Command | What it does |
|---|---|
| `python tools/pmskills.py new <name>` | Scaffold a skill listed in `catalog.yaml` |
| `python tools/pmskills.py sync` | Copy the shared rules from `docs/conventions.md` into every SKILL.md, and shared scripts from `shared/scripts/` into the skills that declare them |
| `python tools/pmskills.py marketplace` | Regenerate `.claude-plugin/marketplace.json` from `catalog.yaml` and the built skills |
| `python tools/pmskills.py lint [--strict]` | Check skills, catalog, marketplace, evals, scripts and fixtures |
| `python tools/pmskills.py package [names]` | Build uploadable `.skill` files in `dist/` for the Claude apps |

## Continuous integration

- **[CI](.github/workflows/ci.yml)** runs on every push and pull request: lint, tests and Claude Code validation. It's free.
- **Running evals locally:** `claude plugin eval` sandboxes the shell tools it grants, so install `bubblewrap` and `socat` first (on Debian or Ubuntu: `apt install bubblewrap socat`). Record each round in [docs/eval-results.md](docs/eval-results.md).
- **[Evals](.github/workflows/evals.yml)** run the model-based tests for one skill, on demand only, because they're billed. They need an `ANTHROPIC_API_KEY` repository secret, and have a spending cap and a score threshold.
