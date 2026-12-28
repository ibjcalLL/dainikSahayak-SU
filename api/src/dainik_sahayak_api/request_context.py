"""Safe request/correlation identifier policy for shared API middleware."""
from __future__ import annotations

import re
import secrets

_REQUEST_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$", re.ASCII)


def resolve_request_id(candidate: str | None) -> tuple[str, bool]:
    """Return (request_id, generated); malformed caller input is never reflected."""
    if isinstance(candidate, str) and _REQUEST_ID.fullmatch(candidate):
        return candidate, False
    return secrets.token_hex(16), True
