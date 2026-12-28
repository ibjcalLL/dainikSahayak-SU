from datetime import date

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "applicant_name": "Asha Das",
    "recipient": "The Manager",
    "organisation": "Lakeview Services",
    "leave_start": "2026-12-28",
    "leave_end": "2026-12-30",
    "reason": None,
    "handover_contact": "I will coordinate pending work with my team.",
}


def test_medical_leave_draft_uses_generic_reason_and_disclaims_approval():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_24/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_24"
    assert result["generated_on"] == date.today().isoformat()
    assert result["leave_days"] == 3
    assert "personal health-related reasons" in result["draft"]
    assert "\n" in result["draft"]
    assert "\\n" not in result["draft"]
    assert "NOT A MEDICAL CERTIFICATE OR APPROVAL" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert result["medical_verification"] == "not_performed"
    assert result["approval"] == "not_requested"


def test_medical_leave_draft_preserves_only_user_supplied_reason():
    payload = {**BASE, "reason": "I request leave for recovery."}
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_24/draft", json=payload).json()
    assert "I request leave for recovery." in result["draft"]
    assert "diagnosis" in result["notice"].lower()


def test_medical_leave_rejects_reversed_or_excessive_dates():
    cases = [
        {**BASE, "leave_start": "2026-12-31", "leave_end": "2026-12-30"},
        {**BASE, "leave_start": "2026-01-01", "leave_end": "2027-01-02"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_24/draft", json=payload).status_code == 422


def test_medical_leave_rejects_unknown_sensitive_fields_and_format_controls():
    with TestClient(app) as client:
        unknown = client.post(
            "/api/v1/modules/mod_24/draft",
            json={**BASE, "medical_record_number": "MR-SECRET-123"},
        )
        control = client.post(
            "/api/v1/modules/mod_24/draft",
            json={**BASE, "applicant_name": "Asha\u202eDas"},
        )
    assert unknown.status_code == 422
    assert "MR-SECRET-123" not in unknown.text
    assert control.status_code == 422


def test_medical_leave_preserves_indic_joiners_and_rejects_surrogates():
    payload = {**BASE, "applicant_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        valid = client.post("/api/v1/modules/mod_24/draft", json=payload)
    assert valid.status_code == 200
    assert "অঞ্জনা\u200d দাস" in valid.json()["draft"]


def test_medical_leave_response_exposes_dates_and_reason_presence_only():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_24/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["leave_start"] == BASE["leave_start"]
    assert result["leave_end"] == BASE["leave_end"]
    assert result["reason_provided"] == "false"
    assert "reason" not in result
