from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_leave_application_draft_returns_editable_english_draft_without_saving():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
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
        "en": "Subject: School leave request",
        "bn": "বিষয়: বিদ্যালয়-এর ছুটির আবেদন",
        "bn-Latn": "Bishoy: Bidyaloy-er chutir abedon",
        "hi": "विषय: विद्यालय हेतु अवकाश आवेदन",
        "hi-Latn": "Vishay: Vidyalaya ke liye chhutti ka aavedan",
    }
    with TestClient(app) as client:
        for language, expected_subject in expected_subjects.items():
            response = client.post(
                "/api/v1/modules/mod_01/draft",
                json={
                    "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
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
    assert chr(10) + "Subject: School leave request" in draft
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
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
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
                "context": "school",
                "reason_category": "family",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "Family commitment",
                "start_date": "2026-12-28",
                "end_date": "2026-12-29",
                field: value,
            }
            response = client.post("/api/v1/modules/mod_01/draft", json=payload)
            assert response.status_code == 422, field



def test_leave_application_rejects_unicode_line_and_bidi_layout_controls():
    unsafe_values = (
        chr(0x2028) + "Injected line",
        "Injected" + chr(0x2029) + "paragraph",
        "Safe" + chr(0x202E) + "spoofed direction",
        chr(0x2066) + "isolated text" + chr(0x2069),
        "Name" + chr(0x200F) + "direction mark",
    )
    with TestClient(app) as client:
        for field in (
            "applicant_name",
            "recipient_name",
            "institution_name",
            "reason",
            "additional_details",
        ):
            for value in unsafe_values:
                payload = {
                    "applicant_name": "Asha Das",
                    "context": "school",
                    "reason_category": "family",
                    "recipient_name": "The Head Teacher",
                    "institution_name": "Example School",
                    "reason": "Family commitment",
                    "start_date": "2026-12-28",
                    "end_date": "2026-12-29",
                    field: value,
                }
                response = client.post(
                    "/api/v1/modules/mod_01/draft",
                    json=payload,
                )
                assert response.status_code == 422, (field, repr(value))


def test_leave_application_preserves_bengali_joiner_characters():
    applicant_name = "কি" + chr(0x200C) + "ভাবে"
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": applicant_name,
                "context": "school",
                "reason_category": "family",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
                "draft_language": "bn",
            },
        )
    assert response.status_code == 200
    assert applicant_name in response.json()["draft"]


def test_leave_application_returns_inclusive_day_count_and_context():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "office",
                "reason_category": "personal",
                "recipient_name": "The Manager",
                "institution_name": "Example Office",
                "start_date": "2026-12-28",
                "end_date": "2026-12-30",
                "draft_language": "en",
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["context"] == "office"
    assert payload["reason_category"] == "personal"
    assert payload["inclusive_days"] == 3
    assert payload["date_counting"] == "inclusive"
    assert "Office leave request" in payload["draft"]
    assert "Personal reasons" in payload["draft"]


def test_leave_application_rejects_unknown_context_and_reason_category():
    base = {
        "applicant_name": "Asha Das",
        "context": "school",
        "reason_category": "family",
        "recipient_name": "The Head Teacher",
        "institution_name": "Example School",
        "start_date": "2026-12-28",
        "end_date": "2026-12-29",
    }
    with TestClient(app) as client:
        for field, value in (("context", "hospital"), ("reason_category", "legal")):
            response = client.post(
                "/api/v1/modules/mod_01/draft",
                json={**base, field: value},
            )
            assert response.status_code == 422, field


def test_leave_application_accepts_blank_optional_reason_from_web_form():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "personal",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
            },
        )
    assert response.status_code == 200
    assert "Personal reasons." in response.json()["draft"]


def test_leave_application_rejects_too_short_nonblank_reason():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "personal",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "x",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
            },
        )
    assert response.status_code == 422


def test_leave_application_allows_short_optional_additional_details():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "personal",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "reason": "",
                "additional_details": "x",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
            },
        )
    assert response.status_code == 200
    assert "Additional details: x" in response.json()["draft"]


def test_leave_application_returns_one_inclusive_day_for_same_day_request():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das",
                "context": "school",
                "reason_category": "academic",
                "recipient_name": "The Head Teacher",
                "institution_name": "Example School",
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
            },
        )
    assert response.status_code == 200
    assert response.json()["inclusive_days"] == 1


def test_leave_application_normalizes_required_and_optional_text_to_unicode_nfc():
    decomposed_name = "Cafe" + chr(0x0301)
    decomposed_reason = "Cafe" + chr(0x0301) + " meeting"
    decomposed_details = "Re" + chr(0x0301) + "sum" + "e" + chr(0x0301) + " attached"
    normalized_name = "Café"
    normalized_reason = "Café meeting"
    normalized_details = "Résumé attached"
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": decomposed_name,
                "context": "office",
                "reason_category": "personal",
                "recipient_name": "The Manager",
                "institution_name": "Example Office",
                "reason": decomposed_reason,
                "start_date": "2026-12-28",
                "end_date": "2026-12-28",
                "additional_details": decomposed_details,
            },
        )

    assert response.status_code == 200
    draft = response.json()["draft"]
    assert normalized_name in draft
    assert normalized_reason in draft
    assert normalized_details in draft
    assert decomposed_name not in draft
    assert decomposed_reason not in draft
    assert decomposed_details not in draft


def test_leave_application_rejects_end_date_before_start_date():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_01/draft",
            json={
                "applicant_name": "Asha Das", "context": "school",
                "reason_category": "family", "recipient_name": "The Head Teacher",
                "institution_name": "Example School", "reason": "Family commitment",
                "start_date": "2026-12-29", "end_date": "2026-12-28",
            },
        )
    assert response.status_code == 422
