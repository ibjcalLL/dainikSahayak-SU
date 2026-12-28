import json
from datetime import date, timedelta

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app
from dainik_sahayak_api.modules import civil_registration_late_request as civil_registration_module


BASE = {
    "event_type": "birth",
    "event_date": "2020-04-12",
    "event_locality": "Kolkata",
    "district": "Kolkata",
    "state_or_union_territory": "West Bengal",
    "applicant_name": "Asha Das",
    "applicant_relationship": "Parent",
    "reason_for_late_request": "The family was not aware of the applicable registration process at the time.",
    "registration_search_status": "not_checked",
    "supporting_document_categories": ["hospital_or_health_facility_record", "school_or_education_record"],
}


def test_birth_late_request_is_editable_and_does_not_claim_official_action():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_19"
    assert "Request for guidance on late birth registration" in result["draft"]
    assert "not independently verified" not in result["draft"]
    assert "Hospital / health-facility record" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not verified" in result["source_status"]
    assert "certificate issuance" in result["notice"]


def test_death_late_request_has_distinct_subject():
    payload = {**BASE, "event_type": "death"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 200
    assert "late death registration" in response.json()["draft"]


def test_future_event_date_is_rejected():
    payload = {**BASE, "event_date": (civil_registration_module.india_today() + timedelta(days=1)).isoformat()}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 422


def test_user_reported_search_result_is_not_presented_as_verified():
    payload = {**BASE, "registration_search_status": "no_record_found_user_reported"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 200
    assert "not been independently verified" in response.json()["draft"]


def test_sensitive_unneeded_fields_and_unknown_document_categories_are_rejected():
    cases = [
        {**BASE, "aadhaar_number": "123456789012"},
        {**BASE, "supporting_document_categories": ["medical_diagnosis"]},
        {**BASE, "applicant_name": "   "},
        {**BASE, "event_type": "marriage"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_19/draft", json=payload)
            assert response.status_code == 422


def test_optional_supporting_categories_can_be_omitted():
    payload = {**BASE, "supporting_document_categories": []}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 200
    assert "No supporting document categories listed" in response.json()["draft"]


def test_unknown_registration_search_state_is_rejected():
    payload = {**BASE, "registration_search_status": "verified_by_government"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 422


def test_draft_has_generation_date_and_rejects_duplicate_document_categories():
    with TestClient(app) as client:
        valid = client.post("/api/v1/modules/mod_19/draft", json=BASE)
        duplicate = client.post(
            "/api/v1/modules/mod_19/draft",
            json={**BASE, "supporting_document_categories": ["other", "other"]},
        )
    assert valid.status_code == 200
    assert valid.json()["generated_on"] == civil_registration_module.india_today().isoformat()
    assert duplicate.status_code == 422


def test_unapproved_sensitive_identifier_fields_are_rejected():
    payload = {**BASE, "aadhaar_number": "123456789012"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 422


def test_control_and_directional_format_characters_are_rejected_from_all_text_fields():
    unsafe_values = ["Line one\nLine two", "bad\x00value", "name\u202eexe", "bad\ud800value"]
    text_fields = [
        "event_locality", "district", "state_or_union_territory",
        "applicant_name", "applicant_relationship", "reason_for_late_request",
    ]
    with TestClient(app) as client:
        for field in text_fields:
            for unsafe in unsafe_values:
                # JSON escaping lets the request transport carry lone surrogates
                # so the API validator, rather than HTTPX's UTF-8 encoder, rejects them.
                response = client.post(
                    "/api/v1/modules/mod_19/draft",
                    content=json.dumps({**BASE, field: unsafe}, ensure_ascii=True),
                    headers={"content-type": "application/json"},
                )
                assert response.status_code == 422, (field, repr(unsafe))


def test_indic_zero_width_joiners_are_preserved_in_applicant_name():
    payload = {**BASE, "applicant_name": "আ\u200dশা দাস"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 200
    assert "আ\u200dশা দাস" in response.json()["draft"]


def test_civil_registration_draft_normalises_decomposed_unicode_names():
    payload = {**BASE, "applicant_name": "Cafe\u0301 Das"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=payload)
    assert response.status_code == 200
    assert "Café Das" in response.json()["draft"]
    assert "Cafe\u0301 Das" not in response.json()["draft"]


def test_civil_registration_response_exposes_structured_request_context():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_19/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["event_type"] == "birth"
    assert result["event_date"] == "2020-04-12"
    assert result["registration_search_status"] == "not_checked"
    assert result["supporting_document_category_count"] == "2"


def test_civil_registration_uses_india_local_date_for_future_check_and_generation(monkeypatch):
    monkeypatch.setattr(civil_registration_module, "india_today", lambda: date(2026, 12, 29))
    with TestClient(app) as client:
        today = client.post("/api/v1/modules/mod_19/draft", json={**BASE, "event_date": "2026-12-29"})
        future = client.post("/api/v1/modules/mod_19/draft", json={**BASE, "event_date": "2026-12-30"})
    assert today.status_code == 200
    assert today.json()["generated_on"] == "2026-12-29"
    assert future.status_code == 422
