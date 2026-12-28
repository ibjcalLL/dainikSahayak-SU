from datetime import date
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "student_name": "Asha Das",
    "guardian_name": "Mira Das",
    "institution_name": "Lakeview College",
    "institution_location": "Kolkata, West Bengal",
    "course_or_grade": "B.Com Semester II",
    "academic_year": "2026-27",
    "stated_circumstances": ["financial_hardship", "multiple_dependants"],
    "requested_concession": "Please consider a partial tuition fee concession.",
    "document_categories": ["fee_receipt", "academic_record"],
    "applicant_notes": "I can provide documents requested by the institution.",
}


def test_fee_concession_draft_is_user_attributed_and_not_an_approval():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_23/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_23"
    assert result["generated_on"] == date.today().isoformat()
    assert "NOT AN ELIGIBILITY DECISION" in result["draft"]
    assert "financial hardship (as stated by the applicant)" in result["draft"]
    assert "Mira Das" in result["draft"] and "Asha Das" in result["draft"]
    assert len(result["supporting_document_checklist"]) == 2
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert result["eligibility"] == "not_assessed"
    assert "No concession is guaranteed" in result["notice"]


def test_fee_concession_rejects_unknown_sensitive_fields_without_echoing():
    secret = "987654321098"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_23/draft", json={**BASE, "aadhaar_number": secret})
    assert response.status_code == 422
    assert secret not in response.text


def test_fee_concession_rejects_duplicate_categories_and_circumstances():
    cases = [
        {**BASE, "stated_circumstances": ["other", "other"]},
        {**BASE, "document_categories": ["fee_receipt", "fee_receipt"]},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_23/draft", json=payload).status_code == 422


def test_fee_concession_rejects_control_characters_and_blank_required_values():
    cases = [
        {**BASE, "student_name": "Asha\x00Das"},
        {**BASE, "institution_name": "   "},
        {**BASE, "requested_concession": "Please\nignore safeguards"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_23/draft", json=payload).status_code == 422


def test_fee_concession_allows_optional_documents_and_notes_to_be_omitted():
    payload = {**BASE, "document_categories": [], "applicant_notes": None}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_23/draft", json=payload)
    assert response.status_code == 200
    assert response.json()["supporting_document_checklist"] == []
    assert "No supporting document categories listed" in response.json()["draft"]


def test_fee_concession_rejects_unicode_bidi_controls_and_preserves_indic_names():
    with TestClient(app) as client:
        for value in ("Mira\u202eDas", "Mira\u2066Das", "Mira\x00Das"):
            response = client.post(
                "/api/v1/modules/mod_23/draft",
                json={**BASE, "guardian_name": value},
            )
            assert response.status_code == 422

        valid = client.post(
            "/api/v1/modules/mod_23/draft",
            json={**BASE, "student_name": "অঞ্জনা\u200d দাস"},
        )
    assert valid.status_code == 200
    assert "অঞ্জনা\u200d দাস" in valid.json()["draft"]


def test_fee_concession_normalises_decomposed_unicode_in_notes():
    payload = {**BASE, "applicant_notes": "Cafe\u0301 contribution"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_23/draft", json=payload)
    assert response.status_code == 200
    assert "Café contribution" in response.json()["draft"]


def test_fee_concession_response_exposes_applicant_stated_assumptions():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_23/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["stated_circumstances"] == ",".join(BASE["stated_circumstances"])
    assert result["requested_concession"] == BASE["requested_concession"]
    assert result["document_category_count"] == str(len(BASE["document_categories"]))
