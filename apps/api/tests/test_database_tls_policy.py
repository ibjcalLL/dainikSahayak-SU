import pytest

from dainik_sahayak_api.database import database_connect_args


@pytest.mark.parametrize("sslmode", ["require", "verify-ca", "verify-full"])
def test_database_ssl_preserves_explicit_secure_postgres_mode(sslmode):
    assert database_connect_args(f"postgresql+psycopg://db.example/app?sslmode={sslmode}", True) == {}


def test_database_ssl_defaults_to_require_when_mode_is_absent():
    assert database_connect_args("postgresql+psycopg://db.example/app", True) == {"sslmode": "require"}


@pytest.mark.parametrize("sslmode", ["disable", "allow", "prefer", "", "unknown"])
def test_database_ssl_rejects_weak_or_invalid_explicit_mode(sslmode):
    with pytest.raises(ValueError, match="DATABASE_SSL"):
        database_connect_args(f"postgresql+psycopg://db.example/app?sslmode={sslmode}", True)


def test_database_ssl_rejects_duplicate_sslmode_parameters():
    with pytest.raises(ValueError, match="at most one"):
        database_connect_args("postgresql+psycopg://db.example/app?sslmode=require&sslmode=disable", True)


def test_database_ssl_disabled_does_not_modify_connection_arguments():
    assert database_connect_args("postgresql+psycopg://db.example/app?sslmode=disable", False) == {}
