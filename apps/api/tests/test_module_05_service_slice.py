from fastapi import FastAPI
from fastapi.testclient import TestClient
import pytest

from dainik_sahayak_api.modules.lost_property_complaint_draft import router


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)


def test_lost_property_draft_uses_only_user_facts_and_never_claims_filing(client):
    response = client.post("/api/v1/modules/mod_05/draft", json={
        "incident_type": "mobile_phone", "item_description": "Black smartphone",
        "facts_provided_by_user": "Last seen at the bus stop",
    })
    assert response.status_code == 200
    body = response.json()
    assert "Last seen at the bus stop" in body["draft"]
    assert body["submission_status"] == "not_submitted"
    assert "Unknown details have not been guessed" in body["draft"]
    assert "does not contact police" in body["notice"]


def test_unknown_fields_are_rejected(client):
    response = client.post("/api/v1/modules/mod_05/draft", json={
        "incident_type": "document", "item_description": "Identity card",
        "fir_number": "invented",
    })
    assert response.status_code == 422


@pytest.mark.parametrize("reference", ["490154203237518", "123456789012345678", "1234"])
def test_full_or_unmasked_imei_is_rejected(client, reference):
    response = client.post("/api/v1/modules/mod_05/draft", json={
        "incident_type": "mobile_phone", "item_description": "Phone",
        "masked_reference": reference,
    })
    assert response.status_code == 422


def test_control_characters_are_rejected(client):
    response = client.post("/api/v1/modules/mod_05/draft", json={
        "incident_type": "document", "item_description": "Identity card",
        "facts_provided_by_user": "Known fact\nInvented allegation",
    })
    assert response.status_code == 422
