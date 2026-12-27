"""Safe idempotency-key validation and scope-separated fingerprints."""
from __future__ import annotations

import hashlib
import re

_KEY_PATTERN = re.compile(r"^[A-Za-z0-9._~-]{16,128}$", re.ASCII)
_OPERATION_PATTERN = re.compile(r"^[a-z][a-z0-9_.:-]{1,95}$", re.ASCII)


def validate_idempotency_key(value: str) -> str:
    """Return a validated opaque key; never normalize or silently repair it."""
    if not isinstance(value, str) or not _KEY_PATTERN.fullmatch(value):
        raise ValueError("Idempotency key must be 16–128 safe ASCII characters")
    return value


def idempotency_fingerprint(principal_id: str, operation: str, key: str) -> str:
    """Return a deterministic digest isolated to one principal and operation."""
    if not isinstance(principal_id, str) or not principal_id or len(principal_id) > 128:
        raise ValueError("principal_id must be a non-empty bounded string")
    if not _OPERATION_PATTERN.fullmatch(operation) if isinstance(operation, str) else True:
        raise ValueError("operation must be a bounded lowercase operation code")
    validated_key = validate_idempotency_key(key)
    digest = hashlib.sha256()
    digest.update(b"dainik-sahayak:idempotency:v1\0")
    for component in (principal_id, operation, validated_key):
        encoded = component.encode("utf-8")
        digest.update(len(encoded).to_bytes(4, "big"))
        digest.update(encoded)
    return digest.hexdigest()
