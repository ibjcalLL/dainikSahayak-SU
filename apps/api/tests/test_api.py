from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_liveness_endpoint():
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_metadata_endpoint():
    with TestClient(app) as client:
        response = client.get("/api/v1/meta")
    assert response.status_code == 200
    payload = response.json()
    assert payload["service"] == "dainik-sahayak-api"
    assert payload["apiVersion"] == "v1"

def test_production_configuration_requires_database_tls():
    import pytest
    from pydantic import ValidationError

    from dainik_sahayak_api.config import Settings

    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=False,
            allowed_hosts=["api.example.invalid"],
        )


def test_production_configuration_requires_nonlocal_allowed_host():
    import pytest
    from pydantic import ValidationError

    from dainik_sahayak_api.config import Settings

    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["localhost"],
        )
