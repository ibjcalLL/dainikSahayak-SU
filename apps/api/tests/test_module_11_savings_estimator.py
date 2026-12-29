from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_sip_scenario_reports_contributions_and_zero_return_case():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={
                "monthly_contribution": 1000,
                "annual_assumed_return_percent": 0,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_11"
    assert payload["total_contributions"] == 12000
    assert payload["illustrative_scenarios"]["assumed_return"] == 12000
    assert payload["illustrative_scenarios"]["zero_return"] == 12000
    assert payload["persistence"] == "not_saved"
    assert "not investment advice" in payload["notice"]


def test_sip_scenario_compounds_user_assumption_monthly():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={
                "monthly_contribution": 1000,
                "annual_assumed_return_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["illustrative_scenarios"]["assumed_return"] > 12000
    assert payload["illustrative_scenarios"]["zero_return"] == 12000


def test_sip_scenario_rejects_invalid_inputs():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={
                "monthly_contribution": 0,
                "annual_assumed_return_percent": 12,
                "tenure_months": 12,
            },
        )

    assert response.status_code == 422


def test_sip_scenario_rejects_unknown_fields_and_excess_precision():
    with TestClient(app) as client:
        extra = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={"monthly_contribution": 1000, "annual_assumed_return_percent": 12, "tenure_months": 12, "guaranteed": True},
        )
        precision = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={"monthly_contribution": "1000.001", "annual_assumed_return_percent": 12, "tenure_months": 12},
        )
    assert extra.status_code == 422
    assert precision.status_code == 422


def test_sip_scenario_uses_decimal_rounding_for_fractional_contributions():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_11/sip-scenario",
            json={"monthly_contribution": "1000.10", "annual_assumed_return_percent": "12.0000", "tenure_months": 12},
        )
    assert response.status_code == 200
    result = response.json()
    assert result["monthly_contribution"] == 1000.1
    assert result["total_contributions"] == 12001.2
    assert round(result["illustrative_scenarios"]["assumed_return"], 2) == result["illustrative_scenarios"]["assumed_return"]


def test_sip_response_discloses_contribution_timing_and_frequency():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_11/sip-scenario", json={
            "monthly_contribution": 500, "annual_assumed_return_percent": 6, "tenure_months": 12,
        })
    assert response.status_code == 200
    assert response.json()["contribution_timing"] == "month_end"
    assert response.json()["compounding_frequency"] == "monthly"

def test_sip_rejects_boolean_decimal_inputs():
    with TestClient(app) as client:
        for field in ("monthly_contribution", "annual_assumed_return_percent"):
            payload = {"monthly_contribution": "1000", "annual_assumed_return_percent": "12", "tenure_months": 12}
            payload[field] = True
            assert client.post("/api/v1/modules/mod_11/sip-scenario", json=payload).status_code == 422


def test_sip_scenario_rejects_boolean_tenure():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_11/sip-scenario", json={
            "monthly_contribution": 1000,
            "annual_assumed_return_percent": 12,
            "tenure_months": True,
        })
    assert response.status_code == 422


def test_sip_scenario_exposes_exact_paise_strings_and_disclaims_guarantee():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_11/sip-scenario", json={
            "monthly_contribution": "1000.10", "annual_assumed_return_percent": "12.0000", "tenure_months": 12,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["total_contributions_exact_inr"] == "12001.20"
    assert result["illustrative_scenarios"]["assumed_return_exact_inr"] == f'{result["illustrative_scenarios"]["assumed_return"]:.2f}'
    assert result["illustrative_scenarios"]["zero_return_exact_inr"] == "12001.20"
    assert "not investment advice" in result["notice"] and "guaranteed return" in result["notice"]


def test_sip_scenario_handles_lowest_permitted_negative_return_without_non_finite_values():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_11/sip-scenario", json={
            "monthly_contribution": "1000.00",
            "annual_assumed_return_percent": "-100.0000",
            "tenure_months": 600,
        })
    assert response.status_code == 200
    result = response.json()
    projected = result["illustrative_scenarios"]["assumed_return"]
    assert result["total_contributions"] == 600000
    assert 0 < projected < result["total_contributions"]
    assert result["illustrative_gain_or_loss"] < 0
    assert result["illustrative_scenarios"]["zero_return"] == 600000
    assert result["persistence"] == "not_saved"

 
def test_sip_scenario_remains_finite_at_maximum_contribution_rate_and_horizon():
    import math
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_11/sip-scenario", json={
            "monthly_contribution": "10000000.00",
            "annual_assumed_return_percent": "100.0000",
            "tenure_months": 600,
        })
    assert response.status_code == 200
    result = response.json()
    assert math.isfinite(result["illustrative_scenarios"]["assumed_return"])
    assert result["illustrative_scenarios"]["assumed_return"] > result["total_contributions"]
    assert result["total_contributions_exact_inr"] == "6000000000.00"
    assert result["persistence"] == "not_saved"
    assert "not investment advice" in result["notice"]
