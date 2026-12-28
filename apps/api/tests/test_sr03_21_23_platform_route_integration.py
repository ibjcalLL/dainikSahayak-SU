from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_sr03_21_autofill_preview_is_mounted_in_application():
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/form-autofill/preview", json={
            "consent_confirmed": True,
            "profile": {"full_name": "Asha Das"},
            "mappings": [{"target_field": "applicant_name", "profile_key": "full_name"}],
        })
    assert response.status_code == 200
    assert response.json()["capability_id"] == "SR03-21"
    assert response.json()["submission"] == "not_submitted"


def test_sr03_22_and_sr03_23_readiness_routes_are_mounted_and_fail_closed():
    with TestClient(app) as client:
        document = client.get("/api/v1/platform/document-verification/readiness")
        esign = client.get("/api/v1/platform/esign/readiness")
    assert document.status_code == 200
    assert document.json()["verification_available"] is False
    assert document.json()["external_calls_enabled"] is False
    assert esign.status_code == 200
    assert esign.json()["signing_available"] is False
    assert esign.json()["external_calls_enabled"] is False
