import pytest

from dainik_sahayak_api.shared_capability_12_location import prepare_location_query


def test_location_query_requires_consent_and_defaults_to_coarse_precision():
    result = prepare_location_query(latitude=22.5726, longitude=88.3639, user_consent=True)
    assert result["latitude"] == 22.57
    assert result["longitude"] == 88.36
    assert result["location_fetched"] is False
    assert result["location_persisted"] is False


def test_location_rejects_no_consent_invalid_coordinates_and_boolean_values():
    for kwargs in [
        {"latitude": 22.5, "longitude": 88.3, "user_consent": False},
        {"latitude": 91, "longitude": 88.3, "user_consent": True},
        {"latitude": 22.5, "longitude": 181, "user_consent": True},
        {"latitude": True, "longitude": 88.3, "user_consent": True},
    ]:
        with pytest.raises(ValueError):
            prepare_location_query(**kwargs)


def test_fine_precision_is_explicit():
    result = prepare_location_query(latitude=22.5726, longitude=88.3639, user_consent=True, precision="fine")
    assert result["latitude"] == 22.5726


def test_location_rejects_nan_and_infinite_coordinates():
    for latitude, longitude in [(float("nan"), 88.3), (22.5, float("inf")), (float("-inf"), 88.3)]:
        with pytest.raises(ValueError, match="finite"):
            prepare_location_query(latitude=latitude, longitude=longitude, user_consent=True)
