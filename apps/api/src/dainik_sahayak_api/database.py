from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .config import settings


def create_database_engine() -> Engine:
    connect_args = {"sslmode": "require"} if settings.database_ssl else {}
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
