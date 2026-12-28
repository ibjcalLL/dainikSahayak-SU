from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.document_verification_readiness import router

app = FastAPI()
app.include_router(router)


def test_document_verification_readiness_fails_closed_without_provider():
    with TestClient(app) as client:
        response = client.get("/api/v1/platform/document-verification/readiness")
    assert response.status_code == 200
    result = response.json()
    assert result["capability_id"] == "SR03-22"
    assert result["provider"] is None
    assert result["provider_status"] == "unidentified"
    assert result["external_calls_enabled"] is False
    assert result["verification_available"] is False
    assert "not be described as authentic" in result["notice"]
