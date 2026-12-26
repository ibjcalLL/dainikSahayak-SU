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


def test_leave_application_cors_allows_configured_development_origin():
    with TestClient(app) as client:
        response = client.options(
            "/api/v1/modules/mod_01/draft",
            headers={
                "Origin": "http://localhost:5173",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            },
        )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert response.headers["access-control-allow-credentials"] == "false"


def test_production_configuration_rejects_wildcard_cors_origin():
    import pytest
    from pydantic import ValidationError

    from dainik_sahayak_api.config import Settings

    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=["*"],
        )
