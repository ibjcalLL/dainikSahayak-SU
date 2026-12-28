from datetime import date, timedelta

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "applicant_name": "Asha Das",
    "current_name_as_recorded": "Asha Doss",
    "desired_name_spelling": "Asha Das",
    "correction_type": "spelling",
    "purpose": "education",
    "issuing_institution": "University Records Office",
    "document_categories": ["education_record", "identity_document"],
    "correction_date": "2024-05-01",
}


def test_name_correction_draft_preserves_user_spellings_and_limits():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_21"
    assert "Asha Doss" in result["draft"]
    assert "Asha Das" in result["draft"]
    assert "NOT A SWORN AFFIDAVIT" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not verified" in result["source_status"]


def test_name_order_and_expanded_name_variants_are_supported():
    with TestClient(app) as client:
        for correction_type in ["name_order", "expanded_name", "other"]:
            response = client.post(
                "/api/v1/modules/mod_21/draft",
                json={**BASE, "correction_type": correction_type, "issuing_institution": None},
            )
            assert response.status_code == 200


def test_same_name_and_future_correction_date_are_rejected():
    future = (date.today() + timedelta(days=1)).isoformat()
    with TestClient(app) as client:
        same = client.post(
            "/api/v1/modules/mod_21/draft",
            json={**BASE, "desired_name_spelling": "Asha Doss"},
        )
        later = client.post(
            "/api/v1/modules/mod_21/draft",
            json={**BASE, "correction_date": future},
        )
    assert same.status_code == 422
    assert later.status_code == 422


def test_duplicate_document_categories_and_unknown_sensitive_fields_rejected():
    cases = [
        {**BASE, "document_categories": ["identity_document", "identity_document"]},
        {**BASE, "aadhaar_number": "123456789012"},
        {**BASE, "document_image_base64": "synthetic-placeholder"},
        {**BASE, "signature": "Asha Das"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_21/draft", json=payload)
            assert response.status_code == 422


def test_optional_institution_and_categories_can_be_omitted():
    payload = {**BASE, "issuing_institution": "  ", "document_categories": []}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=payload)
    assert response.status_code == 200
    assert "Competent record-holding institution" in response.json()["draft"]
    assert "No supporting document categories listed" in response.json()["draft"]


def test_blank_names_and_unsupported_values_are_rejected():
    cases = [
        {**BASE, "applicant_name": "   "},
        {**BASE, "current_name_as_recorded": " "},
        {**BASE, "correction_type": "legal_name_change"},
        {**BASE, "purpose": "passport"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_21/draft", json=payload)
            assert response.status_code == 422


def test_generation_date_is_reported():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=BASE)
    assert response.status_code == 200
    assert response.json()["generated_on"] == date.today().isoformat()



def test_case_only_spelling_correction_is_allowed():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_21/draft",
            json={**BASE, "current_name_as_recorded": "ASHA DAS", "desired_name_spelling": "Asha Das"},
        )
    assert response.status_code == 200
    assert "ASHA DAS" in response.json()["draft"]
    assert "Asha Das" in response.json()["draft"]


def test_validation_response_does_not_echo_supplied_identifier():
    secret_like_value = "987654321098"
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_21/draft",
            json={**BASE, "aadhaar_number": secret_like_value},
        )
    assert response.status_code == 422
    assert secret_like_value not in response.text


def test_draft_does_not_claim_notarisation_or_record_change():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert "notarisation" in result["notice"]
    assert "record change" in result["notice"]
    assert "not_submitted" == result["submission"]


def test_name_correction_normalises_unicode_and_preserves_indic_joiners():
    payload = {
        **BASE,
        "applicant_name": "Cafe\u0301 Das",
        "current_name_as_recorded": "Asha Doss",
        "desired_name_spelling": "Cafe\u0301 Das",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=payload)
    assert response.status_code == 200
    assert "Café Das" in response.json()["draft"]
    assert "Cafe\u0301 Das" not in response.json()["draft"]

    indic = {**BASE, "applicant_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=indic)
    assert response.status_code == 200
    assert "অঞ্জনা\u200d দাস" in response.json()["draft"]

def test_name_correction_rejects_bidi_controls_and_surrogates():
    with TestClient(app) as client:
        for value in ("Asha\u202eDas", "Asha\u2066Das", "Asha\x00Das"):
            response = client.post(
                "/api/v1/modules/mod_21/draft",
                json={**BASE, "applicant_name": value},
            )
            assert response.status_code == 422


def test_name_correction_response_exposes_user_supplied_change_context():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_21/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["correction_type"] == BASE["correction_type"]
    assert result["purpose"] == BASE["purpose"]
    assert result["current_name_as_recorded"] == BASE["current_name_as_recorded"]
    assert result["desired_name_spelling"] == BASE["desired_name_spelling"]
