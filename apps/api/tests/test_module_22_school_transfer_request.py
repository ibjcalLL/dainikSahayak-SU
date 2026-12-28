from datetime import date, timedelta

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "student_name": "Asha Das",
    "guardian_name": "Mira Das",
    "current_school_name": "Lakeview School",
    "school_location": "Kolkata, West Bengal",
    "class_or_grade": "Class VIII",
    "academic_year": "2026-27",
    "transfer_reason": "relocation",
    "purpose": "school_admission",
    "last_attendance_date": "2026-12-10",
    "destination_school": "New Town School",
    "document_categories": ["student_identity", "school_record", "fee_receipt"],
}


def test_transfer_request_draft_is_bounded_and_disclaims_issuance():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_22/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_22"
    assert result["module_name"] == "School Transfer Certificate (TC) Request"
    assert "NOT A TRANSFER CERTIFICATE" in result["draft"]
    assert "Asha Das" in result["draft"]
    assert "\n" in result["draft"]
    assert "Lakeview School" in result["draft"]
    assert "Student identity record" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not verified" in result["source_status"]
    assert "No student identity" in result["notice"] and "is verified" in result["notice"]


def test_future_attendance_date_is_rejected():
    future = (date.today() + timedelta(days=1)).isoformat()
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_22/draft", json={**BASE, "last_attendance_date": future})
    assert response.status_code == 422


def test_duplicate_or_unsupported_document_categories_are_rejected():
    cases = [
        {**BASE, "document_categories": ["other", "other"]},
        {**BASE, "document_categories": ["identity_verified"]},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_22/draft", json=payload).status_code == 422


def test_unknown_sensitive_fields_are_rejected_without_echoing_value():
    secret = "987654321098"
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_22/draft",
            json={**BASE, "aadhaar_number": secret},
        )
    assert response.status_code == 422
    assert secret not in response.text


def test_blank_fields_and_invalid_enums_are_rejected():
    cases = [
        {**BASE, "student_name": "   "},
        {**BASE, "guardian_name": ""},
        {**BASE, "transfer_reason": "guaranteed_approval"},
        {**BASE, "purpose": "visa"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_22/draft", json=payload).status_code == 422


def test_optional_fields_and_documents_can_be_omitted():
    payload = {**BASE, "last_attendance_date": None, "destination_school": " ", "document_categories": []}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_22/draft", json=payload)
    assert response.status_code == 200
    assert "Not provided" in response.json()["draft"]
    assert "Not specified" in response.json()["draft"]
    assert "No supporting document categories listed" in response.json()["draft"]


def test_control_characters_are_rejected_from_draft_fields():
    cases = [
        {**BASE, "current_school_name": "Lakeview School\nUnauthorised instruction"},
        {**BASE, "student_name": "Asha\x00Das"},
        {**BASE, "destination_school": "New Town\x00School"},
        {**BASE, "guardian_name": "Mira\nDas"},
        {**BASE, "class_or_grade": "Class VIII\x7f"},
        {**BASE, "academic_year": "2026\x00-27"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_22/draft", json=payload)
            assert response.status_code == 422
            assert "input" not in response.json()["detail"][0]


def test_generation_date_is_reported():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_22/draft", json=BASE)
    assert response.status_code == 200
    assert response.json()["generated_on"] == date.today().isoformat()


def test_transfer_request_rejects_bidi_controls_and_preserves_indic_joiners():
    unsafe = ("Mira\u202eDas", "Mira\u2066Das", "Mira\x00Das")
    with TestClient(app) as client:
        for value in unsafe:
            response = client.post(
                "/api/v1/modules/mod_22/draft",
                json={**BASE, "guardian_name": value},
            )
            assert response.status_code == 422

        valid = client.post(
            "/api/v1/modules/mod_22/draft",
            json={**BASE, "student_name": "অঞ্জনা\u200d দাস"},
        )
    assert valid.status_code == 200
    assert "অঞ্জনা\u200d দাস" in valid.json()["draft"]


def test_school_transfer_response_exposes_declared_request_context():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_22/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["transfer_reason"] == BASE["transfer_reason"]
    assert result["purpose"] == BASE["purpose"]
    assert result["last_attendance_date"] == BASE["last_attendance_date"]
    assert result["destination_school"] == BASE["destination_school"]
    assert result["document_category_count"] == str(len(BASE["document_categories"]))
