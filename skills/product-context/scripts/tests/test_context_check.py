"""Tests for context_check.py. Run with: python -m pytest skills/product-context/scripts/tests"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import context_check as cc  # noqa: E402

FIXTURE = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "product-context.md"
TODAY = date(2026, 12, 9)

PARTIAL = """---
artifact: product-context
updated: 2026-08-20
---

# Product context

## 1. Product
- **What:** invoicing for freelancers.

## 3. Strategy and goals
- **Q3 2026 OKRs:** grow paid conversion.
- **H1 2026 goal:** launch mobile.
- **Q1 2027:** expand to Germany.

## 4. Metrics
| Metric | Definition | Current value | Source, date |
|---|---|---|---|
| Paid conversion | paid / signups | 4.1% | Mixpanel, Jul 2026 |
| Churn | monthly logo churn | 2.0% | Finance, 30 Nov 2026 |
| NPS | survey | 41 | survey |
| ARR | annual recurring revenue | [TBD] | [TBD] |

## 5. Team and roles
[TBD]

## 7. Tools and sources
- Jira project INV. api_token: ATATT3xFfGF0abcdefghijklmnopqrstuvwxyz0123
"""


def test_reference_fixture_is_complete():
    report = cc.check(FIXTURE.read_text(), TODAY)
    assert all(info["status"] == "ok" for info in report["sections"].values())
    assert report["tbd_total"] == 0
    assert report["metrics_stale_or_undated"] == []
    assert report["goal_periods_ended"] == []
    assert report["possible_secrets"] == []


def test_sections_missing_empty_and_tbd():
    s = cc.check(PARTIAL, TODAY)["sections"]
    assert s["product"]["status"] == "ok"
    assert s["customers"]["status"] == "missing"
    assert s["team"]["status"] == "empty"
    assert s["metrics"]["status"] == "has TBDs" and s["metrics"]["tbd"] == 2
    assert s["glossary"]["status"] == "missing" and s["change-log"]["status"] == "missing"


def test_stale_undated_metrics_and_ended_goals():
    report = cc.check(PARTIAL, TODAY)
    stale = {m["metric"]: m for m in report["metrics_stale_or_undated"]}
    assert stale["Paid conversion"]["as_of"] == "2026-07-31"
    assert stale["NPS"]["as_of"] is None
    assert "Churn" not in stale and "ARR" not in stale
    assert report["goal_periods_ended"] == ["H1 2026 ended on 2026-06-30", "Q3 2026 ended on 2026-09-30"]
    assert report["updated"] == "2026-08-20" and report["updated_age_days"] == 111


def test_secret_detection():
    report = cc.check(PARTIAL, TODAY)
    assert report["possible_secrets"]
    assert all("…" in s and len(s) <= 13 for s in report["possible_secrets"])  # never echoes the whole secret


def test_date_parsing():
    assert cc.dates_in("as of 2026-11-30") == [date(2026, 11, 30)]
    assert cc.dates_in("30 Nov 2026") == [date(2026, 11, 30)]
    assert cc.dates_in("Looker, November 2026") == [date(2026, 11, 30)]
    assert cc.dates_in("Q2 2027") == [date(2027, 6, 30)]


def test_cli(tmp_path, capsys):
    path = tmp_path / "product-context.md"
    path.write_text(PARTIAL)
    assert cc.main([str(path), "--today", "2026-12-09"]) == 0
    out = capsys.readouterr().out
    assert "Remove now" in out and "Q3 2026 ended" in out
    assert cc.main([str(path), "--today", "2026-12-09", "--format", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["tbd_total"] == 3
    assert cc.main([str(tmp_path / "missing.md")]) == 1
