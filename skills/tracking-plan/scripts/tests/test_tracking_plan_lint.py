"""Tests for tracking_plan_lint.py. Run with: python -m pytest skills/tracking-plan/scripts/tests"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tracking_plan_lint as tl  # noqa: E402

FIX = Path(__file__).resolve().parents[4] / "fixtures" / "reference-company" / "analytics" / "tracking-plan-current.csv"


def test_reference_plan_problems(capsys):
    assert tl.main([str(FIX), "--require", "customer_company_id"]) == 1
    out = capsys.readouterr().out
    assert "RescheduleLinkClicked" in out and "'reschedule_link_clicked'" in out
    assert "'customer_email' looks like personal data" in out and "'contact_phone' looks like personal data" in out
    assert "'reschedule_confirmed' is defined 2 times" in out
    assert "SyncConflict" in out and "planned, not tracked yet" in out


def test_clean_plan_passes(tmp_path, capsys):
    path = tmp_path / "plan.csv"
    path.write_text("event,trigger,properties,owner,metric,status\n"
                    "intake_question_answered,Customer answers a question,question_id; customer_company_id,Portal,Intake completion,live\n"
                    "intake_photo_added,Customer adds a photo,photo_count; customer_company_id,Portal,Photo rate,live\n")
    assert tl.main([str(path), "--require", "customer_company_id", "--strict"]) == 0
    assert "0 error(s), 0 warning(s)" in capsys.readouterr().out


def test_pii_detection_and_missing_fields():
    errors, warnings, _ = tl.lint([
        {"event": "contact_updated", "trigger": "", "properties": "first_name; ip_address; visit_id", "owner": "", "metric": "x", "status": "live"}])
    text = "\n".join(errors)
    assert "'first_name'" in text and "'ip_address'" in text and "'visit_id'" not in text
    assert "trigger is missing" in text and "owner is missing" in text


def test_unreadable(tmp_path):
    assert tl.main([str(tmp_path / "nope.csv")]) == 2
