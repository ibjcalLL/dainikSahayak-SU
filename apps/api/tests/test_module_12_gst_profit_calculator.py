from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_gst_profit_calculator_separates_gst_from_profit():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_12/calculate",
            json={
                "purchase_cost": 600,
                "selling_price_before_tax": 1000,
                "additional_expenses": 100,
                "gst_rate_percent": 18,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_12"
    assert payload["illustrative_gst_amount"] == 180
    assert payload["customer_total_including_gst"] == 1180
    assert payload["total_cost"] == 700
    assert payload["profit_before_tax_adjustments"] == 300
    assert payload["sales_margin_percent"] == 30
    assert payload["persistence"] == "not_saved"


def test_gst_profit_calculator_supports_zero_rate():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_12/calculate",
            json={
                "purchase_cost": 500,
                "selling_price_before_tax": 500,
                "gst_rate_percent": 0,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["illustrative_gst_amount"] == 0
    assert payload["profit_before_tax_adjustments"] == 0
    assert payload["sales_margin_percent"] == 0


def test_gst_profit_calculator_rejects_invalid_values():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_12/calculate",
            json={
                "purchase_cost": 100,
                "selling_price_before_tax": -10,
                "gst_rate_percent": 18,
            },
        )

    assert response.status_code == 422
