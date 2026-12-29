from fastapi.testclient import TestClient

from dainik_sahayak_api import main
from dainik_sahayak_api.integration_registry import get_integration_readiness, list_integration_readiness


def test_registry_is_fail_closed_and_lists_all_integration_families():
    payload = list_integration_readiness()

    assert payload["integration_count"] == 14
    assert payload["provider_selected_count"] == 0
    assert payload["externally_enabled_count"] == 0
    assert payload["overall_status"] == "not_ready"
    assert payload["external_calls_enabled"] is False
    assert all(item["provider"] is None for item in payload["integrations"])
    assert all(item["status"] == "unidentified" for item in payload["integrations"])
    assert all(item["external_calls_enabled"] is False for item in payload["integrations"])
    assert all(item["safe_fallback"] for item in payload["integrations"])


def test_registry_returns_defensive_copies():
    first = list_integration_readiness()
    first["integrations"][0]["status"] = "production_approved"

    second = list_integration_readiness()

    assert second["integrations"][0]["status"] == "unidentified"
    assert second["external_calls_enabled"] is False


def test_integration_status_endpoint_reports_no_provider_as_connected():
    with TestClient(main.app) as client:
        response = client.get("/api/v1/integrations/status")

    assert response.status_code == 200
    payload = response.json()
    assert payload["integration_count"] == 14
    assert payload["overall_status"] == "not_ready"
    assert payload["external_calls_enabled"] is False
    assert {item["integration_id"] for item in payload["integrations"]} == {
        f"INT-{number:02d}" for number in range(1, 15)
    }
    assert "not been verified" in payload["notice"]



def test_integration_status_endpoint_is_non_cacheable_and_security_hardened():
    with TestClient(main.app) as client:
        response = client.get("/api/v1/integrations/status")

    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"


def test_single_integration_lookup_is_exact_and_returns_a_defensive_copy():
    first = get_integration_readiness("INT-01")
    assert first is not None
    assert first["integration_id"] == "INT-01"
    assert first["external_calls_enabled"] is False
    first["status"] = "enabled"
    assert get_integration_readiness("INT-01")["status"] == "unidentified"
    assert get_integration_readiness("INT-99") is None
    assert get_integration_readiness("int-01") is None
    assert get_integration_readiness("../01") is None
    assert get_integration_readiness(None) is None


def test_single_integration_status_endpoint_returns_only_requested_fail_closed_record():
    with TestClient(main.app) as client:
        response = client.get("/api/v1/integrations/status/INT-01")
        missing = client.get("/api/v1/integrations/status/INT-99")
        malformed = client.get("/api/v1/integrations/status/not-an-id")
    assert response.status_code == 200
    payload = response.json()
    assert payload["integration_id"] == "INT-01"
    assert payload["external_calls_enabled"] is False
    assert "integrations" not in payload
    assert missing.status_code == 404
    assert malformed.status_code == 422


def test_registry_readiness_counts_are_derived_from_registry_records():
    payload = list_integration_readiness()
    assert payload["provider_selected_count"] == sum(bool(item["provider"]) for item in payload["integrations"])
    assert payload["externally_enabled_count"] == sum(item["external_calls_enabled"] is True for item in payload["integrations"])
    assert payload["external_calls_enabled"] is False
    assert payload["overall_status"] == "not_ready"


def test_upi_capability_11_has_no_provider_or_money_movement_enabled():
    """Capability 11 remains safely unavailable until provider approval exists."""
    upi = get_integration_readiness("INT-01")

    assert upi is not None
    assert upi["family"] == "UPI payments and merchant collection"
    assert upi["provider"] is None
    assert upi["status"] == "unidentified"
    assert upi["external_calls_enabled"] is False
    assert upi["safe_fallback"] == (
        "No in-app payment; use clearly labelled external/manual instructions."
    )

    readiness = list_integration_readiness()
    assert readiness["external_calls_enabled"] is False
    assert readiness["externally_enabled_count"] == 0
