"""Tests for market_sizing.py. Run with: python -m pytest skills/market-analysis/scripts/tests"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import market_sizing as ms  # noqa: E402

HEADER = "segment,customers,units_per_customer,price_per_unit_per_year,serviceable_share,obtainable_share,source\n"


def rows(text):
    import csv
    return list(csv.DictReader((HEADER + text).splitlines()))


def test_single_values_and_formulas():
    res = ms.size(rows("Mid,100,10,1000,0.5,0.1,register\n"))
    base = res["segments"][0]["base"]
    assert (base["units"], base["tam"], base["sam"], base["som"]) == (1000, 1_000_000, 500_000, 50_000)
    assert res["segments"][0]["low"] == base == res["segments"][0]["high"]


def test_ranges_and_totals():
    res = ms.size(rows("A,100|200|300,10,1000,0.5,0.1,x\nB,50,2,500,1,0.2|0.3|0.4,y\n"))
    t = res["totals"]
    assert t["low"]["tam"] == 100 * 10 * 1000 + 50 * 2 * 500
    assert t["base"]["tam"] == 200 * 10 * 1000 + 50 * 2 * 500
    assert t["high"]["som"] == pytest.approx(300 * 10 * 1000 * 0.5 * 0.1 + 50 * 2 * 500 * 1 * 0.4)


def test_validation():
    with pytest.raises(ms.InputError):
        ms.size(rows("A,100,10,1000,1.5,0.1,x\n"))        # share above 1
    with pytest.raises(ms.InputError):
        ms.size(rows("A,300|200|100,10,1000,0.5,0.1,x\n"))  # unordered range
    with pytest.raises(ms.InputError):
        ms.size(rows("A,,10,1000,0.5,0.1,x\n"))           # empty
    with pytest.raises(ms.InputError):
        ms.size(rows("A,1|2,10,1000,0.5,0.1,x\n"))        # two values


def test_missing_sources_listed():
    res = ms.size(rows("A,1,1,1,1,1,\nB,1,1,1,1,1,src\n"))
    assert res["missing_sources"] == ["A"]


def test_cli_with_top_down(tmp_path, capsys):
    path = tmp_path / "segments.csv"
    path.write_text(HEADER + "Mid NL,1150,48,2510,0.46,0.05,market brief 2026\nEnt NL,140,260,2510,0.78,0.05,market brief 2026\n")
    assert ms.main([str(path), "--top-down-total", "1100000000", "--top-down-share", "0.22"]) == 0
    out = capsys.readouterr().out
    assert "Top-down cross-check: EUR 242.0M" in out and "| TAM |" in out
    assert ms.main([str(path), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["totals"]["base"]["units"] == 1150 * 48 + 140 * 260
    empty = tmp_path / "empty.csv"
    empty.write_text(HEADER)
    assert ms.main([str(empty)]) == 1
