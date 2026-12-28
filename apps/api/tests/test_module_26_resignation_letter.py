from datetime import date

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "employee_name": "Arun Sen",
    "recipient_name": "The HR Manager",
    "organisation": "Eastern Services",
    "job_title": "Operations Associate",
    "notice_date": "2026-12-28",
    "proposed_last_working_day": "2027-01-27",
    "notice_period_days": 30,
    "reason": None,
    "handover_notes": "I will prepare a transition note for ongoing work.",
}


def test_resignation_draft_uses_user_reported_notice_and_never_claims_acceptance():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_26/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_26"
    assert result["generated_on"] == date.today().isoformat()
    assert result["notice_period_days_user_reported"] == 30
    assert result["employer_acceptance"] == "not_verified"
    assert result["notice_obligation"] == "not_assessed"
    assert result["submission"] == "not_submitted"
    assert "\n" in result["draft"]
    assert "\\n" not in result["draft"]
    assert "not been checked against any contract or policy" in result["draft"]


def test_resignation_draft_keeps_optional_reason_out_when_not_supplied():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_26/draft", json=BASE).json()
    assert "Reason stated by me:" not in result["draft"]
    assert "I will prepare a transition note" in result["draft"]


def test_resignation_rejects_reversed_and_excessive_dates_and_invalid_notice():
    cases = [
        {**BASE, "notice_date": "2027-01-28", "proposed_last_working_day": "2027-01-27"},
        {**BASE, "notice_date": "2026-01-01", "proposed_last_working_day": "2027-01-03"},
        {**BASE, "notice_period_days": 366},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_26/draft", json=payload).status_code == 422


def test_resignation_rejects_unknown_fields_and_invisible_format_controls():
    with TestClient(app) as client:
        unknown = client.post(
            "/api/v1/modules/mod_26/draft",
            json={**BASE, "employer_acceptance": "approved"},
        )
        control = client.post(
            "/api/v1/modules/mod_26/draft",
            json={**BASE, "employee_name": "Arun\u202eSen"},
        )
    assert unknown.status_code == 422
    assert control.status_code == 422


def test_resignation_preserves_indic_joiners_and_rejects_bidi_controls():
    with TestClient(app) as client:
        valid = client.post(
            "/api/v1/modules/mod_26/draft",
            json={**BASE, "employee_name": "কর্মী\u200dপরীক্ষা"},
        )
        invalid = client.post(
            "/api/v1/modules/mod_26/draft",
            json={**BASE, "employee_name": "Arun\u202eSen"},
        )
    assert valid.status_code == 200
    assert "কর্মী\u200dপরীক্ষা" in valid.json()["draft"]
    assert invalid.status_code == 422


def test_module_exposes_reviewable_assumption_metadata():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_26/draft", json=BASE).json()
    assert result["module_code"] == "mod_26"
    assert result["notice_date_user_reported"] == BASE["notice_date"]
    assert result["handover_notes_provided"] == "true"
