from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.form_autofill_preview import router

app = FastAPI()
app.include_router(router)


def _payload():
    return {
        "consent_confirmed": True,
        "profile": {"full_name": "Asha Das", "email": "asha@example.test", "city": "Kolkata"},
        "mappings": [
            {"target_field": "applicant_name", "profile_key": "full_name"},
            {"target_field": "contact_email", "profile_key": "email"},
            {"target_field": "city", "profile_key": "city"},
            {"target_field": "district", "profile_key": "district"},
        ],
    }


def test_form_autofill_returns_only_consent_gated_preview():
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/form-autofill/preview", json=_payload())
    assert response.status_code == 200
    result = response.json()
    assert result["capability_id"] == "SR03-21"
    assert result["matched_fields"] == 3
    assert result["preview"][0]["value"] == "Asha Das"
    assert result["preview"][0]["requires_user_confirmation"] is True
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"


def test_form_autofill_requires_explicit_consent():
    payload = _payload()
    payload["consent_confirmed"] = False
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/form-autofill/preview", json=payload)
    assert response.status_code == 403


def test_form_autofill_rejects_sensitive_profile_fields_and_duplicate_targets():
    payload = _payload()
    payload["profile"]["aadhaar_number"] = "123456789012"
    with TestClient(app) as client:
        sensitive = client.post("/api/v1/platform/form-autofill/preview", json=payload)
    assert sensitive.status_code == 422

    payload = _payload()
    payload["mappings"].append({"target_field": "APPLICANT_NAME", "profile_key": "preferred_name"})
    with TestClient(app) as client:
        duplicate = client.post("/api/v1/platform/form-autofill/preview", json=payload)
    assert duplicate.status_code == 422


def test_form_autofill_rejects_unknown_mapping_keys_and_extra_fields():
    payload = _payload()
    payload["mappings"][0]["profile_key"] = "bank_account_number"
    with TestClient(app) as client:
        sensitive_mapping = client.post("/api/v1/platform/form-autofill/preview", json=payload)
    assert sensitive_mapping.status_code == 422

    payload = _payload()
    payload["profile"]["password"] = "secret"
    with TestClient(app) as client:
        extra = client.post("/api/v1/platform/form-autofill/preview", json=payload)
    assert extra.status_code == 422
