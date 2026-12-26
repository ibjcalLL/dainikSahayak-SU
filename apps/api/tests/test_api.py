from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_liveness_endpoint():
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_metadata_endpoint():
    with TestClient(app) as client:
        response = client.get("/api/v1/meta")
    assert response.status_code == 200
    payload = response.json()
    assert payload["service"] == "dainik-sahayak-api"
    assert payload["apiVersion"] == "v1"
