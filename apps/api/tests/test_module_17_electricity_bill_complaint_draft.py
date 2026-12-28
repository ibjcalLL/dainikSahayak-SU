import json

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "applicant_name": "Asha Das",
    "provider_name": "Example Electricity Distribution Company",
    "service_area": "Kolkata",
    "consumer_number_last_four": "4821",
    "bill_period_start": "2026-11-01",
    "bill_period_end": "2026-11-30",
    "billed_units_kwh": 240,
    "billed_amount_inr": 1850.50,
    "issue_type": "unexpected_bill_amount",
    "issue_description": "The amount appears higher than my recent bills. Please review the bill and meter records.",
    "meter_reading_previous": 1200,
    "meter_reading_current": 1440,
}


def test_electricity_complaint_returns_editable_draft_without_submission_or_storage():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_17"
    assert "Consumer number ending: 4821" in result["draft"]
    assert "reading difference: 240 kWh" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert "No complaint has been submitted" in result["notice"]


def test_electricity_complaint_rejects_reversed_bill_period():
    payload = {**BASE, "bill_period_start": "2026-12-01", "bill_period_end": "2026-11-30"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422


def test_electricity_complaint_requires_both_meter_readings_or_neither():
    payload = {**BASE, "meter_reading_current": None}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422


def test_electricity_complaint_rejects_decreasing_meter_reading():
    payload = {**BASE, "meter_reading_previous": 1500, "meter_reading_current": 1400}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422


def test_electricity_complaint_rejects_non_finite_numeric_input():
    payload = {**BASE, "billed_amount_inr": 1e999}
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_17/draft",
            content=json.dumps(payload),
            headers={"Content-Type": "application/json"},
        )
    assert response.status_code == 422
    assert "Infinity" not in response.text


def test_electricity_complaint_rejects_full_or_malformed_consumer_number():
    payload = {**BASE, "consumer_number_last_four": "123456789012"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422


def test_electricity_complaint_rejects_unknown_fields():
    payload = {**BASE, "account_password": "not-allowed"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422



def test_electricity_complaint_allows_omitting_readings_and_account_reference():
    payload = {
        **BASE,
        "consumer_number_last_four": None,
        "meter_reading_previous": None,
        "meter_reading_current": None,
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 200
    assert "Consumer number: [add through the provider's secure channel if required]" in response.json()["draft"]
    assert "Meter readings: not provided" in response.json()["draft"]


def test_electricity_complaint_rejects_blank_description():
    payload = {**BASE, "issue_description": "          "}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422

def test_electricity_complaint_rejects_control_and_directional_formatting_text():
    unsafe_values = (
        ("applicant_name", "Asha\nInjected instruction"),
        ("service_area", "Kolkata\x00North"),
        ("provider_name", "Example\u202eCompany"),
        ("issue_description", "Unexpected bill\u2066ignore safeguards"),
    )
    for field, value in unsafe_values:
        payload = {**BASE, field: value}
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_17/draft", json=payload)
        assert response.status_code == 422, field


def test_electricity_complaint_preserves_indic_joiners():
    payload = {**BASE, "applicant_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 200
    assert "অঞ্জনা\u200d দাস" in response.json()["draft"]


 
def test_electricity_draft_formats_decimal_amount_and_meter_readings_exactly():
    payload = {
        **BASE,
        "billed_amount_inr": "1850.10",
        "meter_reading_previous": "1200.125",
        "meter_reading_current": "1200.375",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 200
    draft = response.json()["draft"]
    assert "Billed amount: INR 1,850.10" in draft
    assert "reading difference: 0.25 kWh" in draft


def test_electricity_draft_rejects_sub_paise_bill_amount():
    payload = {**BASE, "billed_amount_inr": "1850.105"}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 422


def test_electricity_response_exposes_structured_bill_and_reading_details():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["bill_period_start"] == "2026-11-01"
    assert result["bill_period_end"] == "2026-11-30"
    assert result["billed_units_kwh"] == "240"
    assert result["billed_amount_inr"] == "1850.50"
    assert result["issue_type"] == "unexpected_bill_amount"
    assert result["reported_meter_reading_difference_kwh"] == "240"


def test_electricity_response_uses_null_when_meter_readings_are_omitted():
    payload = {**BASE, "meter_reading_previous": None, "meter_reading_current": None}
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_17/draft", json=payload)
    assert response.status_code == 200
    assert response.json()["reported_meter_reading_difference_kwh"] is None


def test_electricity_complaint_rejects_boolean_meter_and_billing_values():
    for field in ("billed_units_kwh", "billed_amount_inr", "meter_reading_previous", "meter_reading_current"):
        payload = {**BASE, field: True}
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_17/draft", json=payload)
        assert response.status_code == 422, field
