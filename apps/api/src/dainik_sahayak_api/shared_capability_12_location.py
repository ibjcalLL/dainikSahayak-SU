from math import isfinite


def prepare_location_query(*, latitude: float, longitude: float, user_consent: bool,
                          precision: str = "coarse") -> dict:
    """Prepare a minimised location query; never fetches or stores device location."""
    if user_consent is not True:
        raise ValueError("Explicit user consent is required before location use.")
    if isinstance(latitude, bool) or isinstance(longitude, bool):
        raise ValueError("Coordinates must be numeric.")
    if not isinstance(latitude, (int, float)) or not isinstance(longitude, (int, float)):
        raise ValueError("Coordinates must be numeric.")
    if not isfinite(latitude) or not isfinite(longitude):
        raise ValueError("Coordinates must be finite numbers.")
    if not -90 <= latitude <= 90 or not -180 <= longitude <= 180:
        raise ValueError("Coordinates are outside valid geographic bounds.")
    if precision not in {"coarse", "fine"}:
        raise ValueError("Precision must be coarse or fine.")
    digits = 2 if precision == "coarse" else 4
    return {
        "latitude": round(float(latitude), digits),
        "longitude": round(float(longitude), digits),
        "precision": precision,
        "consent_recorded": True,
        "location_fetched": False,
        "location_persisted": False,
        "notice": "Location is used only for this query; no device location is fetched or stored here.",
    }
