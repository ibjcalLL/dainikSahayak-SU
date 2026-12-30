import pytest
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app as production_app
from dainik_sahayak_api.modules.lost_cheque_atm_incident import router


def test_lost_card_preparation_uses_masked_reference_and_disclaims_bank_action(client):
    response = client.post("/api/v1/modules/mod_03/prepare", json={
        "incident_kind": "lost_card", "bank_name": "Example Bank",
        "masked_reference": "****1234", "user_notes": "Card may be missing",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["module_code"] == "mod_03"
    assert "****1234" in body["draft"]
    assert body["official_status"] == "not_verified"
    assert "No card has been blocked" in body["draft"]


@pytest.mark.parametrize("reference", ["1234567890123456", "1234", "****123456789"])
def test_full_or_malformed_card_references_are_rejected(client, reference):
    response = client.post("/api/v1/modules/mod_03/prepare", json={
        "incident_kind": "lost_card", "masked_reference": reference,
    })
    assert response.status_code == 422


@pytest.mark.parametrize("notes", ["My PIN is 1234", "OTP 987654", "Account 1234567890123456"])
def test_credentials_and_full_account_numbers_are_rejected(client, notes):
    response = client.post("/api/v1/modules/mod_03/prepare", json={
        "incident_kind": "suspected_unauthorised_activity", "user_notes": notes,
    })
    assert response.status_code == 422


def test_unknown_fields_are_rejected(client):
    response = client.post("/api/v1/modules/mod_03/prepare", json={
        "incident_kind": "lost_card", "full_card_number": "4111111111111111",
    })
    assert response.status_code == 422


def test_each_incident_kind_has_a_distinct_safe_checklist(client):
    kinds = ["lost_card", "lost_cheque_book", "suspected_unauthorised_activity"]
    results = [client.post("/api/v1/modules/mod_03/prepare", json={"incident_kind": kind}).json() for kind in kinds]
    assert len({tuple(item["checklist"]) for item in results}) == 3



def test_incident_preview_never_claims_persistence_or_provider_confirmation(client):
    response = client.post("/api/v1/modules/mod_03/prepare", json={
        "incident_kind": "lost_cheque_book",
        "bank_name": "Example Bank",
        "masked_reference": "****9876",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["persistence"] == "not_saved"
    assert body["provider_status"] == "not_connected"
    assert body["official_status"] == "not_verified"
    assert "does not access bank accounts" in body["notice"]
    assert "no cheque stop-payment has been placed" in body["draft"]


def test_incident_notes_are_not_echoed_when_secret_or_full_identifier_is_rejected():
    # Exercise the production app's sanitizing RequestValidationError handler.
    # The shared router-only test fixture intentionally creates a bare FastAPI
    # instance and therefore does not install application-wide exception handlers.
    with TestClient(production_app) as production_client:
        response = production_client.post("/api/v1/modules/mod_03/prepare", json={
            "incident_kind": "lost_card",
            "user_notes": "My OTP is 123456 and card 4111111111111111",
        })
    assert response.status_code == 422
    assert "123456" not in response.text
    assert "4111111111111111" not in response.text
    assert "Do not enter banking credentials or secrets." in response.text
