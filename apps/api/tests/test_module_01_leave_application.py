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


def test_leave_application_supports_all_five_approved_language_codes():
    expected_subjects = {
        "en": "Subject: Request for leave",
        "bn": "বিষয়: ছুটির আবেদন",
        "bn-Latn": "Bishoy: Chutir abedon",
        "hi": "विषय: अवकाश हेतु आवेदन",
        "hi-Latn": "Vishay: Chhutti ke liye aavedan",
    }
    with TestClient(app) as client:
        for language, expected_subject in expected_subjects.items():
            response = client.post(
                "/api/v1/modules/mod_01/draft",
                json={
                    "applicant_name": "Asha Das",
                    "recipient_name": "The Head Teacher",
                    "institution_name": "Example School",
                    "reason": "Family commitment",
                    "start_date": "2026-12-28",
                    "end_date": "2026-12-28",
                    "draft_language": language,
                },
            )
            assert response.status_code == 200
            payload = response.json()
            assert payload["draft_language"] == language
            assert expected_subject in payload["draft"]
            assert payload["persistence"] == "not_saved"


def test_leave_application_rejects_unapproved_language_code():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
                "draft_language": "fr",
            },
        )

    assert response.status_code == 422




def test_leave_application_draft_uses_real_line_breaks_and_optional_details():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
                "additional_details": "Please contact my guardian",
            },
        )

    assert response.status_code == 200
    draft = response.json()["draft"]
    assert chr(92) + "n" not in draft
    assert chr(10) + "Subject: Request for leave" in draft
    assert "To," + chr(10) + "The Head Teacher" + chr(10) + "Example School" in draft
    assert "Additional details: Please contact my guardian" in draft


def test_leave_application_rejects_control_characters_in_user_text():
    unsafe_fields = {
        "applicant_name": "Asha" + chr(10) + "Das",
        "recipient_name": "Head" + chr(0) + "Teacher",
        "institution_name": "Example" + chr(9) + "School",
        "reason": "Family" + chr(10) + "commitment",
        "additional_details": "Call" + chr(0) + "guardian",
    }
    with TestClient(app) as client:
        for field, value in unsafe_fields.items():
            payload = {
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
                field: value,
            }
            response = client.post("/api/v1/modules/mod_01/draft", json=payload)
            assert response.status_code == 422, field


def test_leave_application_rejects_whitespace_only_required_text():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "   ",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
            },
        )

    assert response.status_code == 422


def test_leave_application_validation_error_does_not_echo_submitted_personal_text():
    sensitive_text = "Private Applicant" + chr(10) + "Injected line"
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": sensitive_text,
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
            },
        )

    assert response.status_code == 422
    assert "Private Applicant" not in response.text
    assert "Injected line" not in response.text



def test_leave_application_rejects_c1_unicode_controls_in_required_and_optional_fields():
    with TestClient(app) as client:
        for field, value in (
            ("applicant_name", "Asha" + chr(0x85) + "Das"),
            ("recipient_name", "Head" + chr(0x9f) + "Teacher"),
            ("institution_name", "Example" + chr(0x85) + "School"),
            ("reason", "Family" + chr(0x9f) + "commitment"),
            ("additional_details", "Contact" + chr(0x9f) + "guardian"),
        ):
            payload = {
                "applicant_name": "Asha Das",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
                field: value,
            }
            response = client.post("/api/v1/modules/mod_01/draft", json=payload)
            assert response.status_code == 422, field
