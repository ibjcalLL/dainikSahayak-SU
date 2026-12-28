import pytest

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_land_area_conversion_uses_exact_standard_unit_definitions():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "acre", "target_unit": "hectare"},
        )
    assert response.status_code == 200
    result = response.json()
    assert result["converted_area"] == "0.404686"
    assert result["input_area"] == "1"
    assert result["persistence"] == "not_saved"
    assert result["regional_units_supported"] is False


def test_land_area_conversion_supports_square_units_and_rounds_output():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "100", "source_unit": "square_metre", "target_unit": "square_foot"},
        )
    assert response.status_code == 200
    assert response.json()["converted_area"] == "1076.391042"


def test_land_area_conversion_rejects_regional_units_and_unknown_fields():
    with TestClient(app) as client:
        regional = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "bigha", "target_unit": "acre"},
        )
        extra = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "acre", "target_unit": "hectare", "district": "X"},
        )
    assert regional.status_code == 422
    assert extra.status_code == 422


def test_land_area_conversion_rejects_zero_negative_and_excess_precision():
    with TestClient(app) as client:
        for value in ("0", "-1", "1.1234567", "NaN", "Infinity"):
            response = client.post(
                "/api/v1/modules/mod_30/convert",
                json={"area": value, "source_unit": "acre", "target_unit": "hectare"},
            )
            assert response.status_code == 422


def test_mutation_checklist_is_general_and_does_not_claim_official_action():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_30/mutation-checklist",
            json={"event_type": "inheritance", "jurisdiction": "Kolkata, West Bengal"},
        )
    assert response.status_code == 200
    result = response.json()
    assert len(result["checklist"]) == 4
    assert result["application_submitted"] is False
    assert result["ownership_verified"] is False
    assert result["mutation_approved"] is False
    assert result["persistence"] == "not_saved"


def test_mutation_checklist_supports_all_event_types_and_rejects_injection_fields():
    with TestClient(app) as client:
        for event_type in ("inheritance", "sale", "gift", "partition", "record_correction", "other"):
            response = client.post(
                "/api/v1/modules/mod_30/mutation-checklist",
                json={"event_type": event_type, "jurisdiction": "District test"},
            )
            assert response.status_code == 200
            assert response.json()["checklist"]
        invalid = client.post(
            "/api/v1/modules/mod_30/mutation-checklist",
            json={"event_type": "inheritance", "jurisdiction": "District test", "parcel_id": "private"},
        )
    assert invalid.status_code == 422


def test_land_area_conversion_supports_square_kilometres_and_square_miles():
    with TestClient(app) as client:
        square_mile = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "square_mile", "target_unit": "square_kilometre"},
        )
        square_kilometre = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "square_kilometre", "target_unit": "hectare"},
        )
    assert square_mile.status_code == 200
    assert square_mile.json()["converted_area"] == "2.589988"
    assert square_kilometre.status_code == 200
    assert square_kilometre.json()["converted_area"] == "100.000000"


def test_mutation_jurisdiction_normalizes_unicode_and_preserves_indic_joiners():
    with TestClient(app) as client:
        valid = client.post(
            "/api/v1/modules/mod_30/mutation-checklist",
            json={"event_type": "inheritance", "jurisdiction": "পশ্চিমবঙ্গ\u200d জেলা"},
        )
        invalid = client.post(
            "/api/v1/modules/mod_30/mutation-checklist",
            json={"event_type": "inheritance", "jurisdiction": "West\u202eBengal"},
        )
    assert valid.status_code == 200
    assert valid.json()["jurisdiction_user_entered"] == "পশ্চিমবঙ্গ\u200d জেলা"
    assert invalid.status_code == 422


def test_land_conversion_exposes_factor_for_reproducible_review():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_30/convert",
            json={"area": "1", "source_unit": "acre", "target_unit": "hectare"},
        )
    assert response.status_code == 200
    assert response.json()["conversion_factor"] == "0.404685642240"


def test_land_area_conversion_rejects_boolean_numeric_input():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_30/convert", json={"area": True, "source_unit": "acre", "target_unit": "hectare"})
    assert response.status_code == 422


@pytest.mark.parametrize("value", [1, 1.25, True])
def test_land_area_conversion_requires_decimal_string_input(value):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_30/convert", json={"area": value, "source_unit": "acre", "target_unit": "hectare"})
    assert response.status_code == 422
