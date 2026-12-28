"""Safe request/correlation identifier policy for shared API middleware."""
from __future__ import annotations

import logging
import re
import secrets
from contextvars import ContextVar, Token

_REQUEST_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$", re.ASCII)


def resolve_request_id(candidate: str | None) -> tuple[str, bool]:
    """Return (request_id, generated); malformed caller input is never reflected."""
    if isinstance(candidate, str) and _REQUEST_ID.fullmatch(candidate):
        return candidate, False
    return secrets.token_hex(16), True


_request_id_context: ContextVar[str | None] = ContextVar("dainik_sahayak_request_id", default=None)


def set_current_request_id(request_id: str) -> Token[str | None]:
    """Bind a validated request identifier to the current async execution context."""
    if not isinstance(request_id, str) or not _REQUEST_ID.fullmatch(request_id):
        raise ValueError("request_id must be a validated request identifier")
    return _request_id_context.set(request_id)


def reset_current_request_id(token: Token[str | None]) -> None:
    """Restore the previous request context, including after exceptions."""
    _request_id_context.reset(token)


def get_current_request_id() -> str | None:
    """Return the current request identifier without consulting request globals."""
    return _request_id_context.get()


class RequestIdLogFilter(logging.Filter):
    """Attach a request ID to log records without logging request payloads."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = get_current_request_id() or "-"
        return True
