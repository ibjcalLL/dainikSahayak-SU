import pytest
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _payload(**overrides):
    result = {
        "utility_type": "lpg",
        "locality": "Kolkata, West Bengal",
        "provider_name_user_selected": "Provider selected by user",
        "consumer_reference_masked": "**1234",
        "request_category": "new_connection_information",
        "contact_preference": "user_will_contact_provider",
        "issue_summary": "Need information about a new domestic connection",
    }
    result.update(overrides)
    return result


def test_lpg_preparation_returns_draft_and_emergency_safety_boundary():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_35/prepare", json=_payload())

    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_35"
    assert "Kolkata, West Bengal" in result["draft"]
    assert "**1234" in result["draft"]
    assert result["provider_status"] == "not_verified"
    assert result["official_channel"] == "not_resolved"
    assert result["persistence"] == "not_saved"
    assert result["external_submission"] == "not_available"
    assert "suspected gas leak" in result["checklist"][0]
    assert "Never share an OTP" in result["notice"]


def test_water_preparation_uses_water_emergency_guidance():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(utility_type="water", consumer_reference_masked=None),
        )

    assert response.status_code == 200
    result = response.json()
    assert result["utility_type"] == "water"
    assert "flooding, contamination" in result["checklist"][0]
    assert "**1234" not in result["draft"]


def test_utility_helper_rejects_unmasked_consumer_reference_and_extra_fields():
    with TestClient(app) as client:
        raw_reference = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(consumer_reference_masked="123456789012"),
        )
        extra = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(otp="123456"),
        )

    assert raw_reference.status_code == 422
    assert extra.status_code == 422


def test_utility_helper_rejects_control_characters_and_unsupported_language():
    with TestClient(app) as client:
        unsafe = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(issue_summary="Need help\u202e now"),
        )
        language = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(language="bn"),
        )

    assert unsafe.status_code == 422
    assert language.status_code == 422
    assert "Need help" not in unsafe.text


def test_utility_helper_rejects_emergency_as_a_request_category():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(request_category="emergency_gas_leak"),
        )

    assert response.status_code == 422


def test_utility_helper_normalizes_unicode_and_preserves_indic_joiners():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(locality="Cafe\u0301, Kolkata", issue_summary="Need family water connection guidance"),
        )
    assert response.status_code == 200
    assert "Café, Kolkata" in response.json()["draft"]


def test_utility_helper_rejects_blank_optional_provider_and_overlong_issue_text():
    with TestClient(app) as client:
        blank_provider = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(provider_name_user_selected="   "),
        )
        oversized = client.post(
            "/api/v1/modules/mod_35/prepare",
            json=_payload(issue_summary="x" * 501),
        )
    assert blank_provider.status_code == 422
    assert oversized.status_code == 422


@pytest.mark.parametrize("field,value", [("locality", 123), ("provider_name_user_selected", True), ("consumer_reference_masked", 123456), ("issue_summary", False)])
def test_utility_helper_rejects_non_string_text_fields(field, value):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_35/prepare", json=_payload(**{field: value}))
    assert response.status_code == 422
