from urllib.parse import parse_qs, urlsplit

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .config import settings


def database_connect_args(database_url: str, database_ssl: bool) -> dict[str, str]:
    if not database_ssl:
        return {}
    query = parse_qs(urlsplit(database_url).query, keep_blank_values=True)
    # Preserve an explicitly configured secure mode such as verify-ca or verify-full.
    return {} if "sslmode" in query else {"sslmode": "require"}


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
