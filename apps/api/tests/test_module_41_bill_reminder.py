from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.bill_reminder import router

app = FastAPI()
app.include_router(router)


def test_bill_reminder_preparation_masks_reference_and_never_claims_payment():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_41/prepare", json={
            "biller_label": "Electricity Board", "bill_category": "electricity",
            "masked_reference": "XXXX1234", "due_date": "2027-01-10",
            "amount_inr": "950.00", "payment_status_note": "user_reports_paid",
        })
    assert response.status_code == 200
    data = response.json()
    assert data["payment_status_provenance"] == "user_reported_only"
    assert data["payment_initiated"] is False
    assert data["reminder_status"] == "not_scheduled"


def test_bill_reminder_rejects_full_reference_and_unknown_fields():
    with TestClient(app) as client:
        full = client.post("/api/v1/modules/mod_41/prepare", json={
            "biller_label": "Utility", "bill_category": "water", "masked_reference": "123456789012",
            "due_date": "2027-01-10",
        })
        secret = client.post("/api/v1/modules/mod_41/prepare", json={
            "biller_label": "Utility", "bill_category": "water", "masked_reference": "XXXX1234",
            "due_date": "2027-01-10", "otp": "123456",
        })
    assert full.status_code == 422
    assert secret.status_code == 422
