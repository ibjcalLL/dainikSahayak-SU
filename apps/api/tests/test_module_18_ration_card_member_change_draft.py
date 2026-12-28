from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "change_type": "add_member",
    "applicant_name": "Mita Das",
    "state": "West Bengal",
    "district": "Kolkata",
    "household_member_name": "Riya Das",
    "relationship_as_declared": "Daughter",
    "reason_or_context": "I request guidance on the process for adding this household member.",
    "card_reference_last_four": "4821",
    "representative_authority_confirmed": True,
}


def test_add_member_draft_is_separate_and_disclaims_verification_and_submission():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_18"
    assert "adding a household member" in result["draft"]
    assert "Riya Das" in result["draft"]
    assert "Relationship (as declared by applicant): Daughter" in result["draft"]
    assert "self-reported" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not verified" in result["notice"]


def test_name_correction_uses_distinct_subject_and_action():
    payload = {**BASE, "change_type": "name_correction", "corrected_member_name": "Riya Kumari Das"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=payload)
    assert response.status_code == 200
    assert "correcting a ration-card member name" in response.json()["draft"]
    assert "correct the member name" in response.json()["draft"]


def test_ration_card_draft_does_not_require_full_card_reference():
    payload = {**BASE, "card_reference_last_four": None, "representative_authority_confirmed": False}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=payload)
    assert response.status_code == 200
    assert "provide only through the official secure channel" in response.json()["draft"]
    assert "confirm the required applicant/representative authority" in response.json()["draft"]


def test_ration_card_draft_rejects_full_card_number_unknown_fields_and_blank_reason():
    cases = [
        {**BASE, "card_reference_last_four": "123456789012"},
        {**BASE, "aadhaar_number": "123456789012"},
        {**BASE, "reason_or_context": "       "},
        {**BASE, "change_type": "delete_member"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            response = client.post("/api/v1/modules/mod_18/draft", json=payload)
            assert response.status_code == 422


def test_ration_card_draft_rejects_non_finite_or_missing_required_fields():
    payload = {**BASE}
    del payload["district"]
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=payload)
    assert response.status_code == 422



def test_ration_card_draft_never_claims_eligibility_or_official_record_change():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["submission"] == "not_submitted"
    assert "No eligibility decision" in result["notice"]
    assert "official record change" in result["notice"]
    assert "Aadhaar numbers" in result["notice"]
    assert "4821" in result["draft"]
    assert "9876543210" not in result["draft"]

def test_ration_card_draft_rejects_control_and_directional_formatting_text():
    unsafe_values = (
        ("applicant_name", "Mita\nInjected instruction"),
        ("household_member_name", "Riya\x00Das"),
        ("district", "Kolkata\u202e"),
        ("reason_or_context", "Please review\u2066this request carefully."),
    )
    for field, value in unsafe_values:
        payload = {**BASE, field: value}
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_18/draft", json=payload)
        assert response.status_code == 422, field


def test_ration_card_draft_preserves_indic_joiners():
    payload = {**BASE, "household_member_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=payload)
    assert response.status_code == 200
    assert "অঞ্জনা\u200d দাস" in response.json()["draft"]



def test_ration_card_draft_normalises_decomposed_unicode_names():
    payload = {**BASE, "household_member_name": "Cafe\u0301 Das"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_18/draft", json=payload)
    assert response.status_code == 200
    assert "Café Das" in response.json()["draft"]
    assert "Cafe\u0301 Das" not in response.json()["draft"]


def test_ration_card_response_exposes_change_and_authority_status():
    with TestClient(app) as client:
        confirmed = client.post("/api/v1/modules/mod_18/draft", json=BASE)
        unconfirmed = client.post("/api/v1/modules/mod_18/draft", json={
            **BASE, "representative_authority_confirmed": False, "card_reference_last_four": None,
        })
    assert confirmed.status_code == 200
    assert confirmed.json()["change_type"] == "add_member"
    assert confirmed.json()["representative_authority_status"] == "self_reported_confirmed"
    assert confirmed.json()["card_reference_provided"] == "true"
    assert unconfirmed.status_code == 200
    assert unconfirmed.json()["representative_authority_status"] == "not_confirmed"
    assert unconfirmed.json()["card_reference_provided"] == "false"


def test_name_correction_requires_distinct_current_and_corrected_names():
    with TestClient(app) as client:
        missing = client.post("/api/v1/modules/mod_18/draft", json={**BASE, "change_type": "name_correction"})
        same = client.post("/api/v1/modules/mod_18/draft", json={
            **BASE, "change_type": "name_correction", "corrected_member_name": BASE["household_member_name"],
        })
        valid = client.post("/api/v1/modules/mod_18/draft", json={
            **BASE, "change_type": "name_correction", "corrected_member_name": "Riya Kumari Das",
        })
    assert missing.status_code == 422
    assert same.status_code == 422
    assert valid.status_code == 200
    assert "Household member name (as provided): Riya Das" in valid.json()["draft"]
    assert "Requested corrected name (as provided): Riya Kumari Das" in valid.json()["draft"]
