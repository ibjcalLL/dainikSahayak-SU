from datetime import date, timedelta

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "certificate_type": "domicile",
    "applicant_name": "Asha Das",
    "locality": "Salt Lake",
    "district": "Kolkata",
    "state_or_union_territory": "West Bengal",
    "purpose": "education",
    "residence_since": "2018-06-01",
    "supporting_document_categories": ["identity_document", "residence_proof", "education_record"],
}


def test_domicile_draft_is_clear_about_unverified_requirements():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_20"
    assert "domicile certificate application" in result["draft"]
    assert "Applicant-reported locality" in result["draft"]
    assert "Residence proof" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not verified" in result["source_status"]
    assert "does not assert" in result["draft"]


def test_character_draft_does_not_claim_background_clearance():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_20/draft",
            json={**BASE, "certificate_type": "character", "purpose": "employment"},
        )
    assert response.status_code == 200
    assert "character certificate application" in response.json()["draft"]
    assert "does not assert" in response.json()["draft"]
    assert "No police/background check" in response.json()["notice"]


def test_future_residence_start_date_is_rejected():
    future = (date.today() + timedelta(days=1)).isoformat()
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json={**BASE, "residence_since": future})
    assert response.status_code == 422


def test_duplicate_document_categories_are_rejected():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_20/draft",
            json={**BASE, "supporting_document_categories": ["other", "other"]},
        )
    assert response.status_code == 422


def test_unapproved_identifiers_and_unknown_fields_are_rejected():
    cases = [
        {**BASE, "aadhaar_number": "123456789012"},
        {**BASE, "criminal_history": "none"},
        {**BASE, "supporting_document_categories": ["police_clearance_verified"]},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_20/draft", json=payload)
            assert response.status_code == 422


def test_optional_residence_date_and_document_categories_can_be_omitted():
    payload = {**BASE, "residence_since": None, "supporting_document_categories": []}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=payload)
    assert response.status_code == 200
    assert "Not provided" in response.json()["draft"]
    assert "No supporting document categories listed" in response.json()["draft"]


def test_blank_required_fields_and_unsupported_purpose_are_rejected():
    cases = [
        {**BASE, "applicant_name": "   "},
        {**BASE, "purpose": "visa"},
        {**BASE, "certificate_type": "income"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_20/draft", json=payload)
            assert response.status_code == 422



def test_unrestricted_residence_history_and_sensitive_identifiers_are_rejected():
    cases = [
        {**BASE, "residence_history_note": "Aadhaar 123456789012"},
        {**BASE, "aadhaar_number": "123456789012"},
        {**BASE, "criminal_history": "none"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_20/draft", json=payload)
            assert response.status_code == 422


def test_generation_date_is_explicit():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=BASE)
    assert response.status_code == 200
    assert response.json()["generated_on"] == date.today().isoformat()

 
def test_certificate_draft_rejects_control_and_directional_formatting_text():
    unsafe_values = (
        "Asha\nInjected instruction",
        "Kolkata\x00North",
        "Salt Lake\u202eHidden",
        "Kolkata\u2066North",
    )
    for field in ("applicant_name", "locality", "district", "state_or_union_territory"):
        for value in unsafe_values:
            with TestClient(app) as client:
                response = client.post(
                    "/api/v1/modules/mod_20/draft",
                    json={**BASE, field: value},
                )
            assert response.status_code == 422, (field, value)


def test_certificate_draft_preserves_indic_joiner_characters():
    payload = {**BASE, "applicant_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=payload)
    assert response.status_code == 200
    assert "অঞ্জনা\u200d দাস" in response.json()["draft"]


def test_certificate_draft_normalises_decomposed_unicode_names():
    payload = {**BASE, "applicant_name": "Cafe\u0301 Das"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=payload)
    assert response.status_code == 200
    assert "Café Das" in response.json()["draft"]
    assert "Cafe\u0301 Das" not in response.json()["draft"]


def test_character_domicile_response_exposes_declared_request_context():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_20/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["certificate_type"] == BASE["certificate_type"]
    assert result["purpose"] == BASE["purpose"]
    assert result["supporting_document_category_count"] == str(len(BASE["supporting_document_categories"]))
