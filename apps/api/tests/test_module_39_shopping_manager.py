from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.grocery_shopping_manager import router

app = FastAPI()
app.include_router(router)


def test_shopping_list_totals_user_estimates_and_marks_missing_prices():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_39/preview", json={"budget_inr": "500.00", "items": [
            {"item": "Rice", "quantity": "2", "unit": "kg", "estimated_unit_price_inr": "60.00"},
            {"item": "Milk", "quantity": "1", "unit": "litre"},
        ]})
    assert response.status_code == 200
    data = response.json()
    assert data["estimated_subtotal_inr"] == "120.00"
    assert data["items_without_price"] == 1
    assert data["budget_comparison"] == "incomplete_price_data"
    assert data["purchase_order_created"] is False


def test_shopping_list_rejects_zero_quantity_and_unknown_fields():
    with TestClient(app) as client:
        zero = client.post("/api/v1/modules/mod_39/preview", json={"items": [
            {"item": "Rice", "quantity": "0", "unit": "kg"}]})
        extra = client.post("/api/v1/modules/mod_39/preview", json={"items": [
            {"item": "Rice", "quantity": "1", "unit": "kg", "retailer_account_password": "x"}]})
    assert zero.status_code == 422
    assert extra.status_code == 422
