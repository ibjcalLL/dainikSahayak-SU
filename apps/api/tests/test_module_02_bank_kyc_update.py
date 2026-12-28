from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_kyc_preparation_returns_generic_checklist_and_non_submission_draft():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "kyc_update",
            "bank_name": "Example Bank",
            "masked_customer_reference": "****1234",
            "contact_preference": "branch",
        })
    assert response.status_code == 200
    body = response.json()
    assert body["module_code"] == "mod_02"
    assert body["persistence"] == "not_saved"
    assert body["provider_status"] == "not_connected"
    assert body["official_status"] == "not_verified"
    assert "Example Bank" in body["draft"]
    assert "****1234" in body["draft"]
    assert any("official" in item.lower() for item in body["checklist"])


def test_mobile_change_has_distinct_checklist():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "registered_mobile_change",
        })
    assert response.status_code == 200
    assert any("registered mobile" in item.lower() for item in response.json()["checklist"])


def test_full_customer_reference_is_rejected():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "kyc_update",
            "masked_customer_reference": "1234567890123456",
        })
    assert response.status_code == 422


def test_secret_fields_are_forbidden_by_contract():
    for key in ("password", "pin", "otp", "cvv", "full_card_number"):
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_02/prepare", json={
                "request_kind": "kyc_update",
                key: "do-not-store",
            })
        assert response.status_code == 422, key


def test_invalid_request_kind_and_unmasked_reference_are_rejected():
    with TestClient(app) as client:
        invalid_kind = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "bank_transfer",
        })
        unmasked = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "kyc_update",
            "masked_customer_reference": "1234",
        })
    assert invalid_kind.status_code == 422
    assert unmasked.status_code == 422


def test_unexpected_fields_are_rejected_not_echoed():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_02/prepare", json={
            "request_kind": "kyc_update",
            "otp": "123456",
        })
    assert response.status_code == 422
    assert "123456" not in response.text


def test_sensitive_values_in_bank_name_are_rejected():
    for value in ("123456789012", "My OTP 123456", "PIN 1234"):
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_02/prepare", json={
                "request_kind": "kyc_update",
                "bank_name": value,
            })
        assert response.status_code == 422
        assert value not in response.text
