from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _payload():
    return {
        "applicant_name": "Ananya Das",
        "parent_or_spouse_name": "Sanjay Das",
        "mobile_number": "9876543210",
        "village": "Sonarpur",
        "district": "South 24 Parganas",
        "state": "West Bengal",
        "landholding_acres": 1.5,
        "crop_and_season": "Paddy, Kharif",
        "requested_credit_limit_inr": 75000,
        "purpose": "crop_cultivation",
        "bank_branch": "Example Bank, Sonarpur",
    }


def test_kcc_draft_contains_declared_details_and_no_submission_claim():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=_payload())
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_16"
    assert "Ananya Das" in result["draft"]
    assert "75,000.00" in result["draft"]
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"
    assert "not a KCC application" in result["notice"]


def test_kcc_draft_rejects_invalid_mobile_and_unknown_fields():
    payload = _payload()
    payload["mobile_number"] = "12345"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422

    payload = _payload()
    payload["bank_account_password"] = "never-accepted"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422


def test_kcc_draft_rejects_invalid_credit_and_non_finite_landholding():
    payload = _payload()
    payload["requested_credit_limit_inr"] = 0
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422

    import json

    body = json.dumps(_payload()).replace('"landholding_acres": 1.5', '"landholding_acres": 1e999')
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_16/draft",
            content=body,
            headers={"Content-Type": "application/json"},
        )
    assert response.status_code == 422

def test_kcc_draft_rejects_blank_identity_and_unrecognised_purpose():
    payload = _payload()
    payload["applicant_name"] = "   "
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422

    payload = _payload()
    payload["purpose"] = "personal_consumption"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 422

def test_kcc_draft_maps_supported_credit_purposes():
    import pytest

    expected = {
        "crop_cultivation": "Crop cultivation",
        "post_harvest": "Post-harvest expenses",
        "farm_assets": "Farm assets and maintenance",
        "allied_activities": "Allied agricultural activities",
    }
    for purpose, label in expected.items():
        payload = _payload()
        payload["purpose"] = purpose
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_16/draft", json=payload)
        assert response.status_code == 200
        assert label in response.json()["draft"]


def test_kcc_draft_rejects_control_and_directional_formatting_characters():
    unsafe_values = (
        ("applicant_name", "Ananya\nInjected instruction"),
        ("village", "Sonarpur\x00North"),
        ("bank_branch", "Example Bank\u202e"),
        ("crop_and_season", "Paddy\u2066Kharif"),
    )
    for field, value in unsafe_values:
        payload = _payload()
        payload[field] = value
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_16/draft", json=payload)
        assert response.status_code == 422, field


def test_kcc_draft_preserves_indic_joiner_characters_in_names():
    payload = _payload()
    payload["applicant_name"] = "অঞ্জনা\u200d দাস"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)

    assert response.status_code == 200
    assert "অঞ্জনা\u200d দাস" in response.json()["draft"]


def test_kcc_draft_accepts_documented_numeric_maxima_and_rejects_values_above():
    payload = _payload()
    payload["landholding_acres"] = 100_000
    payload["requested_credit_limit_inr"] = 100_000_000
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 200
    assert "100000 acres" in response.json()["draft"]
    assert "100,000,000.00" in response.json()["draft"]

    for field, value in (
        ("landholding_acres", 100_001),
        ("requested_credit_limit_inr", 100_000_001),
    ):
        payload = _payload()
        payload[field] = value
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_16/draft", json=payload)
        assert response.status_code == 422, field


def test_kcc_draft_preserves_exact_decimal_precision_for_land_and_credit():
    payload = _payload()
    payload["landholding_acres"] = "1.125"
    payload["requested_credit_limit_inr"] = "75000.10"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 200
    assert "1.125 acres" in response.json()["draft"]
    assert "75,000.10" in response.json()["draft"]


def test_kcc_draft_rejects_excess_decimal_places():
    for field, value in (
        ("landholding_acres", "1.1234"),
        ("requested_credit_limit_inr", "75000.001"),
    ):
        payload = _payload()
        payload[field] = value
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_16/draft", json=payload)
        assert response.status_code == 422, field


def test_kcc_response_exposes_structured_declared_assumptions():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=_payload())
    assert response.status_code == 200
    result = response.json()
    assert result["purpose"] == "crop_cultivation"
    assert result["landholding_acres_as_declared"] == "1.5"
    assert result["requested_credit_limit_inr_as_declared"] == "75000"
    assert result["crop_and_season_as_declared"] == "Paddy, Kharif"


def test_kcc_draft_rejects_boolean_landholding_and_credit_limit():
    for field in ("landholding_acres", "requested_credit_limit_inr"):
        payload = {**_payload(), field: True}
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_16/draft", json=payload)
        assert response.status_code == 422, field


def test_kcc_draft_omits_mobile_number_unless_user_explicitly_opts_in():
    payload = _payload()
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert "9876543210" not in result["draft"]
    assert result["mobile_number_included"] is False

    payload["include_mobile_in_draft"] = True
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_16/draft", json=payload)
    assert response.status_code == 200
    result = response.json()
    assert "Mobile: 9876543210" in result["draft"]
    assert result["mobile_number_included"] is True
