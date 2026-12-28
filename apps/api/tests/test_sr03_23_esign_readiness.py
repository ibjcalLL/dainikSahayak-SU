from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.esign_readiness import router

app = FastAPI()
app.include_router(router)


def test_esign_readiness_never_claims_a_signature_without_authorised_provider():
    with TestClient(app) as client:
        response = client.get("/api/v1/platform/esign/readiness")
    assert response.status_code == 200
    result = response.json()
    assert result["capability_id"] == "SR03-23"
    assert result["provider"] is None
    assert result["provider_status"] == "unidentified"
    assert result["external_calls_enabled"] is False
    assert result["signing_available"] is False
    assert "does not sign" in result["notice"]
