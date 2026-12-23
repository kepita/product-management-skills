"""Tests for dd_checks.py. Run with: python -m pytest skills/product-due-diligence/scripts/tests"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dd_checks as dd  # noqa: E402

ROOM = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "due-diligence" / "partslink"


def test_classify():
    assert dd.classify("MIT")[0] == "low" and dd.classify("Apache-2.0")[0] == "low"
    assert dd.classify("LGPL-2.1")[0] == "medium" and dd.classify("MPL-2.0")[0] == "medium"
    assert dd.classify("UNKNOWN")[0] == "medium" and dd.classify("")[0] == "medium"
    risk, note = dd.classify("AGPL-3.0", "server (modified fork; network-facing)")
    assert risk == "high" and "network copyleft" in note and "modified" in note
    assert dd.classify("GPL-3.0")[0] == "high"


def test_reference_licences():
    r = dd.licences(list(csv.DictReader(open(ROOM / "dependencies.csv"))))
    assert r["counts"] == {"high": 2, "medium": 2, "low": 8}
    assert r["items"][0]["risk"] == "high"


def test_reference_concentration():
    rows = list(csv.DictReader(open(ROOM / "customers.csv")))
    r = dd.concentration(rows, "arr_eur", end_col="contract_end", as_of=date(2026, 12, 23), months=6)
    assert r["total"] == 1_100_000 and r["customers"] == 38
    assert r["top1"] == pytest.approx(0.41, abs=0.001) and r["top5"] > 0.5
    assert any("41%" in f for f in r["flags"])
    assert r["renewing_share"] > 0.41


def test_cli_and_errors(tmp_path, capsys):
    assert dd.main(["licences", str(ROOM / "dependencies.csv"), "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["packages"] == 12
    bad = tmp_path / "c.csv"
    bad.write_text("customer,arr,contract_end\nA,10,2027-02-30\n")
    assert dd.main(["concentration", str(bad), "--value", "arr", "--end-column", "contract_end", "--as-of", "2026-12-23"]) == 1
    assert dd.main(["concentration", str(bad), "--value", "missing"]) == 1
