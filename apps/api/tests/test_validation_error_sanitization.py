import json

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_non_finite_request_number_returns_json_422_without_echoing_input():
    payload = {
        "harvest_quantity_quintals_per_acre": 10,
        "land_area_acres": 1,
        "sale_price_per_quintal": 1e999,
        "cultivation_cost_per_acre": 1000,
        "harvesting_cost_per_acre": 500,
        "transport_cost_per_quintal": 100,
        "market_fee_percent": 2,
        "other_cost_per_acre": 0,
    }
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_15/estimate",
            content=json.dumps(payload),
            headers={"Content-Type": "application/json"},
        )
    assert response.status_code == 422
    body = response.json()
    assert body["detail"][0]["type"] == "finite_number"
    assert "input" not in body["detail"][0]
    assert "Infinity" not in response.text


def test_validation_error_does_not_echo_personal_input():
    payload = {
        "applicant_name": "Private Applicant Name",
        "parent_or_spouse_name": "Parent Name",
        "mobile_number": "123",
        "village": "Village",
        "district": "District",
        "state": "State",
        "landholding_acres": 1,
        "crop_and_season": "Paddy",
        "requested_credit_limit_inr": 10000,
        "purpose": "crop_cultivation",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422
    assert "Private Applicant Name" not in response.text
    assert "input" not in response.json()["detail"][0]
