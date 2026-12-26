from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_leave_application_draft_returns_editable_english_draft_without_saving():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "I have a family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_01"
    assert payload["draft_language"] == "en"
    assert "Asha Das" in payload["draft"]
    assert "2026-12-28 to 2026-12-29" in payload["draft"]
    assert payload["persistence"] == "not_saved"


def test_leave_application_rejects_end_date_before_start_date():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-30",
                "end_date": "2026-12-29",
            },
        )

    assert response.status_code == 422
