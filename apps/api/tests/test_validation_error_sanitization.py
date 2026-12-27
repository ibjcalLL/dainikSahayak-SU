import json

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app, validation_error_response


def test_non_finite_request_number_returns_json_422_without_echoing_input():
    payload = {
        "yield_quintals_per_acre": 10,
        "land_area_acres": 1,
        "sale_price_per_quintal": 1e999,
        "cultivation_cost_per_acre": 1000,
        "harvesting_cost_per_quintal": 50,
        "transport_cost_per_quintal": 100,
        "market_fees_total": 20,
        "other_cost_total": 0,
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


def test_validation_error_details_are_bounded_and_control_free():
    payload = {
        "applicant_name": "A" * 500,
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
    detail = response.json()["detail"]
    assert len(detail) <= 50
    assert all(len(item["msg"]) <= 200 for item in detail)
    assert all(len(item["type"]) <= 80 for item in detail)
    assert all(len(item["loc"]) <= 12 for item in detail)
    for item in detail:
        values = [item["msg"], item["type"], *(part for part in item["loc"] if isinstance(part, str))]
        for value in values:
            assert not any(ord(character) < 32 or ord(character) == 127 for character in value)
    assert "A" * 500 not in response.text



def test_validation_error_sanitizer_removes_c1_unicode_controls():
    request = Request({"type": "http", "method": "GET", "path": "/", "headers": []})
    error = RequestValidationError([{
        "loc": ("query", "bad\u0085field"),
        "msg": "invalid\u009fvalue",
        "type": "value_error",
    }])

    response = validation_error_response(request, error)
    body = json.loads(response.body)

    assert response.status_code == 422
    assert body["detail"][0]["loc"] == ["query", "badfield"]
    assert body["detail"][0]["msg"] == "invalidvalue"


def test_validation_error_sanitizer_removes_bidi_format_controls_but_keeps_indic_joiners():
    request = Request({"type": "http", "method": "GET", "path": "/", "headers": []})
    error = RequestValidationError([{
        "loc": ("query", "leave\\u202eapplication"),
        "msg": "bad\\u2066input\\u2069",
        "type": "value_error",
    }])

    response = validation_error_response(request, error)
    body = json.loads(response.body)

    assert body["detail"][0]["loc"] == ["query", "leaveapplication"]
    assert body["detail"][0]["msg"] == "badinput"

    indic_error = RequestValidationError([{
        "loc": ("query", "বাংলা\\u200dলেখা"),
        "msg": "invalid",
        "type": "value_error",
    }])
    indic_body = json.loads(validation_error_response(request, indic_error).body)
    assert indic_body["detail"][0]["loc"] == ["query", "বাংলা\\u200dলেখা"]
