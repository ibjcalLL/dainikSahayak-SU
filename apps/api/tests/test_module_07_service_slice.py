from fastapi import FastAPI
from fastapi.testclient import TestClient
from decimal import Decimal
import pytest

from dainik_sahayak_api.modules.cash_memo_draft import router


@pytest.fixture
def client():
    app = FastAPI()
    app.include_router(router)
    return TestClient(app)


def test_cash_memo_calculates_decimal_totals_without_claiming_gst_compliance(client):
    response = client.post("/api/v1/modules/mod_07/preview", json={
        "seller_name": "Example Store",
        "lines": [
            {"description": "Rice", "quantity": "2", "unit_price_inr": "45.25"},
            {"description": "Oil", "quantity": "1.5", "unit_price_inr": "100.00"},
        ],
    })
    assert response.status_code == 200
    body = response.json()
    assert Decimal(body["subtotal_inr"]) == Decimal("240.50")
    assert body["tax_status"] == "not_calculated"
    assert body["document_type"] == "cash_memo_draft"
    assert "not assessed or certified" in body["notice"]


def test_line_rounding_is_deterministic(client):
    response = client.post("/api/v1/modules/mod_07/preview", json={
        "seller_name": "Example Store",
        "lines": [{"description": "Item", "quantity": "1.5", "unit_price_inr": "0.67"}],
    })
    assert response.status_code == 200
    assert response.json()["line_items"][0]["line_total_inr"] == "1.01"


def test_invalid_or_unbounded_invoice_lines_are_rejected(client):
    response = client.post("/api/v1/modules/mod_07/preview", json={
        "seller_name": "Store", "lines": [{"description": "Item", "quantity": "0", "unit_price_inr": "2"}],
    })
    assert response.status_code == 422


def test_unknown_tax_or_payment_fields_are_rejected(client):
    response = client.post("/api/v1/modules/mod_07/preview", json={
        "seller_name": "Example Store", "gst_compliant": True,
        "lines": [{"description": "Item", "quantity": "1", "unit_price_inr": "2"}],
    })
    assert response.status_code == 422
