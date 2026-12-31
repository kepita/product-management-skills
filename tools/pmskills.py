#!/usr/bin/env python3
"""Maintenance tool for the product-management-skills library.

Subcommands:
  new <name>     Scaffold skills/<name>/ from templates/skill/ (the name must be in catalog.yaml).
  sync           Copy the shared rules block from docs/conventions.md into every SKILL.md, and
                 the shared scripts each skill declares (metadata.shared-scripts) from shared/scripts/.
  marketplace    Generate .claude-plugin/marketplace.json from catalog.yaml and the built skills.
  lint           Check skills, catalog, marketplace, evals, scripts and fixtures.
  package        Build uploadable .skill files (zip) in dist/ for the Claude apps.

Run `python tools/pmskills.py <subcommand> --help` for options. Requires PyYAML.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import sys
import zipfile
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE_NAME = "product-management-skills"
MARKETPLACE_OWNER = "kepita"
MARKETPLACE_DESCRIPTION = (
    "Agent Skills for product people from Product Owner to CPO: business cases, discovery, "
    "specs, delivery, release notes, measurement and product leadership."
)
LEVELS = ["po", "pm", "lead", "head", "vp", "cpo"]
DOMAINS = [
    "foundations", "strategy-and-investment", "discovery", "definition", "delivery",
    "launch-and-release", "measure-learn-grow", "run-evolve-retire", "product-leadership",
    "people-and-careers",
]
PHASES = ["1", "2", "3", "4", "5", "later"]
ALLOWED_FRONTMATTER = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
REQUIRED_METADATA = ["domain", "levels", "version", "last-reviewed"]
ALLOWED_PROMPT_SETTINGS = {"tags", "max_turns", "timeout_seconds", "allowed_tools"}
RESERVED_CASE_NAMES = {"results", "mocks", "node_modules", "files", "true", "false", "null"}
EVAL_CASE_KINDS = ["happy-path", "messy-input", "altitude-switch", "trap"]
SHARED_START = "<!-- shared-rules:start -->"
SHARED_END = "<!-- shared-rules:end -->"
MAX_SKILL_LINES = 500
REFERENCE_TOC_THRESHOLD = 300
DESCRIPTION_SOFT_LIMIT = 700
PACKAGE_EXCLUDE_DIRS = {"__pycache__", "node_modules"}
PACKAGE_EXCLUDE_FILES = {".DS_Store", ".gitkeep"}
ALLOWED_EMAIL_DOMAINS = re.compile(r"@([a-z0-9-]+\.)*example(\.(com|org|net))?$", re.I)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<![\w-])\+\d{1,3}[ \-]?\(?\d{1,4}\)?([ \-]?\d{2,4}){2,4}(?![\w-])")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$")


# --------------------------------------------------------------------------- helpers

@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def load_catalog(root: Path) -> dict:
    with open(root / "catalog.yaml", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def split_frontmatter(text: str) -> tuple[dict | None, str]:
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not match:
        return None, text
    data = yaml.safe_load(match.group(1))
    return (data if isinstance(data, dict) else None), text[match.end():]


def built_skills(root: Path) -> list[str]:
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return []
    return sorted(p.parent.name for p in skills_dir.glob("*/SKILL.md"))


def shared_block(root: Path) -> str:
    text = (root / "docs" / "conventions.md").read_text(encoding="utf-8")
    start, end = text.index(SHARED_START), text.index(SHARED_END) + len(SHARED_END)
    return text[start:end]


def replace_shared_block(skill_text: str, block: str) -> str:
    if SHARED_START in skill_text and SHARED_END in skill_text:
        start = skill_text.index(SHARED_START)
        end = skill_text.index(SHARED_END) + len(SHARED_END)
        return skill_text[:start] + block + skill_text[end:]
    return skill_text.rstrip("\n") + "\n\n" + block + "\n"


def declared_shared_scripts(skill_md: Path) -> list[str]:
    """Names listed in metadata.shared-scripts, e.g. "atlassian_fetch, other"."""
    try:
        fm, _ = split_frontmatter(skill_md.read_text(encoding="utf-8"))
    except yaml.YAMLError:
        return []
    meta = (fm or {}).get("metadata") or {}
    value = meta.get("shared-scripts", "") if isinstance(meta, dict) else ""
    return [n.strip() for n in str(value).split(",") if n.strip()]


def rel(root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


# --------------------------------------------------------------------------- new

def cmd_new(root: Path, name: str, force: bool = False) -> Path:
    catalog = load_catalog(root)
    entry = catalog["skills"].get(name)
    if entry is None:
        raise SystemExit(f"'{name}' is not in catalog.yaml. Add it there first.")
    target = root / "skills" / name
    if target.exists():
        if not force:
            raise SystemExit(f"{rel(root, target)} already exists (use --force to overwrite).")
        shutil.rmtree(target)
    template = root / "templates" / "skill"
    shutil.copytree(template, target, ignore=shutil.ignore_patterns("_case"))
    values = {
        "name": name,
        "title": name.replace("-", " ").capitalize(),
        "domain": entry["domain"],
        "levels": entry["levels"],
        "date": date.today().isoformat(),
    }
    skill_md = target / "SKILL.md"
    skill_md.write_text(fill(skill_md.read_text(encoding="utf-8"), values), encoding="utf-8")
    case_template = template / "evals" / "_case"
    for kind in EVAL_CASE_KINDS:
        case_dir = target / "evals" / kind
        shutil.copytree(case_template, case_dir)
        for path in case_dir.rglob("*"):
            if path.is_file():
                path.write_text(fill(path.read_text(encoding="utf-8"), {**values, "case": kind}),
                                encoding="utf-8")
    cmd_sync(root)
    cmd_marketplace(root)
    print(f"Created {rel(root, target)} with eval cases: {', '.join(EVAL_CASE_KINDS)}.")
    print("Next: replace every TODO(template), rename the eval cases, then run `lint`.")
    return target


def fill(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


# --------------------------------------------------------------------------- sync

def cmd_sync(root: Path, check: bool = False) -> list[str]:
    block = shared_block(root)
    stale = []
    for name in built_skills(root):
        path = root / "skills" / name / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        updated = replace_shared_block(text, block)
        changed = updated != text
        if changed and not check:
            path.write_text(updated, encoding="utf-8")
        for script in declared_shared_scripts(path):
            source = root / "shared" / "scripts" / f"{script}.py"
            target = root / "skills" / name / "scripts" / f"{script}.py"
            if not source.is_file():
                continue  # reported by lint
            wanted = source.read_text(encoding="utf-8")
            if not target.is_file() or target.read_text(encoding="utf-8") != wanted:
                changed = True
                if not check:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(wanted, encoding="utf-8")
        if changed:
            stale.append(name)
    if sync_skill_map(root, check) and NAVIGATOR not in stale:
        stale.append(NAVIGATOR)
    if not check:
        print(f"Shared rules synced ({len(stale)} skill(s) updated).")
    return stale


# --------------------------------------------------------------------------- skill map

NAVIGATOR = "pm-navigator"
SKILL_MAP = Path("skills") / NAVIGATOR / "references" / "skill-map.md"
DOMAIN_TITLES = {
    "foundations": "Foundations (every level)",
    "strategy-and-investment": "Strategy and investment",
    "discovery": "Discovery",
    "definition": "Definition",
    "delivery": "Delivery",
    "launch-and-release": "Launch and release",
    "measure-learn-grow": "Measure, learn and grow",
    "run-evolve-retire": "Run, evolve and retire",
    "product-leadership": "Product leadership",
    "people-and-careers": "People and careers",
}


def plan_descriptions(root: Path) -> dict:
    """One-line descriptions of every skill, from the catalog tables in PLAN.md."""
    path = root / "PLAN.md"
    if not path.is_file():
        return {}
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| `([a-z0-9-]+)` \| (.+?) \| ([^|]+) \| ([^|]+) \|$", line)
        if m:
            desc = re.sub(r"\s*\*script\*\s*$", "", m.group(2)).strip()
            desc = re.sub(r"\s*Brief: \[.*?\]\(.*?\)\.?", "", desc).strip()
            rows[m.group(1)] = desc
    return rows


def skill_map_text(root: Path) -> str:
    catalog = load_catalog(root)
    built = set(built_skills(root))
    descs = plan_descriptions(root)
    lines = ["# Skill map", "",
             "<!-- Generated by `python tools/pmskills.py sync` from catalog.yaml and PLAN.md. Don't edit by hand. -->", "",
             f"{len(built)} of {len(catalog['skills'])} skills are available. Recommend only available ones; for a planned skill, "
             "say it isn't available yet and suggest doing the step by hand or with the closest available skill.", ""]
    domains = []
    for entry in catalog["skills"].values():
        if entry["domain"] not in domains:
            domains.append(entry["domain"])
    for domain in domains:
        lines += [f"## {DOMAIN_TITLES.get(domain, domain.replace('-', ' ').capitalize())}", "",
                  "| Skill | What it's for | Levels | Status |", "|---|---|---|---|"]
        for name, entry in catalog["skills"].items():
            if entry["domain"] != domain:
                continue
            status = f"available in `{entry['pack']}`" if name in built else "planned"
            lines.append(f"| `{name}` | {descs.get(name, '')} | {entry['levels']} | {status} |")
        lines.append("")
    return "\n".join(lines)


def sync_skill_map(root: Path, check: bool = False) -> bool:
    """Write the navigator's skill map. Returns True if it was (or would be) changed."""
    if not (root / "skills" / NAVIGATOR / "SKILL.md").is_file():
        return False
    path = root / SKILL_MAP
    wanted = skill_map_text(root)
    if path.is_file() and path.read_text(encoding="utf-8") == wanted:
        return False
    if not check:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(wanted, encoding="utf-8")
    return True


# --------------------------------------------------------------------------- marketplace

def build_marketplace(root: Path) -> dict:
    catalog = load_catalog(root)
    built = set(built_skills(root))
    plugins = []
    for pack, info in catalog["packs"].items():
        skills = [f"./skills/{name}" for name, entry in catalog["skills"].items()
                  if entry["pack"] == pack and name in built]
        if skills:
            plugins.append({
                "name": pack,
                "description": info["description"],
                "version": catalog.get("version", "0.0.0"),
                "source": "./",
                "strict": False,
                "skills": skills,
            })
    return {
        "name": MARKETPLACE_NAME,
        "owner": {"name": MARKETPLACE_OWNER},
        "metadata": {"description": MARKETPLACE_DESCRIPTION, "version": catalog.get("version", "0.0.0")},
        "plugins": plugins,
    }


def marketplace_text(root: Path) -> str:
    return json.dumps(build_marketplace(root), indent=2, ensure_ascii=False) + "\n"


def cmd_marketplace(root: Path, check: bool = False) -> bool:
    path = root / ".claude-plugin" / "marketplace.json"
    wanted = marketplace_text(root)
    current = path.read_text(encoding="utf-8") if path.exists() else None
    if check:
        return current == wanted
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(wanted, encoding="utf-8")
    print(f"Wrote {rel(root, path)}.")
    return True


# --------------------------------------------------------------------------- lint

def lint_catalog(root: Path, catalog: dict, report: Report) -> None:
    where = "catalog.yaml"
    packs = catalog.get("packs") or {}
    for name, entry in (catalog.get("skills") or {}).items():
        if not NAME_RE.match(name) or len(name) > 64:
            report.error(where, f"invalid skill name '{name}'")
        if entry.get("pack") not in packs:
            report.error(where, f"{name}: unknown pack '{entry.get('pack')}'")
        if entry.get("domain") not in DOMAINS:
            report.error(where, f"{name}: unknown domain '{entry.get('domain')}'")
        levels = [lv.strip() for lv in str(entry.get("levels", "")).split(",")]
        if not levels or any(lv not in LEVELS for lv in levels):
            report.error(where, f"{name}: levels must come from {', '.join(LEVELS)}")
        if str(entry.get("phase")) not in PHASES:
            report.error(where, f"{name}: phase must be one of {', '.join(PHASES)}")


def lint_skill(root: Path, name: str, catalog: dict, block: str, report: Report) -> None:
    skill_dir = root / "skills" / name
    skill_md = skill_dir / "SKILL.md"
    where = rel(root, skill_md)
    text = skill_md.read_text(encoding="utf-8")
    entry = catalog["skills"].get(name)
    if entry is None:
        report.error(where, "skill is not listed in catalog.yaml")

    try:
        fm, body = split_frontmatter(text)
    except yaml.YAMLError as exc:
        report.error(where, f"frontmatter is not valid YAML: {exc}")
        return
    if fm is None:
        report.error(where, "missing YAML frontmatter")
        return

    unexpected = set(fm) - ALLOWED_FRONTMATTER
    if unexpected:
        report.error(where, f"unexpected frontmatter key(s): {', '.join(sorted(unexpected))}")
    if fm.get("name") != name:
        report.error(where, f"name '{fm.get('name')}' must equal the folder name '{name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        report.error(where, "name must be kebab-case and at most 64 characters")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        report.error(where, "description is missing")
    else:
        desc = desc.strip()
        if len(desc) > 1024:
            report.error(where, f"description is {len(desc)} characters (max 1024)")
        elif len(desc) > DESCRIPTION_SOFT_LIMIT:
            report.warn(where, f"description is {len(desc)} characters (aim for at most {DESCRIPTION_SOFT_LIMIT})")
        if "<" in desc or ">" in desc:
            report.error(where, "description must not contain angle brackets")

    if fm.get("license") != "Apache-2.0":
        report.error(where, "license must be Apache-2.0")
    compat = fm.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        report.error(where, "compatibility must be a string of at most 500 characters")

    meta = fm.get("metadata")
    if not isinstance(meta, dict):
        report.error(where, "metadata block is missing")
    else:
        for key in REQUIRED_METADATA:
            if key not in meta:
                report.error(where, f"metadata.{key} is missing")
        for key, value in meta.items():
            if not isinstance(value, str):
                report.error(where, f"metadata.{key} must be a quoted string")
        if entry:
            if meta.get("domain") != entry["domain"]:
                report.error(where, f"metadata.domain must be '{entry['domain']}' (catalog.yaml)")
            if meta.get("levels") != entry["levels"]:
                report.error(where, f"metadata.levels must be '{entry['levels']}' (catalog.yaml)")
        if isinstance(meta.get("version"), str) and not SEMVER_RE.match(meta["version"]):
            report.error(where, "metadata.version must be SemVer, e.g. \"0.1.0\"")
        reviewed = meta.get("last-reviewed")
        if isinstance(reviewed, str):
            try:
                date.fromisoformat(reviewed)
            except ValueError:
                report.error(where, "metadata.last-reviewed must be an ISO date, e.g. \"2026-12-09\"")

    lines = text.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        report.error(where, f"SKILL.md has {lines} lines (max {MAX_SKILL_LINES}); move detail to references/")

    if SHARED_START not in text or SHARED_END not in text:
        report.error(where, "shared rules block is missing (run `python tools/pmskills.py sync`)")
    elif block not in text:
        report.error(where, "shared rules block is out of date (run `python tools/pmskills.py sync`)")

    shared = declared_shared_scripts(skill_md)
    for script in shared:
        source = root / "shared" / "scripts" / f"{script}.py"
        copy = skill_dir / "scripts" / f"{script}.py"
        if not source.is_file():
            report.error(where, f"metadata.shared-scripts names '{script}', which is not in shared/scripts/")
        elif not copy.is_file() or copy.read_text(encoding="utf-8") != source.read_text(encoding="utf-8"):
            report.error(rel(root, copy), "shared script copy is missing or out of date (run `python tools/pmskills.py sync`)")

    lint_links(root, skill_dir, body, report)
    lint_placeholders(root, skill_dir, report)
    lint_references(root, skill_dir, report)
    lint_evals(root, skill_dir, report)
    lint_scripts(root, skill_dir, report, shared=set(shared))


def lint_links(root: Path, skill_dir: Path, body: str, report: Report) -> None:
    where = rel(root, skill_dir / "SKILL.md")
    targets = set(re.findall(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", body))
    targets |= set(re.findall(r"`((?:references|assets|scripts)/[^`\s]+)`", body))
    for target in sorted(targets):
        if re.match(r"^[a-z]+:", target) or "<" in target or "*" in target:
            continue
        if not (skill_dir / target).exists():
            report.error(where, f"link or path '{target}' does not exist in the skill folder")


def lint_placeholders(root: Path, skill_dir: Path, report: Report) -> None:
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".yaml", ".yml", ".py", ".csv", ".json", ".txt", ".sh"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if "TODO(template)" in text or re.search(r"\{\{[a-z_]+\}\}", text):
            report.error(rel(root, path), "unfinished template placeholder (TODO(template) or {{...}})")


def lint_references(root: Path, skill_dir: Path, report: Report) -> None:
    for path in sorted((skill_dir / "references").glob("**/*.md")):
        text = path.read_text(encoding="utf-8")
        if text.count("\n") + 1 > REFERENCE_TOC_THRESHOLD and "## Contents" not in text:
            report.error(rel(root, path), f"over {REFERENCE_TOC_THRESHOLD} lines without a '## Contents' section")


def lint_evals(root: Path, skill_dir: Path, report: Report) -> None:
    evals_dir = skill_dir / "evals"
    cases = sorted(p for p in evals_dir.iterdir() if p.is_dir() and p.name not in RESERVED_CASE_NAMES) \
        if evals_dir.is_dir() else []
    if len(cases) < 3:
        report.warn(rel(root, evals_dir), f"{len(cases)} eval case(s); the definition of done asks for at least 3")
    for case in cases:
        where = rel(root, case)
        if not NAME_RE.match(case.name):
            report.error(where, "case name must be lowercase letters, digits and hyphens")
        prompt = case / "prompt.md"
        if not prompt.is_file():
            report.error(where, "prompt.md is missing")
        else:
            try:
                settings, task = split_frontmatter(prompt.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                report.error(where, f"prompt.md settings block is not valid YAML: {exc}")
                settings, task = {}, "x"
            if settings is None:
                report.error(where, "prompt.md must start with a settings block between --- lines")
            elif set(settings) - ALLOWED_PROMPT_SETTINGS:
                report.error(where, f"unknown prompt.md setting(s): {', '.join(sorted(set(settings) - ALLOWED_PROMPT_SETTINGS))}")
            if not task.strip():
                report.error(where, "prompt.md has no task text")
        case_yaml = case / "case.yaml"
        if not case_yaml.is_file():
            report.error(where, "case.yaml is missing")
            data = {}
        else:
            try:
                data = yaml.safe_load(case_yaml.read_text(encoding="utf-8")) or {}
            except yaml.YAMLError as exc:
                report.error(where, f"case.yaml is not valid YAML: {exc}")
                data = {}
            if not isinstance(data.get("schema_version"), str):
                report.error(where, "case.yaml schema_version must be a quoted string, e.g. \"1.1\"")
            if data.get("name") != case.name:
                report.error(where, "case.yaml name must equal the case folder name")
            if not data.get("expected_outcome"):
                report.error(where, "case.yaml expected_outcome is missing")
        graders = sorted((case / "graders").glob("*.md")) if (case / "graders").is_dir() else []
        if not graders:
            report.error(where, "at least one grader in graders/ is required")
        for grader in graders:
            try:
                gfm, gbody = split_frontmatter(grader.read_text(encoding="utf-8"))
            except yaml.YAMLError:
                gfm, gbody = None, ""
            if not gfm or "type" not in gfm:
                report.error(rel(root, grader), "grader needs a frontmatter block with a type")
            elif not gbody.strip():
                report.error(rel(root, grader), "grader has no statement")
        if (case / "files").is_dir():
            if not (case / "place-files.sh").is_file():
                report.error(where, "has files/ but no place-files.sh")
            scaffold = (data.get("context") or {}).get("scaffold_script") if isinstance(data, dict) else None
            if scaffold != "place-files.sh":
                report.error(where, "case.yaml must set context.scaffold_script: place-files.sh")


def lint_scripts(root: Path, skill_dir: Path, report: Report, shared: set[str] | None = None) -> None:
    scripts = sorted(p for p in (skill_dir / "scripts").glob("*.py"))
    if not scripts:
        return
    own = [p for p in scripts if p.stem not in (shared or set())]
    if own and not list((skill_dir / "scripts" / "tests").glob("test_*.py")):
        report.error(rel(root, skill_dir / "scripts"), "scripts need tests in scripts/tests/test_*.py")
    check_stdlib_only(root, scripts, report)


def check_stdlib_only(root: Path, scripts: list[Path], report: Report) -> None:
    local = {p.stem for p in scripts}
    stdlib = set(sys.stdlib_module_names)
    if not scripts:
        return
    for script in scripts:
        try:
            tree = ast.parse(script.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            report.error(rel(root, script), f"syntax error: {exc}")
            continue
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            for mod in names:
                top = mod.split(".")[0]
                if top not in stdlib and top not in local and top != "__future__":
                    report.error(rel(root, script), f"imports '{top}', which is not in the standard library")


def lint_privacy(root: Path, report: Report) -> None:
    paths = []
    if (root / "fixtures").is_dir():
        paths += [p for p in (root / "fixtures").rglob("*") if p.is_file()]
    for name in built_skills(root):
        for sub in ("evals", "assets", "references"):
            d = root / "skills" / name / sub
            if d.is_dir():
                paths += [p for p in d.rglob("*") if p.is_file()]
    for path in sorted(paths):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for email in sorted(set(EMAIL_RE.findall(text))):
            if not ALLOWED_EMAIL_DOMAINS.search(email):
                report.error(rel(root, path), f"email address '{email}' is not on an example domain")
        for match in PHONE_RE.finditer(text):
            report.warn(rel(root, path), f"possible phone number '{match.group(0)}'")


def cmd_lint(root: Path, strict: bool = False) -> Report:
    report = Report()
    catalog = load_catalog(root)
    lint_catalog(root, catalog, report)
    block = shared_block(root)
    skills_dir = root / "skills"
    if skills_dir.is_dir():
        for sub in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            if not (sub / "SKILL.md").is_file():
                report.error(rel(root, sub), "folder has no SKILL.md")
    for name in built_skills(root):
        lint_skill(root, name, catalog, block, report)
    shared_scripts = sorted((root / "shared" / "scripts").glob("*.py")) if (root / "shared" / "scripts").is_dir() else []
    if shared_scripts:
        check_stdlib_only(root, shared_scripts, report)
        if not list((root / "shared" / "scripts" / "tests").glob("test_*.py")):
            report.error("shared/scripts", "shared scripts need tests in shared/scripts/tests/test_*.py")
    if sync_skill_map(root, check=True):
        report.error(str(SKILL_MAP), "out of date (run `python tools/pmskills.py sync`)")
    if not cmd_marketplace(root, check=True):
        report.error(".claude-plugin/marketplace.json", "out of date (run `python tools/pmskills.py marketplace`)")
    lint_privacy(root, report)
    return report


# --------------------------------------------------------------------------- package

def cmd_package(root: Path, names: list[str], out: Path) -> list[Path]:
    names = names or built_skills(root)
    out.mkdir(parents=True, exist_ok=True)
    built = []
    for name in names:
        skill_dir = root / "skills" / name
        if not (skill_dir / "SKILL.md").is_file():
            raise SystemExit(f"skills/{name}/SKILL.md not found")
        target = out / f"{name}.skill"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(skill_dir.rglob("*")):
                if not path.is_file():
                    continue
                inner = path.relative_to(skill_dir)
                parts = inner.parts
                if parts[0] == "evals" or parts[:2] == ("scripts", "tests"):
                    continue
                if any(p in PACKAGE_EXCLUDE_DIRS for p in parts) or path.name in PACKAGE_EXCLUDE_FILES \
                        or path.suffix == ".pyc":
                    continue
                zf.write(path, Path(name) / inner)
        built.append(target)
        print(f"Packaged {rel(root, target)}")
    return built


# --------------------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="repository root (default: this repo)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="scaffold a skill from the template")
    p_new.add_argument("name")
    p_new.add_argument("--force", action="store_true", help="overwrite an existing skill folder")

    p_sync = sub.add_parser("sync", help="sync the shared rules block into every SKILL.md")
    p_sync.add_argument("--check", action="store_true", help="only report skills that are out of date")

    p_mkt = sub.add_parser("marketplace", help="generate .claude-plugin/marketplace.json")
    p_mkt.add_argument("--check", action="store_true", help="only check that it is up to date")

    p_lint = sub.add_parser("lint", help="run all checks")
    p_lint.add_argument("--strict", action="store_true", help="treat warnings as errors")

    p_pkg = sub.add_parser("package", help="build .skill files for the Claude apps")
    p_pkg.add_argument("names", nargs="*", help="skills to package (default: all built skills)")
    p_pkg.add_argument("--out", type=Path, default=None, help="output folder (default: dist/)")

    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.command == "new":
        cmd_new(root, args.name, args.force)
    elif args.command == "sync":
        stale = cmd_sync(root, check=args.check)
        if args.check and stale:
            print("Out of date: " + ", ".join(stale))
            return 1
    elif args.command == "marketplace":
        ok = cmd_marketplace(root, check=args.check)
        if args.check and not ok:
            print("marketplace.json is out of date")
            return 1
    elif args.command == "lint":
        report = cmd_lint(root, strict=args.strict)
        for line in report.errors:
            print(f"ERROR   {line}")
        for line in report.warnings:
            print(f"WARNING {line}")
        skills = len(built_skills(root))
        print(f"{skills} skill(s) checked: {len(report.errors)} error(s), {len(report.warnings)} warning(s).")
        if report.errors or (args.strict and report.warnings):
            return 1
    elif args.command == "package":
        cmd_package(root, args.names, args.out or root / "dist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
