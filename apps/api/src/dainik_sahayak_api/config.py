import ipaddress
from typing import Literal
from urllib.parse import parse_qs, urlsplit

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=None, case_sensitive=False)

    app_env: Literal["development", "test", "production"] = "development"
    host: str = "127.0.0.1"
    port: int = Field(default=8080, ge=1, le=65535)
    database_url: str = (
        "postgresql+psycopg://dainik_sahayak:local_dev_only_change_me"
        "@127.0.0.1:5432/dainik_sahayak"
    )
    database_ssl: bool = False
    allowed_hosts: list[str] = ["localhost", "127.0.0.1", "testserver"]
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    log_level: str = "INFO"

    @model_validator(mode="after")
    def reject_local_database_in_production(self):
        if self.app_env == "production" and "local_dev_only_change_me" in self.database_url:
            raise ValueError("A production DATABASE_URL must be supplied through the secret manager")
        if self.app_env == "production" and not self.database_ssl:
            raise ValueError("DATABASE_SSL must be enabled in production")
        if self.app_env == "production":
            try:
                database_parts = urlsplit(self.database_url)
                database_host = database_parts.hostname
                database_port = database_parts.port
                database_query = parse_qs(database_parts.query, keep_blank_values=True)
            except ValueError as error:
                raise ValueError("A production DATABASE_URL must be a valid PostgreSQL URL") from error
            if database_parts.scheme != "postgresql+psycopg":
                raise ValueError("A production DATABASE_URL must use the PostgreSQL psycopg driver")
            normalized_database_host = database_host.casefold().rstrip(".") if database_host else ""
            try:
                database_ip = ipaddress.ip_address(normalized_database_host)
            except ValueError:
                database_ip = None
            mapped_ipv4 = database_ip.ipv4_mapped if isinstance(database_ip, ipaddress.IPv6Address) else None
            is_loopback_ip = bool(
                database_ip
                and (database_ip.is_loopback or (mapped_ipv4 and mapped_ipv4.is_loopback))
            )
            if (
                not normalized_database_host
                or normalized_database_host == "localhost"
                or normalized_database_host.endswith(".localhost")
                or is_loopback_ip
            ):
                raise ValueError("A production DATABASE_URL must use a non-local database host")
            if not database_parts.netloc or not database_parts.path.strip("/") or database_parts.fragment:
                raise ValueError("A production DATABASE_URL must include a database name and must not contain a fragment")
            ssl_modes = database_query.get("sslmode", [])
            if len(ssl_modes) > 1 or (ssl_modes and ssl_modes[0] not in {"require", "verify-ca", "verify-full"}):
                raise ValueError("A production DATABASE_URL cannot weaken PostgreSQL TLS mode")
        local_hosts = {"localhost", "127.0.0.1", "testserver"}
        if self.app_env == "production" and "*" in self.allowed_hosts:
            raise ValueError("Wildcard ALLOWED_HOSTS are not permitted in production")
        if self.app_env == "production" and set(self.allowed_hosts).issubset(local_hosts):
            raise ValueError("Production ALLOWED_HOSTS must contain the approved service hostname")
        if self.app_env == "production" and not self.cors_origins:
            raise ValueError("Production CORS_ORIGINS must contain explicitly approved web origins")
        if self.app_env == "production" and any(origin == "*" for origin in self.cors_origins):
            raise ValueError("Wildcard CORS origins are not permitted in production")
        if self.app_env == "production":
            for origin in self.cors_origins:
                try:
                    parsed_origin = urlsplit(origin)
                    hostname = parsed_origin.hostname
                    port = parsed_origin.port
                except ValueError as error:
                    raise ValueError("Production CORS origins must be valid HTTPS origins") from error
                if (
                    origin != origin.strip()
                    or any(character.isspace() for character in origin)
                    or parsed_origin.scheme != "https"
                    or not parsed_origin.netloc
                    or not hostname
                    or parsed_origin.username is not None
                    or parsed_origin.password is not None
                    or parsed_origin.path
                    or parsed_origin.query
                    or parsed_origin.fragment
                    or (port is not None and not 1 <= port <= 65535)
                ):
                    raise ValueError(
                        "Production CORS origins must be HTTPS origins without credentials, "
                        "paths, queries or fragments"
                    )
        return self


settings = Settings()
