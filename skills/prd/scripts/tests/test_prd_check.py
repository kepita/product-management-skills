"""Tests for prd_check.py. Run with: python -m pytest skills/prd/scripts/tests"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prd_check as pc  # noqa: E402

FIXTURE = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "confluence" / "prd-guided-intake.md"

WEAK = """# PRD: Photo upload

## Problem
Customers can't send photos.

## Goals
Better information.

## Success metrics
| Metric | Baseline | Target |
|---|---|---|
| Photos attached | | more |
| Second visits | 7% | −30% |

## Requirements
| ID | Requirement | Priority |
|---|---|---|
| R1 | Upload photos | Must |
| R1 | Show photos | |
| | Compress photos | Should |

## Open questions
| Question | Owner |
|---|---|
| Retention? | [TBD] |
"""


def test_reference_prd_is_complete():
    rep = pc.check(FIXTURE.read_text())
    assert rep["missing_sections"] == [] and rep["issues"] == []
    assert rep["tbd"] == 1


def test_weak_prd_issues():
    rep = pc.check(WEAK)
    assert set(rep["missing_sections"]) == {"non-goals", "users", "non-functional", "rollout",
                                            "risks or dependencies"}
    text = "\n".join(rep["issues"])
    assert "'Photos attached': no baseline" in text and "'Photos attached': no numeric target" in text
    assert "'Second visits'" not in text
    assert "duplicate requirement IDs: R1" in text and "requirement R1: no priority" in text
    assert "no ID" in text
    assert "open question 'Retention?': no owner" in text
    assert rep["artifact_header"] is False


def test_formats():
    pitch = "## Problem\nx\n## Appetite\n6 weeks\n## Solution\ny\n## Rabbit holes\nz\n## No-gos\nw\n"
    assert pc.check(pitch, "pitch")["missing_sections"] == []
    prfaq = "## Press release\nx\n## FAQ\ny\n"
    assert pc.check(prfaq, "prfaq")["missing_sections"] == []
    assert pc.check(prfaq, "prd")["missing_sections"]


def test_header_and_cli(tmp_path, capsys):
    doc = tmp_path / "prd.md"
    doc.write_text("---\nartifact: prd\nstatus: draft\nupdated: 2026-12-23\n---\n" + WEAK)
    assert pc.main([str(doc)]) == 0
    assert "Artifact header lacks: owner" in capsys.readouterr().out
    assert pc.main([str(doc), "--strict"]) == 1
    capsys.readouterr()
    assert pc.main([str(doc), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["header_missing_fields"] == ["owner"]
    assert pc.main([str(tmp_path / "missing.md")]) == 2


def test_one_pager_length():
    head = "---\nstatus: draft\n---\n## Problem\n"
    long = head + "word " * 501
    assert any(i.startswith("length: 502 words") for i in pc.check(long, "one-pager")["issues"])   # 501 and the heading
    assert not any("length" in i for i in pc.check(long, "prd")["issues"])
    ok = head + "word " * 400 + "| a | b |\n|---|---|\n\n## Appendix\n" + "word " * 400
    assert pc.check(ok, "one-pager")["words"] == 403
    assert not any("length" in i for i in pc.check(ok, "one-pager")["issues"])
