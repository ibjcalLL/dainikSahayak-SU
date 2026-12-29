from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_crop_input_estimator_calculates_quantities_and_total_cost():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": 2,
                "seed_rate_kg_per_acre": 8,
                "seed_price_per_kg": 120,
                "fertilizer_rate_kg_per_acre": 50,
                "fertilizer_price_per_kg": 30,
                "other_cost_per_acre": 500,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_14"
    assert payload["estimated_seed_quantity_kg"] == 16
    assert payload["estimated_fertilizer_quantity_kg"] == 100
    assert payload["estimated_seed_cost"] == 1920
    assert payload["estimated_fertilizer_cost"] == 3000
    assert payload["other_cost"] == 1000
    assert payload["estimated_total_input_cost"] == 5920
    assert payload["estimated_cost_per_acre"] == 2960
    assert payload["persistence"] == "not_saved"


def test_crop_input_estimator_allows_zero_fertilizer_and_other_costs():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": 1,
                "seed_rate_kg_per_acre": 5,
                "seed_price_per_kg": 100,
                "fertilizer_rate_kg_per_acre": 0,
                "fertilizer_price_per_kg": 0,
            },
        )

    assert response.status_code == 200
    assert response.json()["estimated_total_input_cost"] == 500


def test_crop_input_estimator_rejects_out_of_range_values():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": 0,
                "seed_rate_kg_per_acre": 5,
                "seed_price_per_kg": 100,
                "fertilizer_rate_kg_per_acre": 10,
                "fertilizer_price_per_kg": 20,
            },
        )

    assert response.status_code == 422


def test_crop_input_estimator_rejects_unknown_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": 1,
                "seed_rate_kg_per_acre": 5,
                "seed_price_per_kg": 100,
                "fertilizer_rate_kg_per_acre": 10,
                "fertilizer_price_per_kg": 20,
                "unreviewed_application_rate": 999,
            },
        )

    assert response.status_code == 422


def test_crop_input_estimator_rejects_non_finite_json_numbers():
    import json

    payload = {
        "land_area_acres": 1,
        "seed_rate_kg_per_acre": 5,
        "seed_price_per_kg": 100,
        "fertilizer_rate_kg_per_acre": 10,
        "fertilizer_price_per_kg": 20,
    }
    for field, literal in (
        ("seed_price_per_kg", "1e999"),
        ("fertilizer_price_per_kg", "-1e999"),
    ):
        body = json.dumps(payload).replace(
            f'"{field}": {payload[field]}',
            f'"{field}": {literal}',
        )
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/modules/mod_14/estimate",
                content=body,
                headers={"Content-Type": "application/json"},
            )
        assert response.status_code == 422


def test_crop_input_estimator_enforces_documented_upper_bounds():
    payload = {
        "land_area_acres": 10_001,
        "seed_rate_kg_per_acre": 5,
        "seed_price_per_kg": 100,
        "fertilizer_rate_kg_per_acre": 10,
        "fertilizer_price_per_kg": 20,
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json=payload)
    assert response.status_code == 422

    payload["land_area_acres"] = 1
    payload["seed_rate_kg_per_acre"] = 10_001
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json=payload)
    assert response.status_code == 422


 
def test_crop_input_estimator_uses_decimal_money_rounding():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": "0.1",
                "seed_rate_kg_per_acre": "1",
                "seed_price_per_kg": "0.15",
                "fertilizer_rate_kg_per_acre": "0",
                "fertilizer_price_per_kg": "0",
                "other_cost_per_acre": "0.05",
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_seed_cost"] == 0.02
    assert result["other_cost"] == 0.01
    assert result["estimated_total_input_cost"] == 0.02


def test_crop_input_estimator_rejects_excess_decimal_precision():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_14/estimate",
            json={
                "land_area_acres": "1.00001",
                "seed_rate_kg_per_acre": 5,
                "seed_price_per_kg": 100,
                "fertilizer_rate_kg_per_acre": 0,
                "fertilizer_price_per_kg": 0,
            },
        )
    assert response.status_code == 422


def test_crop_input_response_echoes_user_supplied_rate_and_price_assumptions():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json={
            "land_area_acres": 2, "seed_rate_kg_per_acre": 8, "seed_price_per_kg": 120,
            "fertilizer_rate_kg_per_acre": 50, "fertilizer_price_per_kg": 30,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["seed_rate_kg_per_acre"] == 8
    assert result["seed_price_per_kg"] == 120
    assert result["fertilizer_rate_kg_per_acre"] == 50
    assert result["fertilizer_price_per_kg"] == 30


def test_crop_input_estimator_rejects_boolean_decimal_assumptions():
    bases = (
        {
            "land_area_acres": "1", "seed_rate_kg_per_acre": "5", "seed_price_per_kg": "100",
            "fertilizer_rate_kg_per_acre": "10", "fertilizer_price_per_kg": "20", "other_cost_per_acre": "0",
        },
        {
            "land_area_acres": 1, "seed_rate_kg_per_acre": 5, "seed_price_per_kg": 100,
            "fertilizer_rate_kg_per_acre": 10, "fertilizer_price_per_kg": 20, "other_cost_per_acre": 0,
        },
    )
    for base in bases:
        for field in base:
            payload = {**base, field: True}
            with TestClient(app) as client:
                response = client.post("/api/v1/modules/mod_14/estimate", json=payload)
            assert response.status_code == 422, (field, type(base[field]).__name__)

def test_crop_input_estimator_exposes_exact_money_strings():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json={
            "land_area_acres": "0.1", "seed_rate_kg_per_acre": "1", "seed_price_per_kg": "0.15",
            "fertilizer_rate_kg_per_acre": "0", "fertilizer_price_per_kg": "0", "other_cost_per_acre": "0.05",
        })
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_seed_cost_exact_inr"] == "0.02"
    assert result["estimated_fertilizer_cost_exact_inr"] == "0.00"
    assert result["estimated_total_input_cost_exact_inr"] == "0.02"
    assert result["estimated_cost_per_acre_exact_inr"] == "0.20"


def test_crop_input_estimator_reports_exact_paise_for_fractional_area_and_unit_prices():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json={
            "land_area_acres": "0.1",
            "seed_rate_kg_per_acre": "1",
            "seed_price_per_kg": "0.15",
            "fertilizer_rate_kg_per_acre": "0",
            "fertilizer_price_per_kg": "0",
            "other_cost_per_acre": "0.05",
        })
    assert response.status_code == 200
    result = response.json()
    assert result["estimated_seed_cost_exact_inr"] == "0.02"
    assert result["estimated_total_input_cost_exact_inr"] == "0.02"
    assert result["estimated_cost_per_acre_exact_inr"] == "0.20"

 
def test_crop_input_estimator_remains_finite_at_declared_upper_input_bounds():
    import math
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_14/estimate", json={
            "land_area_acres": "10000",
            "seed_rate_kg_per_acre": "10000",
            "seed_price_per_kg": "1000000.00",
            "fertilizer_rate_kg_per_acre": "0",
            "fertilizer_price_per_kg": "0",
            "other_cost_per_acre": "10000000.00",
        })
    assert response.status_code == 200
    result = response.json()
    assert math.isfinite(result["estimated_total_input_cost"])
    assert result["estimated_seed_cost_exact_inr"] == "100000000000000.00"
    assert result["estimated_total_input_cost_exact_inr"] == "100100000000000.00"
    assert result["estimated_cost_per_acre_exact_inr"] == "10010000000.00"
