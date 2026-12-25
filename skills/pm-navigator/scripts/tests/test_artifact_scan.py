"""Tests for artifact_scan.py. Run with: python -m pytest skills/pm-navigator/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import artifact_scan as sc  # noqa: E402

WS = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "workspace"
AS_OF = date(2026, 12, 23)


def test_reference_workspace():
    r = sc.scan(WS, AS_OF)
    assert r["product_context"] is True
    inits = r["initiatives"]
    assert set(inits) == {"smart-rescheduling", "guided-intake", "parts-aware-scheduling", "offline-mode"}
    assert inits["smart-rescheduling"]["furthest_stage"] == "definition" and inits["smart-rescheduling"]["skipped_stages"] == []
    assert inits["smart-rescheduling"]["checks"] == []             # approved and old is fine
    parts = inits["parts-aware-scheduling"]
    assert parts["skipped_stages"] == ["strategy"]
    assert any("planned but has no findings" in c for c in parts["checks"])
    off = inits["offline-mode"]
    assert off["furthest_stage"] == "measure" and "launch" in off["skipped_stages"]
    assert any("upstream 'tracking-plan.md' not found" in c for c in off["checks"])
    gi = inits["guided-intake"]
    assert any("synthesis.md: still 'draft'" in c for c in gi["checks"])


def test_headerless_and_unassigned(tmp_path):
    (tmp_path / "prd.md").write_text("# A PRD without a header\n")
    (tmp_path / "notes.md").write_text("---\nartifact: meeting-notes\n---\n")
    (tmp_path / ".hidden").mkdir()
    (tmp_path / ".hidden" / "prd.md").write_text("# ignored\n")
    r = sc.scan(tmp_path, AS_OF)
    assert r["product_context"] is False
    un = r["initiatives"]["(unassigned)"]
    assert [a["path"] for a in un["artifacts"]] == ["prd.md"]
    assert any("no artifact header" in c for c in un["checks"])


def test_draft_foundation_flagged_when_later_stages_exist(tmp_path):
    d = tmp_path / "initiatives" / "x"
    d.mkdir(parents=True)
    (d / "prd.md").write_text("---\nartifact: prd\nstatus: draft\nupdated: 2026-12-01\n---\n")
    (d / "post-launch-review.md").write_text("---\nartifact: post-launch-review\nstatus: draft\nupdated: 2026-12-20\n---\n")
    r = sc.scan(tmp_path, AS_OF)["initiatives"]["x"]
    assert any("prd.md: still 'draft', but later stages build on it" in c for c in r["checks"])
    assert r["skipped_stages"] == ["strategy", "discovery", "launch"]


def test_cli(capsys, tmp_path):
    assert sc.main([str(WS), "--as-of", "2026-12-23", "--initiative", "offline-mode", "--format", "json"]) == 0
    assert list(json.loads(capsys.readouterr().out)["initiatives"]) == ["offline-mode"]
    assert sc.main([str(tmp_path / "missing")]) == 1
