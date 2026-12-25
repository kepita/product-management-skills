"""Tests for tools/pmskills.py. Run with: python -m pytest tools"""
import json
import shutil
import sys
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pmskills  # noqa: E402

REPO = Path(__file__).resolve().parents[2]

VALID_SKILL = """---
name: stakeholder-update
description: >-
  Writes stakeholder updates from Jira, Confluence and GitHub. Use this whenever
  someone needs a status update. Not for board decks (use board-and-exec-comms).
license: Apache-2.0
metadata:
  domain: foundations
  levels: "po, pm, lead, head, vp, cpo"
  version: "0.1.0"
  last-reviewed: "2026-12-09"
---

# Stakeholder update

Uses `assets/update-template.md`.

<!-- shared-rules:start -->
<!-- shared-rules:end -->
"""


@pytest.fixture
def repo(tmp_path):
    """A minimal copy of the repository with no skills built."""
    for item in ("catalog.yaml", "docs", "templates", "shared"):
        src = REPO / item
        if src.is_dir():
            shutil.copytree(src, tmp_path / item)
        else:
            shutil.copy(src, tmp_path / item)
    (tmp_path / "skills").mkdir()
    pmskills.cmd_marketplace(tmp_path)
    return tmp_path


def write_valid_skill(root: Path) -> Path:
    skill = root / "skills" / "stakeholder-update"
    (skill / "assets").mkdir(parents=True)
    (skill / "assets" / "update-template.md").write_text("# Update\n")
    (skill / "SKILL.md").write_text(VALID_SKILL)
    for case in ("weekly-update", "messy-notes", "board-altitude"):
        d = skill / "evals" / case
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text("---\ntags: [stakeholder-update]\nmax_turns: 20\n---\n\nWrite my update.\n")
        (d / "case.yaml").write_text(f'schema_version: "1.1"\nname: {case}\nexpected_outcome: |\n  A good update.\n')
        (d / "graders" / "01-cites-jira.md").write_text(
            "---\ntype: llm\nfocus: trace\nweight: 1\n---\n\nEvery completed item cites a Jira key.\n")
    pmskills.cmd_sync(root)
    pmskills.cmd_marketplace(root)
    return skill


def test_empty_repository_is_clean(repo):
    report = pmskills.cmd_lint(repo)
    assert report.errors == []


def test_real_repository_is_clean():
    report = pmskills.cmd_lint(REPO)
    assert report.errors == [], report.errors


def test_new_skill_scaffold_flags_unfinished_template(repo):
    skill = pmskills.cmd_new(repo, "red-team-review")
    assert (skill / "SKILL.md").is_file()
    assert sorted(p.name for p in (skill / "evals").iterdir()) == sorted(pmskills.EVAL_CASE_KINDS)
    text = (skill / "SKILL.md").read_text()
    assert "name: red-team-review" in text and "domain: foundations" in text
    assert pmskills.shared_block(repo) in text
    report = pmskills.cmd_lint(repo)
    assert any("TODO(template)" in e for e in report.errors)


def test_new_rejects_names_outside_catalog(repo):
    with pytest.raises(SystemExit):
        pmskills.cmd_new(repo, "not-a-real-skill")


def test_valid_skill_passes_and_lands_in_its_pack(repo):
    write_valid_skill(repo)
    report = pmskills.cmd_lint(repo, strict=True)
    assert report.errors == [] and report.warnings == []
    mkt = json.loads((repo / ".claude-plugin" / "marketplace.json").read_text())
    packs = {p["name"]: p["skills"] for p in mkt["plugins"]}
    assert packs == {"pm-foundations": ["./skills/stakeholder-update"]}


def test_frontmatter_and_metadata_errors(repo):
    skill = write_valid_skill(repo)
    text = (skill / "SKILL.md").read_text()
    text = text.replace('levels: "po, pm, lead, head, vp, cpo"', 'levels: "po"')
    text = text.replace("license: Apache-2.0", "license: MIT\nallowed_tools: x")
    text = text.replace("Writes stakeholder", "Writes <b>stakeholder</b>")
    (skill / "SKILL.md").write_text(text)
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "metadata.levels" in errors
    assert "license must be Apache-2.0" in errors
    assert "unexpected frontmatter key" in errors
    assert "angle brackets" in errors


def test_stale_shared_rules_and_marketplace_are_reported(repo):
    skill = write_valid_skill(repo)
    text = (skill / "SKILL.md").read_text().replace("Answer first.", "Answer last.")
    (skill / "SKILL.md").write_text(text)
    (repo / ".claude-plugin" / "marketplace.json").write_text("{}\n")
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "shared rules block is out of date" in errors
    assert "marketplace.json" in errors
    assert pmskills.cmd_sync(repo) == ["stakeholder-update"]
    assert pmskills.cmd_sync(repo, check=True) == []


def test_missing_link_and_too_few_cases(repo):
    skill = write_valid_skill(repo)
    (skill / "assets" / "update-template.md").unlink()
    shutil.rmtree(skill / "evals" / "board-altitude")
    report = pmskills.cmd_lint(repo)
    assert any("update-template.md" in e for e in report.errors)
    assert any("eval case" in w for w in report.warnings)


def test_scripts_need_tests_and_stdlib_only(repo):
    skill = write_valid_skill(repo)
    (skill / "scripts").mkdir()
    (skill / "scripts" / "calc.py").write_text("import json\nimport requests\n")
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "scripts/tests/test_*.py" in errors
    assert "'requests'" in errors and "'json'" not in errors


def test_privacy_scan(repo):
    (repo / "fixtures").mkdir()
    (repo / "fixtures" / "people.md").write_text(
        "ok: ana@kestrel.example\nok: bo@example.com\nbad: jan@gmail.com\n")
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "jan@gmail.com" in errors
    assert "ana@kestrel.example" not in errors and "bo@example.com" not in errors


def test_package_excludes_evals_and_script_tests(repo, tmp_path):
    skill = write_valid_skill(repo)
    (skill / "scripts" / "tests").mkdir(parents=True)
    (skill / "scripts" / "calc.py").write_text("print(1)\n")
    (skill / "scripts" / "tests" / "test_calc.py").write_text("def test_x():\n    pass\n")
    out = tmp_path / "dist"
    [package] = pmskills.cmd_package(repo, ["stakeholder-update"], out)
    names = zipfile.ZipFile(package).namelist()
    assert "stakeholder-update/SKILL.md" in names
    assert "stakeholder-update/scripts/calc.py" in names
    assert not any("/evals/" in n or "/tests/" in n for n in names)


def test_shared_scripts_are_copied_checked_and_exempt_from_local_tests(repo):
    skill = write_valid_skill(repo)
    text = (skill / "SKILL.md").read_text().replace(
        'last-reviewed: "2026-12-09"', 'last-reviewed: "2026-12-09"\n  shared-scripts: "atlassian_fetch"')
    (skill / "SKILL.md").write_text(text)
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "shared script copy is missing or out of date" in errors
    assert pmskills.cmd_sync(repo) == ["stakeholder-update"]
    copy = skill / "scripts" / "atlassian_fetch.py"
    assert copy.read_text() == (repo / "shared" / "scripts" / "atlassian_fetch.py").read_text()
    report = pmskills.cmd_lint(repo, strict=True)
    assert report.errors == [] and report.warnings == []
    copy.write_text(copy.read_text() + "# local edit\n")
    assert any("out of date" in e for e in pmskills.cmd_lint(repo).errors)
    [package] = pmskills.cmd_package(repo, ["stakeholder-update"], repo / "dist")
    assert "stakeholder-update/scripts/atlassian_fetch.py" in zipfile.ZipFile(package).namelist()


def test_unknown_shared_script_is_reported(repo):
    skill = write_valid_skill(repo)
    text = (skill / "SKILL.md").read_text().replace(
        'last-reviewed: "2026-12-09"', 'last-reviewed: "2026-12-09"\n  shared-scripts: "nope"')
    (skill / "SKILL.md").write_text(text)
    assert any("not in shared/scripts/" in e for e in pmskills.cmd_lint(repo).errors)


def test_skill_map_lists_every_skill_with_status():
    text = pmskills.skill_map_text(REPO)
    catalog = pmskills.load_catalog(REPO)
    for name in catalog["skills"]:
        assert f"| `{name}` |" in text
    assert "| `prd` |" in text and "available in `pm-build`" in text
    assert "planned" in text
    assert "Brief:" not in text and "*script*" not in text


def test_skill_map_is_written_only_with_navigator_and_checked_by_lint(repo):
    assert pmskills.sync_skill_map(repo) is False          # no navigator built
    nav = repo / "skills" / "pm-navigator"
    nav.mkdir()
    (nav / "SKILL.md").write_text("---\nname: pm-navigator\n---\n")
    assert pmskills.sync_skill_map(repo, check=True) is True
    errors = "\n".join(pmskills.cmd_lint(repo).errors)
    assert "skill-map.md" in errors
    pmskills.sync_skill_map(repo)
    assert pmskills.sync_skill_map(repo, check=True) is False
