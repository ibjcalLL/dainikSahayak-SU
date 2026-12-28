import pytest
from datetime import date
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "applicant_name": "Mira Das",
    "student_name": "Asha Das",
    "institution_name": "Lakeview College",
    "institution_location": "Kolkata, West Bengal",
    "course_or_grade": "B.Com Semester II",
    "academic_year": "2026-27",
    "scholarship_or_scheme_name": "State scholarship selected by applicant",
    "state_or_union_territory": "West Bengal",
    "district": "Kolkata",
    "income_sources": ["salary", "agriculture"],
    "annual_household_income_band": "100000_to_200000",
    "document_categories": ["student_identity", "academic_record", "income_evidence"],
    "applicant_notes": "Please advise the current process.",
}


def test_income_scholarship_prepare_is_user_attributed_and_not_an_approval():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_36/prepare", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_36"
    assert result["generated_on"] == date.today().isoformat()
    assert "NOT AN INCOME CERTIFICATE OR SCHOLARSHIP APPROVAL" in result["draft"]
    assert "user-reported" in result["draft"].casefold()
    assert result["provenance"]["income_band"] == "user_reported_not_calculated"
    assert result["provenance"]["scheme_status"] == "not_live_verified"
    assert result["income_certification"] == "not_available"
    assert result["scholarship_eligibility"] == "not_assessed"
    assert result["submission"] == "not_submitted"
    assert len(result["checklist"]) >= 5
    assert len(result["supporting_document_checklist"]) == 3
    assert "does not calculate or certify income" in result["notice"]


def test_income_scholarship_rejects_unknown_sensitive_fields_without_echoing():
    secret = "123456789012"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "aadhaar_number": secret})
    assert response.status_code == 422
    assert secret not in response.text


def test_income_scholarship_rejects_duplicate_and_invalid_selections():
    with TestClient(app) as client:
        duplicate = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "income_sources": ["salary", "salary"]})
        invalid = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "document_categories": ["unknown"]})
    assert duplicate.status_code == 422
    assert invalid.status_code == 422


def test_income_scholarship_rejects_controls_and_blank_fields():
    with TestClient(app) as client:
        control = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "applicant_name": "Mira\u0085Das"})
        blank = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "institution_name": "   "})
    assert control.status_code == 422
    assert blank.status_code == 422
    assert "Mira" not in control.text


def test_income_scholarship_prefer_not_to_say_cannot_claim_income_evidence():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_36/prepare",
            json={**BASE, "annual_household_income_band": "prefer_not_to_say", "document_categories": ["income_evidence"]},
        )
    assert response.status_code == 422


def test_income_scholarship_rejects_unsupported_language_and_extra_fields():
    with TestClient(app) as client:
        language = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "language": "bn"})
        extra = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "bank_account_number": "123"})
    assert language.status_code == 422
    assert extra.status_code == 422


def test_income_scholarship_rejects_duplicate_document_categories():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_36/prepare",
            json={**BASE, "document_categories": ["academic_record", "academic_record"]},
        )
    assert response.status_code == 422


def test_income_scholarship_allows_document_checklist_to_be_omitted():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_36/prepare",
            json={**BASE, "document_categories": []},
        )
    assert response.status_code == 200
    assert response.json()["supporting_document_checklist"] == []


@pytest.mark.parametrize("academic_year", ["2026", "26-27", "2026/27", "2026-2028-extra", "year-2027"])
def test_income_scholarship_rejects_malformed_academic_year(academic_year):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "academic_year": academic_year})
    assert response.status_code == 422


@pytest.mark.parametrize("academic_year", ["2026-27", "2026-2027"])
def test_income_scholarship_accepts_supported_academic_year_formats(academic_year):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_36/prepare", json={**BASE, "academic_year": academic_year})
    assert response.status_code == 200
