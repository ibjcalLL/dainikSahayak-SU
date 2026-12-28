from fastapi import FastAPI
from fastapi.testclient import TestClient
from decimal import Decimal
import pytest

from dainik_sahayak_api.modules.customer_credit_ledger_preview import router


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)


def test_credit_ledger_preview_calculates_balance_and_never_persists(client):
    response = client.post("/api/v1/modules/mod_08/preview", json={
        "customer_alias": "Customer A",
        "entries": [
            {"entry_type": "credit", "amount_inr": "1000.00", "entry_date": "2026-12-01"},
            {"entry_type": "repayment", "amount_inr": "250.00", "entry_date": "2026-12-05"},
        ],
    })
    assert response.status_code == 200
    body = response.json()
    assert Decimal(body["outstanding_balance_inr"]) == Decimal("750.00")
    assert body["persistence"] == "not_saved"
    assert body["reminder_status"] == "not_sent"


def test_repayment_cannot_exceed_running_balance(client):
    response = client.post("/api/v1/modules/mod_08/preview", json={
        "customer_alias": "Customer A",
        "entries": [
            {"entry_type": "credit", "amount_inr": "100.00", "entry_date": "2026-12-01"},
            {"entry_type": "repayment", "amount_inr": "150.00", "entry_date": "2026-12-02"},
        ],
    })
    assert response.status_code == 200
    assert response.json()["valid"] is False
    assert response.json()["error_code"] == "repayment_exceeds_outstanding_balance"


def test_negative_amounts_and_unknown_fields_are_rejected(client):
    response = client.post("/api/v1/modules/mod_08/preview", json={
        "customer_alias": "Customer A",
        "entries": [{"entry_type": "credit", "amount_inr": "-1", "entry_date": "2026-12-01"}],
    })
    assert response.status_code == 422
    response = client.post("/api/v1/modules/mod_08/preview", json={
        "customer_alias": "Customer A", "send_message": True,
        "entries": [{"entry_type": "credit", "amount_inr": "1", "entry_date": "2026-12-01"}],
    })
    assert response.status_code == 422


def test_ledger_rejects_control_characters_in_user_notes(client):
    response = client.post("/api/v1/modules/mod_08/preview", json={
        "customer_alias": "Customer A",
        "entries": [{"entry_type": "credit", "amount_inr": "1", "entry_date": "2026-12-01", "note": "Injected\ntext"}],
    })
    assert response.status_code == 422
