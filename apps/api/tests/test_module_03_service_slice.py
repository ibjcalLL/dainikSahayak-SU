from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

from dainik_sahayak_api.modules.lost_cheque_atm_incident import router


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)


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
