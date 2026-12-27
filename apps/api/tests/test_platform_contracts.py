import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from dainik_sahayak_api.main import (
    SharedCapability,
    SharedCapabilitySummary,
    app,
)


def test_shared_capability_contract_accepts_registered_shape():
    capability = SharedCapability.model_validate(
        {
            "capability_id": "34",
            "display_name": "Low-Bandwidth Optimisation Engine",
            "lifecycle_status": "in_development",
        }
    )

    assert capability.capability_id == "34"
    assert capability.lifecycle_status == "in_development"


@pytest.mark.parametrize("capability_id", ["00", "39", "1", "cap-01"])
def test_shared_capability_contract_rejects_invalid_ids(capability_id):
    with pytest.raises(ValidationError):
        SharedCapability.model_validate(
            {
                "capability_id": capability_id,
                "display_name": "Capability",
                "lifecycle_status": "planned",
            }
        )


@pytest.mark.parametrize("lifecycle_status", ["ready", "complete", "unknown", ""])
def test_shared_capability_contract_rejects_ungoverned_lifecycle_states(lifecycle_status):
    with pytest.raises(ValidationError):
        SharedCapability.model_validate(
            {
                "capability_id": "01",
                "display_name": "Multilingual voice assistant",
                "lifecycle_status": lifecycle_status,
            }
        )


@pytest.mark.parametrize("display_name", ["", "   ", "\t\n"])
def test_shared_capability_contract_rejects_blank_display_names(display_name):
    with pytest.raises(ValidationError):
        SharedCapability.model_validate(
            {
                "capability_id": "01",
                "display_name": display_name,
                "lifecycle_status": "planned",
            }
        )


def test_shared_capability_contract_rejects_unexpected_fields():
    with pytest.raises(ValidationError):
        SharedCapability.model_validate(
            {
                "capability_id": "01",
                "display_name": "Multilingual voice assistant",
                "lifecycle_status": "planned",
                "provider_status": "connected",
            }
        )


def test_shared_capability_summary_requires_reconciled_lifecycle_counts():
    with pytest.raises(ValidationError, match="lifecycle counts must add up to total"):
        SharedCapabilitySummary.model_validate(
            {
                "total": 38,
                "planned": 20,
                "in_development": 9,
                "implemented": 7,
                "deprecated": 1,
                "implementation_percent": 18.42,
                "measurement": "catalogue_lifecycle_only",
                "verification_claim": "not_assessed",
            }
        )


def test_shared_capability_summary_requires_accurate_percentage():
    with pytest.raises(ValidationError, match="implementation_percent must match"):
        SharedCapabilitySummary.model_validate(
            {
                "total": 4,
                "planned": 1,
                "in_development": 1,
                "implemented": 1,
                "deprecated": 1,
                "implementation_percent": 50.0,
                "measurement": "catalogue_lifecycle_only",
                "verification_claim": "not_assessed",
            }
        )


def test_empty_shared_capability_summary_has_zero_percent():
    summary = SharedCapabilitySummary.model_validate(
        {
            "total": 0,
            "planned": 0,
            "in_development": 0,
            "implemented": 0,
            "deprecated": 0,
            "implementation_percent": 0.0,
            "measurement": "catalogue_lifecycle_only",
            "verification_claim": "not_assessed",
        }
    )

    assert summary.implementation_percent == 0.0


def test_shared_capability_routes_publish_explicit_openapi_response_contracts():
    with TestClient(app) as client:
        schema = client.get("/openapi.json").json()

    paths = schema["paths"]
    assert paths["/api/v1/capabilities"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["$ref"] == "#/components/schemas/SharedCapabilityList"
    assert paths["/api/v1/search/capabilities"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["$ref"] == "#/components/schemas/SharedCapabilitySearchResults"
    assert paths["/api/v1/capabilities/summary"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["$ref"] == "#/components/schemas/SharedCapabilitySummary"
    assert paths["/api/v1/capabilities/{capability_id}"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["$ref"] == "#/components/schemas/SharedCapability"

    capability_schema = schema["components"]["schemas"]["SharedCapability"]
    assert capability_schema["additionalProperties"] is False
    assert capability_schema["properties"]["capability_id"]["pattern"] == "^(0[1-9]|[12][0-9]|3[0-8])$"
    assert capability_schema["properties"]["lifecycle_status"]["enum"] == [
        "planned",
        "in_development",
        "implemented",
        "deprecated",
    ]


def test_capability_collection_contract_rejects_duplicate_ids():
    from dainik_sahayak_api.main import SharedCapabilityList, SharedCapabilitySearchResults

    duplicate = [
        {"capability_id": "01", "display_name": "First", "lifecycle_status": "planned"},
        {"capability_id": "01", "display_name": "Duplicate", "lifecycle_status": "in_development"},
    ]

    with pytest.raises(ValidationError, match="capability IDs must be unique"):
        SharedCapabilityList.model_validate({"capabilities": duplicate})

    with pytest.raises(ValidationError, match="capability IDs must be unique"):
        SharedCapabilitySearchResults.model_validate({"results": duplicate})


def test_capability_collection_contract_enforces_registered_catalogue_limit():
    from dainik_sahayak_api.main import SharedCapabilityList

    capabilities = [
        {
            "capability_id": f"{number:02d}",
            "display_name": f"Capability {number}",
            "lifecycle_status": "planned",
        }
        for number in range(1, 39)
    ]
    capabilities.append(
        {
            "capability_id": "01",
            "display_name": "Extra capability",
            "lifecycle_status": "planned",
        }
    )

    with pytest.raises(ValidationError):
        SharedCapabilityList.model_validate({"capabilities": capabilities})


def test_capability_list_openapi_publishes_bounded_pagination_parameters():
    with TestClient(app) as client:
        schema = client.get("/openapi.json").json()

    parameters = {
        item["name"]: item
        for item in schema["paths"]["/api/v1/capabilities"]["get"]["parameters"]
    }
    assert parameters["limit"]["schema"]["minimum"] == 1
    assert parameters["limit"]["schema"]["maximum"] == 38
    assert parameters["limit"]["schema"]["default"] == 38
    assert parameters["offset"]["schema"]["minimum"] == 0
    assert parameters["offset"]["schema"]["maximum"] == 1000
    assert parameters["offset"]["schema"]["default"] == 0


def test_capability_search_openapi_publishes_bounded_pagination_parameters():
    with TestClient(app) as client:
        schema = client.get("/openapi.json").json()

    parameters = {
        item["name"]: item
        for item in schema["paths"]["/api/v1/search/capabilities"]["get"]["parameters"]
    }
    assert parameters["limit"]["schema"]["minimum"] == 1
    assert parameters["limit"]["schema"]["maximum"] == 38
    assert parameters["limit"]["schema"]["default"] == 38
    assert parameters["offset"]["schema"]["minimum"] == 0
    assert parameters["offset"]["schema"]["maximum"] == 1000
    assert parameters["offset"]["schema"]["default"] == 0


def test_capability_search_matches_canonically_equivalent_unicode(monkeypatch):
    import dainik_sahayak_api.main as api

    monkeypatch.setattr(
        api,
        "list_shared_capabilities",
        lambda: {
            "capabilities": [
                {
                    "capability_id": "01",
                    "display_name": "Café Service",
                    "lifecycle_status": "implemented",
                }
            ]
        },
    )

    with TestClient(app) as client:
        response = client.get("/api/v1/search/capabilities", params={"q": "Cafe\u0301"})

    assert response.status_code == 200
    assert response.json()["results"][0]["display_name"] == "Café Service"


def test_capability_search_rejects_invisible_unicode_format_controls(monkeypatch):
    import dainik_sahayak_api.main as api

    monkeypatch.setattr(api, "list_shared_capabilities", lambda: {"capabilities": []})

    with TestClient(app) as client:
        response = client.get(
            "/api/v1/search/capabilities",
            params={"q": "capability\u202e"},
        )

    assert response.status_code == 422
    assert "\u202e" not in response.text
    assert "capability" not in response.text


def test_capability_search_preserves_indic_join_controls(monkeypatch):
    import dainik_sahayak_api.main as api

    label = "কর্মী\u200dসহায়তা"
    monkeypatch.setattr(
        api,
        "list_shared_capabilities",
        lambda: {
            "capabilities": [
                {
                    "capability_id": "01",
                    "display_name": label,
                    "lifecycle_status": "in_development",
                }
            ]
        },
    )

    with TestClient(app) as client:
        response = client.get("/api/v1/search/capabilities", params={"q": label})

    assert response.status_code == 200
    assert response.json()["results"][0]["display_name"] == label


def test_capability_search_applies_pagination_after_matching(monkeypatch):
    import dainik_sahayak_api.main as api

    monkeypatch.setattr(
        api,
        "list_shared_capabilities",
        lambda: {
            "capabilities": [
                {
                    "capability_id": f"{number:02d}",
                    "display_name": f"Capability {number}",
                    "lifecycle_status": "planned",
                }
                for number in range(1, 4)
            ]
        },
    )

    with TestClient(app) as client:
        response = client.get(
            "/api/v1/search/capabilities",
            params={"q": "capability", "limit": 1, "offset": 1},
        )

    assert response.status_code == 200
    assert [item["capability_id"] for item in response.json()["results"]] == ["02"]
