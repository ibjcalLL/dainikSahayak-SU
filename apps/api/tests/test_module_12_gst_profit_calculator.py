import pytest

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

 
def test_gst_profit_uses_decimal_paise_rounding_and_rejects_extra_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_12/calculate",
            json={
                "purchase_cost": "0.10",
                "selling_price_before_tax": "0.15",
                "additional_expenses": "0.02",
                "gst_rate_percent": "5.0000",
            },
        )
        extra = client.post(
            "/api/v1/modules/mod_12/calculate",
            json={
                "purchase_cost": 10,
                "selling_price_before_tax": 15,
                "gst_rate_percent": 5,
                "unreviewed_tax_rule": True,
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert result["illustrative_gst_amount"] == 0.01
    assert result["customer_total_including_gst"] == 0.16
    assert result["total_cost"] == 0.12
    assert result["profit_before_tax_adjustments"] == 0.03
    assert extra.status_code == 422


def test_gst_profit_response_classifies_profit_break_even_and_loss():
    cases = [(600, 1000, "profit"), (500, 500, "break_even"), (700, 500, "loss")]
    with TestClient(app) as client:
        for cost, sale, expected in cases:
            response = client.post("/api/v1/modules/mod_12/calculate", json={
                "purchase_cost": cost, "selling_price_before_tax": sale, "gst_rate_percent": 0,
            })
            assert response.status_code == 200
            assert response.json()["profit_status"] == expected


@pytest.mark.parametrize("field", [
    "purchase_cost", "selling_price_before_tax", "additional_expenses", "gst_rate_percent",
])
def test_gst_profit_calculator_rejects_boolean_decimal_inputs(field):
    payload = {
        "purchase_cost": 100, "selling_price_before_tax": 150,
        "additional_expenses": 10, "gst_rate_percent": 18,
    }
    payload[field] = True
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_12/calculate", json=payload)
    assert response.status_code == 422


def test_gst_profit_returns_exact_paise_strings_without_counting_gst_as_profit():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_12/calculate", json={
            "purchase_cost": "0.10", "selling_price_before_tax": "0.15",
            "additional_expenses": "0.02", "gst_rate_percent": "5.0000",
        })
    assert response.status_code == 200
    result = response.json()
    assert result["illustrative_gst_amount_exact_inr"] == "0.01"
    assert result["customer_total_exact_inr"] == "0.16"
    assert result["total_cost_exact_inr"] == "0.12"
    assert result["profit_exact_inr"] == "0.03"

 
def test_gst_profit_loss_case_keeps_gst_separate_from_negative_shop_margin():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_12/calculate", json={
            "purchase_cost": "600.00",
            "selling_price_before_tax": "500.00",
            "additional_expenses": "100.00",
            "gst_rate_percent": "18.0000",
        })
    assert response.status_code == 200
    result = response.json()
    assert result["illustrative_gst_amount_exact_inr"] == "90.00"
    assert result["customer_total_exact_inr"] == "590.00"
    assert result["total_cost_exact_inr"] == "700.00"
    assert result["profit_exact_inr"] == "-200.00"
    assert result["profit_status"] == "loss"
    assert result["sales_margin_percent"] == -40
    assert result["cost_markup_percent"] == -28.57
    assert result["persistence"] == "not_saved"

 
def test_gst_profit_at_maximum_rate_keeps_exact_break_even_separate_from_tax():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_12/calculate", json={
            "purchase_cost": "1.00",
            "selling_price_before_tax": "1.00",
            "additional_expenses": "0.00",
            "gst_rate_percent": "100.0000",
        })
    assert response.status_code == 200
    result = response.json()
    assert result["illustrative_gst_amount_exact_inr"] == "1.00"
    assert result["customer_total_exact_inr"] == "2.00"
    assert result["total_cost_exact_inr"] == "1.00"
    assert result["profit_exact_inr"] == "0.00"
    assert result["profit_status"] == "break_even"
    assert result["sales_margin_percent"] == 0
    assert result["cost_markup_percent"] == 0
