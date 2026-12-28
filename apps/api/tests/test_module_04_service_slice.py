from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

from dainik_sahayak_api.modules.rent_agreement_draft import router


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)


def payload():
    return {
        "agreement_kind": "residential", "landlord_name": "Asha Das",
        "tenant_name": "Ravi Sen", "property_description": "Flat 2B, Example Road",
        "start_date": "2027-01-01", "end_date": "2027-12-31",
        "monthly_rent_inr": "12500.00", "security_deposit_inr": "25000.00",
        "notice_period_days": 30,
    }


def test_rent_agreement_returns_reviewable_draft_without_legal_claims(client):
    response = client.post("/api/v1/modules/mod_04/draft", json=payload())
    assert response.status_code == 200
    body = response.json()
    assert body["document_status"] == "editable_draft"
    assert body["persistence"] == "not_saved"
    assert "INR 12500.00" in body["draft"]
    assert "No stamp duty" in body["draft"]
    assert body["legal_review"] == "required"


def test_end_date_must_follow_start_date(client):
    data = payload()
    data["end_date"] = data["start_date"]
    assert client.post("/api/v1/modules/mod_04/draft", json=data).status_code == 422


@pytest.mark.parametrize("amount", ["0", "-1", "1.001", "9999999999999"])
def test_invalid_rent_amount_is_rejected(client, amount):
    data = payload()
    data["monthly_rent_inr"] = amount
    assert client.post("/api/v1/modules/mod_04/draft", json=data).status_code == 422


def test_unknown_fields_and_control_characters_are_rejected(client):
    data = payload()
    data["legal_validity_guarantee"] = True
    assert client.post("/api/v1/modules/mod_04/draft", json=data).status_code == 422
    data = payload()
    data["tenant_name"] = "Ravi\nSen"
    assert client.post("/api/v1/modules/mod_04/draft", json=data).status_code == 422
