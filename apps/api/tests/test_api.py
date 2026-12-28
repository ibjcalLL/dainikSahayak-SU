import logging
import dainik_sahayak_api.main as api_main
from dainik_sahayak_api.request_context import get_current_request_id

from fastapi.testclient import TestClient
import pytest
from pydantic import ValidationError

from dainik_sahayak_api.config import Settings
from dainik_sahayak_api.database import database_connect_args
from dainik_sahayak_api.main import app, normalize_catalogue_term, reject_unicode_control_characters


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


    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=False,
            allowed_hosts=["api.example.invalid"],
        )


def test_production_configuration_requires_nonlocal_allowed_host():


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
    assert "access-control-allow-credentials" not in response.headers


def test_production_configuration_rejects_wildcard_cors_origin():


    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=["*"],
        )


def test_security_headers_are_present_on_validation_errors_and_not_found_responses():
    with TestClient(app) as client:
        invalid = client.get("/api/v1/search", params={"q": "x"})
        missing = client.get("/route-that-does-not-exist")
    for response in (invalid, missing):
        assert response.headers["cache-control"] == "no-store"
        assert response.headers["pragma"] == "no-cache"
        assert response.headers["x-content-type-options"] == "nosniff"
        assert response.headers["x-frame-options"] == "DENY"
        assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
        assert response.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'; base-uri 'none'"
        assert response.headers["cross-origin-resource-policy"] == "same-site"
        assert response.headers["permissions-policy"] == "camera=(self), microphone=(self), geolocation=(self)"
        assert response.headers["x-permitted-cross-domain-policies"] == "none"


def test_cors_preflight_rejects_unconfigured_origin():
    with TestClient(app) as client:
        response = client.options(
            "/api/v1/modules/mod_01/draft",
            headers={
                "Origin": "https://untrusted.example.invalid",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            },
        )
    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_api_responses_include_baseline_security_headers():
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["pragma"] == "no-cache"
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["referrer-policy"] == "strict-origin-when-cross-origin"
    assert response.headers["permissions-policy"] == "camera=(self), microphone=(self), geolocation=(self)"
    assert response.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'; base-uri 'none'"
    assert response.headers["cross-origin-resource-policy"] == "same-site"
    assert response.headers["x-permitted-cross-domain-policies"] == "none"


def test_catalogue_search_rejects_invisible_unicode_format_controls():
    with TestClient(app) as client:
        response = client.get("/api/v1/search", params={"q": "leave\u202eapplication"})
    assert response.status_code == 422
    assert "leave" not in response.text


def test_catalogue_term_normalization_is_canonical_and_whitespace_aware():
    assert normalize_catalogue_term("  CAFÉ   Service  ") == "café service"
    assert normalize_catalogue_term("Cafe\u0301   Service") == "café service"
    assert normalize_catalogue_term("বাংলা   সহায়তা") == "বাংলা সহায়তা"


def test_unicode_search_guard_preserves_indic_join_controls():
    reject_unicode_control_characters("কর্মী\u200dসহায়তা")
    reject_unicode_control_characters("বাংলা\u200cলেখা")


def test_unicode_search_guard_rejects_bidi_overrides_and_control_characters():
    from fastapi import HTTPException
    from dainik_sahayak_api.main import reject_unicode_control_characters

    with pytest.raises(HTTPException) as bidi:
        reject_unicode_control_characters("leave\u202eapplication")
    with pytest.raises(HTTPException) as control:
        reject_unicode_control_characters("leave\x00application")
    assert bidi.value.status_code == 422
    assert control.value.status_code == 422


def test_production_configuration_rejects_wildcard_allowed_hosts():
    with pytest.raises(ValidationError, match="Wildcard ALLOWED_HOSTS"):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["*"],
            cors_origins=["https://app.example.invalid"],
        )


def test_trusted_host_middleware_rejects_unapproved_host_header():
    with TestClient(app) as client:
        response = client.get("/health/live", headers={"Host": "attacker.example.invalid"})
    assert response.status_code == 400
    assert response.text == "Invalid host header"


@pytest.mark.parametrize("database_host", ["localhost", "127.0.0.1", "::1"])
def test_production_configuration_rejects_local_database_hosts(database_host):
    with pytest.raises(ValidationError, match="non-local database host"):
        Settings(
            app_env="production",
            database_url=f"postgresql+psycopg://api_user:example@{f'[{database_host}]' if ':' in database_host else database_host}:5432/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=["https://app.example.invalid"],
        )


def test_production_configuration_requires_explicit_cors_origins():
    with pytest.raises(ValidationError, match="explicitly approved web origins"):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=[],
        )


@pytest.mark.parametrize(
    "origin",
    [
        "http://app.example.invalid",
        "https://user:password@app.example.invalid",
        "https://app.example.invalid/path",
        "https://app.example.invalid?mode=unsafe",
        "https://app.example.invalid#fragment",
        "https://app.example.invalid/",
        "https://app.example.invalid:99999",
        "https://app.example.invalid:bad",
        " https://app.example.invalid",
        "https://app.example.invalid ",
        "https://[invalid-ipv6",
    ],
)
def test_production_configuration_rejects_non_origin_cors_urls(origin):
    with pytest.raises(ValidationError, match="HTTPS origins"):
        Settings(
            app_env="production",
            database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=[origin],
        )


def test_production_configuration_accepts_explicit_https_origin():
    settings = Settings(
        app_env="production",
        database_url="postgresql+psycopg://api_user:example@db.example.invalid/app",
        database_ssl=True,
        allowed_hosts=["api.example.invalid"],
        cors_origins=["https://app.example.invalid"],
    )
    assert settings.cors_origins == ["https://app.example.invalid"]



@pytest.mark.parametrize(
    "database_host",
    ["localhost.", "db.localhost", "127.0.0.2", "::ffff:127.0.0.1"],
)
def test_production_configuration_rejects_local_database_host_aliases(database_host):
    host = f"[{database_host}]" if ":" in database_host else database_host
    with pytest.raises(ValidationError, match="non-local database host"):
        Settings(
            app_env="production",
            database_url=f"postgresql+psycopg://api_user:example@{host}:5432/app",
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=["https://app.example.invalid"],
        )


@pytest.mark.parametrize(
    "database_url",
    [
        "mysql+pymysql://api_user:example@db.example.invalid/app",
        "postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode=disable",
        "postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode=allow",
        "postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode=prefer",
        "postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode=",
        "postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode=require&sslmode=disable",
        "postgresql+psycopg://api_user:example@db.example.invalid/app#unexpected",
        "postgresql+psycopg://api_user:example@db.example.invalid",
        "postgresql+psycopg://api_user:example@db.example.invalid:bad/app",
        "postgresql+psycopg://api_user:example@db.example.invalid:99999/app",
    ],
)
def test_production_configuration_rejects_unsafe_database_urls(database_url):
    with pytest.raises(ValidationError):
        Settings(
            app_env="production",
            database_url=database_url,
            database_ssl=True,
            allowed_hosts=["api.example.invalid"],
            cors_origins=["https://app.example.invalid"],
        )


@pytest.mark.parametrize("sslmode", ["require", "verify-ca", "verify-full"])
def test_production_configuration_accepts_secure_postgresql_tls_modes(sslmode):
    configured = Settings(
        app_env="production",
        database_url=(
            "postgresql+psycopg://api_user:example@db.example.invalid:5432/app"
            f"?sslmode={sslmode}"
        ),
        database_ssl=True,
        allowed_hosts=["api.example.invalid"],
        cors_origins=["https://app.example.invalid"],
    )
    assert configured.database_ssl is True


@pytest.mark.parametrize("sslmode", ["require", "verify-ca", "verify-full"])
def test_database_connect_args_preserve_explicit_secure_tls_mode(sslmode):
    url = f"postgresql+psycopg://api_user:example@db.example.invalid/app?sslmode={sslmode}"
    assert database_connect_args(url, True) == {}


def test_database_connect_args_enforces_tls_when_url_has_no_sslmode():
    url = "postgresql+psycopg://api_user:example@db.example.invalid/app"
    assert database_connect_args(url, True) == {"sslmode": "require"}


def test_database_connect_args_does_not_add_tls_when_disabled_outside_production():
    url = "postgresql+psycopg://api_user:example@localhost/app"
    assert database_connect_args(url, False) == {}


def test_request_id_middleware_preserves_valid_id_and_returns_it():
    with TestClient(app) as client:
        response = client.get("/health/live", headers={"X-Request-ID": "client-request-123"})
    assert response.status_code == 200
    assert response.headers["x-request-id"] == "client-request-123"


def test_request_id_middleware_replaces_invalid_id_without_reflecting_input():
    with TestClient(app) as client:
        response = client.get("/health/live", headers={"X-Request-ID": "bad\\r\\nheader"})
    assert response.status_code == 200
    request_id = response.headers["x-request-id"]
    assert request_id != "bad\\r\\nheader"
    assert len(request_id) == 32
    assert all(character in "0123456789abcdef" for character in request_id)


def test_cors_preflight_allows_request_id_header():
    with TestClient(app) as client:
        response = client.options("/health/live", headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "x-request-id",
        })
    assert response.status_code == 200
    assert "x-request-id" in response.headers["access-control-allow-headers"].lower()


def test_cors_exposes_request_id_on_actual_response():
    with TestClient(app) as client:
        response = client.get("/health/live", headers={"Origin": "http://localhost:5173"})
    assert response.status_code == 200
    assert "x-request-id" in response.headers["access-control-expose-headers"].lower()


def test_request_id_is_attached_to_logs_and_context_is_reset(monkeypatch, caplog):
    def fail_readiness():
        assert get_current_request_id() == "request-correlation-123"
        raise api_main.SQLAlchemyError("database details must not be logged")

    monkeypatch.setattr(api_main, "check_database_connection", fail_readiness)
    with caplog.at_level(logging.WARNING, logger="dainik_sahayak.api"):
        with TestClient(app) as client:
            response = client.get("/health/ready", headers={"X-Request-ID": "request-correlation-123"})
    assert response.status_code == 503
    assert response.headers["X-Request-ID"] == "request-correlation-123"
    record = next(item for item in caplog.records if item.name == "dainik_sahayak.api")
    assert record.request_id == "request-correlation-123"
    assert "database details" not in record.getMessage()
    assert get_current_request_id() is None


def test_invalid_request_id_is_generated_and_attached_to_log_context(monkeypatch, caplog):
    def fail_readiness():
        assert get_current_request_id() is not None
        raise api_main.SQLAlchemyError("safe failure")

    monkeypatch.setattr(api_main, "check_database_connection", fail_readiness)
    with caplog.at_level(logging.WARNING, logger="dainik_sahayak.api"):
        with TestClient(app) as client:
            response = client.get("/health/ready", headers={"X-Request-ID": "bad id"})
    assert response.status_code == 503
    generated = response.headers["X-Request-ID"]
    assert len(generated) == 32
    record = next(item for item in caplog.records if item.name == "dainik_sahayak.api")
    assert record.request_id == generated
    assert get_current_request_id() is None


def test_module_catalogue_page_endpoint_returns_bounded_continuation_metadata(monkeypatch):
    import dainik_sahayak_api.main as api_main

    monkeypatch.setattr(api_main, "list_service_modules", lambda: {
        "modules": [
            {"module_code": "mod_01", "display_name": "Leave", "lifecycle_status": "in_development"},
            {"module_code": "mod_02", "display_name": "Resume", "lifecycle_status": "planned"},
            {"module_code": "mod_03", "display_name": "Budget", "lifecycle_status": "planned"},
        ]
    })
    with TestClient(app) as client:
        response = client.get("/api/v1/modules/page", params={"limit": 2, "offset": 1})
    assert response.status_code == 200
    payload = response.json()
    assert [item["module_code"] for item in payload["items"]] == ["mod_02", "mod_03"]
    assert payload["pagination"] == {
        "limit": 2, "offset": 1, "total": 3, "has_more": False, "next_offset": None,
    }


@pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 101}, {"offset": -1}, {"offset": 100001}])
def test_module_catalogue_page_endpoint_rejects_out_of_bounds_parameters(params):
    with TestClient(app) as client:
        response = client.get("/api/v1/modules/page", params=params)
    assert response.status_code == 422


def test_module_catalogue_page_endpoint_marks_next_page_when_more_results_exist(monkeypatch):
    import dainik_sahayak_api.main as api_main

    monkeypatch.setattr(api_main, "list_service_modules", lambda: {
        "modules": [{"module_code": f"mod_{index:02}", "display_name": f"Module {index}", "lifecycle_status": "planned"}
                    for index in range(1, 5)]
    })
    with TestClient(app) as client:
        response = client.get("/api/v1/modules/page", params={"limit": 2})
    assert response.status_code == 200
    assert response.json()["pagination"]["has_more"] is True
    assert response.json()["pagination"]["next_offset"] == 2
