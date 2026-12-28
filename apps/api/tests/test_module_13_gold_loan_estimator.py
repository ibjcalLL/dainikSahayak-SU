from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_gold_loan_estimator_returns_purity_adjusted_value_and_interest():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_13/estimate",
            json={
                "gold_weight_grams": 20,
                "purity_karat": 22,
                "market_price_per_gram": 6000,
                "loan_to_value_percent": 75,
                "annual_interest_rate_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_13"
    assert payload["purity_adjusted_gold_value"] == 110000
    assert payload["estimated_loan_amount"] == 82500
    assert payload["estimated_simple_interest"] == 9900
    assert payload["estimated_total_repayment"] == 92400
    assert payload["interest_method"] == "simple_interest_estimate"
    assert payload["persistence"] == "not_saved"


def test_gold_loan_estimator_handles_zero_interest():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_13/estimate",
            json={
                "gold_weight_grams": 10,
                "purity_karat": 24,
                "market_price_per_gram": 5000,
                "loan_to_value_percent": 60,
                "annual_interest_rate_percent": 0,
                "tenure_months": 6,
            },
        )

    assert response.status_code == 200
    assert response.json()["estimated_loan_amount"] == 30000
    assert response.json()["estimated_simple_interest"] == 0
    assert response.json()["estimated_total_repayment"] == 30000


def test_gold_loan_estimator_rejects_out_of_range_inputs():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_13/estimate",
            json={
                "gold_weight_grams": 10,
                "purity_karat": 25,
                "market_price_per_gram": 5000,
                "loan_to_value_percent": 60,
                "annual_interest_rate_percent": 12,
                "tenure_months": 6,
            },
        )

    assert response.status_code == 422


def test_gold_loan_estimator_rejects_zero_weight():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_13/estimate",
            json={
                "gold_weight_grams": 0,
                "purity_karat": 22,
                "market_price_per_gram": 5000,
                "loan_to_value_percent": 60,
                "annual_interest_rate_percent": 12,
                "tenure_months": 6,
            },
        )

    assert response.status_code == 422


def test_gold_loan_estimator_rejects_non_finite_numeric_inputs():
    import json

    base = {
        "gold_weight_grams": 10,
        "purity_karat": 22,
        "market_price_per_gram": 5000,
        "loan_to_value_percent": 60,
        "annual_interest_rate_percent": 12,
        "tenure_months": 6,
    }
    with TestClient(app) as client:
        nan_weight = {**base, "gold_weight_grams": float("nan")}
        infinite_price = {**base, "market_price_per_gram": float("inf")}
        nan_response = client.post(
            "/api/v1/modules/mod_13/estimate",
            content=json.dumps(nan_weight),
            headers={"Content-Type": "application/json"},
        )
        infinite_response = client.post(
            "/api/v1/modules/mod_13/estimate",
            content=json.dumps(infinite_price),
            headers={"Content-Type": "application/json"},
        )

    assert nan_response.status_code == 422
    assert infinite_response.status_code == 422


def test_gold_loan_response_discloses_ltv_rate_and_calculation_basis():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_13/estimate", json={
            "gold_weight_grams": 10, "purity_karat": 22, "market_price_per_gram": 6000,
            "loan_to_value_percent": 70, "annual_interest_rate_percent": 11, "tenure_months": 12,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["loan_to_value_percent"] == 70
    assert result["annual_interest_rate_percent"] == 11
    assert result["calculation_basis"] == "purity_adjusted_value_with_simple_interest"



def test_gold_loan_estimator_rejects_boolean_numeric_inputs():
    base = {
        "gold_weight_grams": 10, "purity_karat": 22, "market_price_per_gram": 5000,
        "loan_to_value_percent": 60, "annual_interest_rate_percent": 12, "tenure_months": 6,
    }
    with TestClient(app) as client:
        for field in ("gold_weight_grams", "purity_karat", "market_price_per_gram", "loan_to_value_percent", "annual_interest_rate_percent"):
            payload = {**base, field: True}
            assert client.post("/api/v1/modules/mod_13/estimate", json=payload).status_code == 422, field


def test_gold_loan_estimator_rejects_boolean_tenure():
    payload = {
        "gold_weight_grams": 10, "purity_karat": 22, "market_price_per_gram": 5000,
        "loan_to_value_percent": 60, "annual_interest_rate_percent": 12, "tenure_months": True,
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_13/estimate", json=payload)
    assert response.status_code == 422

 
def test_gold_loan_uses_decimal_paise_arithmetic_for_fractional_assumptions():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_13/estimate", json={
            "gold_weight_grams": "1.2345", "purity_karat": "22.00",
            "market_price_per_gram": "6123.45", "loan_to_value_percent": "70.000",
            "annual_interest_rate_percent": "10.000", "tenure_months": 12,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["purity_adjusted_gold_value_exact_inr"] == "6929.45"
    assert result["estimated_loan_amount_exact_inr"] == "4850.61"
    assert result["estimated_simple_interest_exact_inr"] == "485.06"
    assert result["estimated_total_repayment_exact_inr"] == "5335.68"
