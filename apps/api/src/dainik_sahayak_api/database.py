from urllib.parse import parse_qs, urlsplit

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .config import settings


def database_connect_args(database_url: str, database_ssl: bool) -> dict[str, str]:
    if not database_ssl:
        return {}
    query = parse_qs(urlsplit(database_url).query, keep_blank_values=True)
    configured_modes = query.get("sslmode", [])
    if len(configured_modes) > 1:
        raise ValueError("DATABASE_URL must contain at most one PostgreSQL sslmode")
    if configured_modes:
        if configured_modes[0] not in {"require", "verify-ca", "verify-full"}:
            raise ValueError("DATABASE_SSL cannot be combined with a disabled or invalid PostgreSQL sslmode")
        # Preserve an explicitly configured secure mode such as verify-ca or verify-full.
        return {}
    return {"sslmode": "require"}


def create_database_engine() -> Engine:
    connect_args = database_connect_args(settings.database_url, settings.database_ssl)
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=5,
        pool_timeout=5,
        connect_args=connect_args,
    )


engine = create_database_engine()


def check_database_connection() -> None:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
