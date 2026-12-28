from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.shared_integration_adapters import router

app = FastAPI()
app.include_router(router)


def test_all_five_capabilities_fail_closed_without_provider():
    paths = [
        ("/api/v1/platform/integrations/government-gateway/readiness", "SR03-24", "INT-02"),
        ("/api/v1/platform/integrations/digilocker/readiness", "SR03-25", "INT-03"),
        ("/api/v1/platform/integrations/upi/readiness", "SR03-26", "INT-01"),
        ("/api/v1/platform/integrations/notifications/readiness", "SR03-27", "INT-09"),
        ("/api/v1/platform/integrations/family-emergency/readiness", "SR03-28", "INT-09"),
    ]
    with TestClient(app) as client:
        for path, capability, integration in paths:
            result = client.get(path)
            assert result.status_code == 200
            body = result.json()
            assert body["capability_id"] == capability
            assert body["integration_id"] == integration
            assert body["provider"] is None
            assert body["external_calls_enabled"] is False
            assert body["available"] is False


def test_government_gateway_preview_requires_consent_and_never_submits():
    path = "/api/v1/platform/integrations/government-gateway/request/preview"
    with TestClient(app) as client:
        denied = client.post(path, json={"consent_confirmed": False, "service_code": "WB-TEST", "request_summary": "Request guidance"})
        allowed = client.post(path, json={"consent_confirmed": True, "service_code": "WB-TEST", "request_summary": "Request guidance"})
    assert denied.status_code == 403
    assert allowed.status_code == 200
    assert allowed.json()["submission"] == "not_submitted"
    assert allowed.json()["external_calls_enabled"] is False


def test_digilocker_preview_requires_consent_and_rejects_duplicate_or_unknown_types():
    path = "/api/v1/platform/integrations/digilocker/import/preview"
    with TestClient(app) as client:
        denied = client.post(path, json={"consent_confirmed": False, "document_types": ["education"]})
        allowed = client.post(path, json={"consent_confirmed": True, "document_types": ["education", "vehicle"]})
        duplicate = client.post(path, json={"consent_confirmed": True, "document_types": ["education", "education"]})
        unknown = client.post(path, json={"consent_confirmed": True, "document_types": ["bank_password"]})
    assert denied.status_code == 403
    assert allowed.status_code == 200
    assert allowed.json()["document_access"] == "not_requested"
    assert duplicate.status_code == 422
    assert unknown.status_code == 422


def test_upi_preview_validates_amount_and_never_moves_money():
    path = "/api/v1/platform/integrations/upi/payment/preview"
    with TestClient(app) as client:
        denied = client.post(path, json={"consent_confirmed": False, "amount_paise": 1000, "purpose": "Service fee"})
        allowed = client.post(path, json={"consent_confirmed": True, "amount_paise": 1000, "purpose": "Service fee"})
        invalid = client.post(path, json={"consent_confirmed": True, "amount_paise": 0, "purpose": "Service fee"})
    assert denied.status_code == 403
    assert allowed.status_code == 200
    assert allowed.json()["transaction_created"] is False
    assert allowed.json()["money_moved"] is False
    assert invalid.status_code == 422


def test_notification_preview_requires_consent_and_does_not_send():
    path = "/api/v1/platform/integrations/notifications/preview"
    with TestClient(app) as client:
        denied = client.post(path, json={"consent_confirmed": False, "channels": ["push"], "title": "Reminder", "message": "Review your task"})
        allowed = client.post(path, json={"consent_confirmed": True, "channels": ["push", "email"], "title": "Reminder", "message": "Review your task"})
        duplicate = client.post(path, json={"consent_confirmed": True, "channels": ["push", "push"], "title": "Reminder", "message": "Review your task"})
    assert denied.status_code == 403
    assert allowed.status_code == 200
    assert allowed.json()["delivery"] == "not_sent"
    assert duplicate.status_code == 422


def test_family_emergency_preview_requires_consent_and_never_dispatches():
    path = "/api/v1/platform/integrations/family-emergency/alert/preview"
    with TestClient(app) as client:
        denied = client.post(path, json={"consent_confirmed": False, "event": "urgent_assistance", "message": "Please call me", "intended_contact_count": 2})
        allowed = client.post(path, json={"consent_confirmed": True, "event": "urgent_assistance", "message": "Please call me", "intended_contact_count": 2})
        invalid = client.post(path, json={"consent_confirmed": True, "event": "urgent_assistance", "message": "Please call me", "intended_contact_count": 21})
    assert denied.status_code == 403
    assert allowed.status_code == 200
    assert allowed.json()["dispatch"] == "not_started"
    assert allowed.json()["delivery"] == "not_confirmed"
    assert invalid.status_code == 422
