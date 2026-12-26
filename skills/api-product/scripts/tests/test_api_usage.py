"""Tests for api_usage.py. Run with: python -m pytest skills/api-product/scripts/tests"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import api_usage as au  # noqa: E402

USAGE = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "analytics" / "api-usage-2026-11.csv"


def test_resource():
    assert au.resource("GET /v1/visits") == "visits" and au.resource("PUT /v1/visits/{id}") == "visits"
    assert au.resource("GET /v2/technicians/{id}") == "technicians"


def test_reference_usage():
    r = au.analyze(list(csv.DictReader(open(USAGE))), 1.0, 1000)
    assert 0.3 < r["versions"]["v1"]["share"] < 0.4
    assert set(r["breaching"]) == {"POST /v1/visits", "PUT /v1/visits/{id}", "GET /v2/schedules/{date}"}
    assert all(c["v2_equivalent"] for c in r["v1_deprecation_candidates"])
    assert r["versions"]["v1"]["max_clients_on_an_endpoint"] == 61


def test_cli(capsys, tmp_path):
    assert au.main([str(USAGE), "--format", "json", "--p95-slo", "2000"]) == 0
    eps = {e["endpoint"]: e for e in json.loads(capsys.readouterr().out)["endpoints"]}
    assert eps["GET /v2/schedules/{date}"]["breaches"] == ["errors 1.8% > 1%"]      # latency fine at 2,000 ms; errors still breach
    bad = tmp_path / "b.csv"
    bad.write_text("endpoint\nx\n")
    assert au.main([str(bad)]) == 1
