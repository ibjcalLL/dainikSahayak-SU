from decimal import Decimal

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _payload():
    return {
        "land_area_acres": 2,
        "yield_quintals_per_acre": 10,
        "sale_price_per_quintal": 2500,
        "cultivation_cost_per_acre": 5000,
        "harvesting_cost_per_quintal": 100,
        "transport_cost_per_quintal": 50,
        "market_fees_total": 500,
        "other_cost_total": 300,
    }


def test_mandi_estimator_calculates_revenue_costs_and_profit():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=_payload())

    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_15"
    assert result["estimated_harvest_quantity_quintals"] == "20.00"
    assert result["estimated_gross_revenue"] == "50000.00"
    assert result["estimated_cultivation_cost"] == "10000.00"
    assert result["estimated_harvesting_cost"] == "2000.00"
    assert result["estimated_transport_cost"] == "1000.00"
    assert result["estimated_total_cost"] == "13800.00"
    assert result["estimated_net_profit"] == "36200.00"
    assert result["estimated_profit_per_acre"] == "18100.00"
    assert result["persistence"] == "not_saved"


def test_mandi_estimator_supports_loss_scenarios():
    payload = _payload()
    payload["sale_price_per_quintal"] = 500
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 200
    assert Decimal(response.json()["estimated_net_profit"]) < 0


def test_mandi_estimator_rejects_invalid_and_unknown_inputs():
    payload = _payload()
    payload["land_area_acres"] = 0
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 422

    payload = _payload()
    payload["unreviewed_market_adjustment"] = 999
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 422


def test_mandi_estimator_allows_zero_variable_charges_and_optional_costs():
    payload = _payload()
    payload.update({
        "cultivation_cost_per_acre": 0,
        "harvesting_cost_per_quintal": 0,
        "transport_cost_per_quintal": 0,
        "market_fees_total": 0,
    })
    payload.pop("other_cost_total")
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_total_cost"] == "0.00"
    assert result["estimated_net_profit"] == result["estimated_gross_revenue"]


def test_mandi_estimator_rejects_non_finite_numeric_values():
    import json

    # Send a JSON numeric exponent that Python's decoder interprets as infinity.
    # Using json= with float("inf") fails in the client serializer before the API is called.
    body = json.dumps(_payload()).replace('"sale_price_per_quintal": 2500', '"sale_price_per_quintal": 1e999')
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_15/estimate",
            content=body,
            headers={"Content-Type": "application/json"},
        )
    assert response.status_code == 422


def test_mandi_estimator_accepts_documented_upper_bounds_with_finite_results():
    payload = {
        "land_area_acres": 10_000,
        "yield_quintals_per_acre": 100_000,
        "sale_price_per_quintal": 10_000_000,
        "cultivation_cost_per_acre": 100_000_000,
        "harvesting_cost_per_quintal": 1_000_000,
        "transport_cost_per_quintal": 1_000_000,
        "market_fees_total": 100_000_000,
        "other_cost_total": 100_000_000,
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)

    assert response.status_code == 200
    result = response.json()
    assert result["estimated_harvest_quantity_quintals"] == "1000000000.00"
    assert result["estimated_gross_revenue"] == "10000000000000000.00"
    assert Decimal(result["estimated_net_profit"]) > 0
    for key, value in result.items():
        if key.startswith("estimated_"):
            assert isinstance(value, str)
            assert Decimal(value) >= 0 or key == "estimated_net_profit"


def test_mandi_estimator_rejects_values_above_each_documented_upper_bound():
    upper_bounds = {
        "land_area_acres": 10_000,
        "yield_quintals_per_acre": 100_000,
        "sale_price_per_quintal": 10_000_000,
        "cultivation_cost_per_acre": 100_000_000,
        "harvesting_cost_per_quintal": 1_000_000,
        "transport_cost_per_quintal": 1_000_000,
        "market_fees_total": 100_000_000,
        "other_cost_total": 100_000_000,
    }
    for field, maximum in upper_bounds.items():
        payload = _payload()
        payload[field] = maximum + 1
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
        assert response.status_code == 422, field


def test_mandi_estimator_uses_decimal_arithmetic_for_fractional_inputs():
    payload = _payload()
    payload.update({
        "land_area_acres": "0.1",
        "yield_quintals_per_acre": "0.3",
        "sale_price_per_quintal": "0.10",
        "cultivation_cost_per_acre": "0.01",
        "harvesting_cost_per_quintal": "0.01",
        "transport_cost_per_quintal": "0.01",
        "market_fees_total": "0.01",
        "other_cost_total": "0.01",
    })
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_harvest_quantity_quintals"] == "0.03"
    assert result["estimated_gross_revenue"] == "0.00"
    assert result["estimated_total_cost"] == "0.02"
    assert result["estimated_net_profit"] == "-0.02"


def test_mandi_estimator_rejects_excess_money_precision():
    payload = _payload()
    payload["sale_price_per_quintal"] = "2500.001"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 422


def test_mandi_estimator_classifies_profit_break_even_and_loss():
    for sale_price, expected in [(2500, "profit"), (500, "loss"), (690, "break_even")]:
        payload = _payload()
        payload["sale_price_per_quintal"] = sale_price
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
        assert response.status_code == 200
        assert response.json()["profit_status"] == expected

def test_mandi_estimator_rejects_boolean_decimal_inputs():
    for field in _payload():
        payload = _payload()
        payload[field] = True
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
        assert response.status_code == 422, field


def test_mandi_estimator_rejects_boolean_decimal_assumptions():
    base = _payload()
    for field in base:
        payload = {**base, field: True}
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
        assert response.status_code == 422, field


def test_mandi_estimator_reports_negative_total_and_per_acre_loss_without_clamping():
    payload = _payload()
    payload["sale_price_per_quintal"] = 500
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert result["profit_status"] == "loss"
    assert result["estimated_net_profit"] == "-3800.00"
    assert result["estimated_profit_per_acre"] == "-1900.00"
    assert result["persistence"] == "not_saved"

 
def test_mandi_estimator_reports_exact_break_even_revenue_and_cost_reconciliation():
    payload = _payload()
    payload["sale_price_per_quintal"] = "690.00"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_15/estimate", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_gross_revenue"] == "13800.00"
    assert result["estimated_total_cost"] == "13800.00"
    assert result["estimated_net_profit"] == "0.00"
    assert result["estimated_profit_per_acre"] == "0.00"
    assert result["profit_status"] == "break_even"
    assert result["persistence"] == "not_saved"
