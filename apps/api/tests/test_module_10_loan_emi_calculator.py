import json

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_loan_emi_calculator_returns_principal_interest_and_total():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": 100000,
                "annual_interest_rate_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_10"
    assert payload["currency"] == "INR"
    assert payload["monthly_emi"] == 8884.88
    assert payload["total_payment"] == 106618.55
    assert payload["total_interest"] == 6618.55
    assert payload["persistence"] == "not_saved"


def test_loan_emi_calculator_handles_zero_interest():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": 12000,
                "annual_interest_rate_percent": 0,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["monthly_emi"] == 1000
    assert payload["total_payment"] == 12000
    assert payload["total_interest"] == 0


def test_loan_emi_calculator_rejects_invalid_inputs():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": -1000,
                "annual_interest_rate_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 422


def test_loan_emi_calculator_rejects_non_finite_numeric_inputs():
    with TestClient(app) as client:
        nan_response = client.post(
            "/api/v1/modules/mod_10/calculate",
            content=json.dumps({"principal_amount": float("nan"), "annual_interest_rate_percent": 12, "tenure_months": 12}),
            headers={"Content-Type": "application/json"},
        )
        infinite_rate_response = client.post(
            "/api/v1/modules/mod_10/calculate",
            content=json.dumps({"principal_amount": 100000, "annual_interest_rate_percent": float("inf"), "tenure_months": 12}),
            headers={"Content-Type": "application/json"},
        )

    assert nan_response.status_code == 422
    assert infinite_rate_response.status_code == 422


def test_loan_emi_calculator_handles_maximum_permitted_rate_and_tenure():
    import math

    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": 1_000_000_000,
                "annual_interest_rate_percent": 100,
                "tenure_months": 600,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["monthly_emi"] > 0
    assert payload["total_payment"] > payload["principal_amount"]
    assert all(
        math.isfinite(payload[key])
        for key in ("monthly_emi", "total_payment", "total_interest")
    )


def test_loan_emi_calculator_rejects_amounts_below_one_paise():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": 0.001,
                "annual_interest_rate_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 422


def test_loan_emi_calculator_rejects_unknown_request_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": 100000,
                "annual_interest_rate_percent": 12,
                "tenure_months": 12,
                "approved": True,
            },
        )
    assert response.status_code == 422


def test_loan_emi_calculator_uses_decimal_paise_rounding_for_fractional_inputs():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_10/calculate",
            json={
                "principal_amount": "100000.01",
                "annual_interest_rate_percent": "12.0000",
                "tenure_months": 12,
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert isinstance(result["monthly_emi"], float)
    assert round(result["monthly_emi"], 2) == result["monthly_emi"]
    assert round(result["total_payment"], 2) == result["total_payment"]
    assert round(result["total_interest"], 2) == result["total_interest"]


def test_loan_emi_response_discloses_rate_and_repayment_frequency():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": 50000, "annual_interest_rate_percent": 10, "tenure_months": 24,
        })
    assert response.status_code == 200
    assert response.json()["annual_interest_rate_percent"] == 10
    assert response.json()["repayment_frequency"] == "monthly"

def test_loan_emi_rejects_boolean_decimal_inputs():
    with TestClient(app) as client:
        for field in ("principal_amount", "annual_interest_rate_percent"):
            payload = {"principal_amount": "100000", "annual_interest_rate_percent": "12", "tenure_months": 12}
            payload[field] = True
            assert client.post("/api/v1/modules/mod_10/calculate", json=payload).status_code == 422


def test_loan_emi_calculator_rejects_boolean_tenure():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": 100000,
            "annual_interest_rate_percent": 12,
            "tenure_months": True,
        })
    assert response.status_code == 422


def test_loan_emi_exposes_exact_paise_strings_alongside_numeric_display_values():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": "100000.01", "annual_interest_rate_percent": "12.0000", "tenure_months": 12,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["principal_amount_exact_inr"] == "100000.01"
    assert result["monthly_emi_exact_inr"] == f'{result["monthly_emi"]:.2f}'
    assert result["total_payment_exact_inr"] == f'{result["total_payment"]:.2f}'
    assert result["total_interest_exact_inr"] == f'{result["total_interest"]:.2f}'


def test_loan_emi_one_month_term_equals_principal_plus_one_month_interest():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": "10000.00",
            "annual_interest_rate_percent": "12.0000",
            "tenure_months": 1,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["monthly_emi_exact_inr"] == "10100.00"
    assert result["total_payment_exact_inr"] == "10100.00"
    assert result["total_interest_exact_inr"] == "100.00"
    assert result["persistence"] == "not_saved"


def test_loan_emi_one_month_zero_interest_has_no_interest_component():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": "10000.00",
            "annual_interest_rate_percent": "0",
            "tenure_months": 1,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["monthly_emi_exact_inr"] == "10000.00"
    assert result["total_interest_exact_inr"] == "0.00"

 
def test_loan_emi_remains_finite_at_all_declared_upper_bounds():
    import math
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_10/calculate", json={
            "principal_amount": "1000000000.00",
            "annual_interest_rate_percent": "100.0000",
            "tenure_months": 600,
        })
    assert response.status_code == 200
    result = response.json()
    assert math.isfinite(result["monthly_emi"]) and result["monthly_emi"] > 0
    assert math.isfinite(result["total_payment"]) and result["total_payment"] > result["principal_amount"]
    assert result["total_interest_exact_inr"] == f'{result["total_payment_exact_inr"] and (float(result["total_payment_exact_inr"]) - 1000000000):.2f}'
    assert result["persistence"] == "not_saved"
