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
