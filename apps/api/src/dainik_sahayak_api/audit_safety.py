"""Minimise metadata before it is attached to security audit events."""
from __future__ import annotations

import re
import unicodedata
from collections.abc import Mapping

_ALLOWED_FIELDS = frozenset({"request_id", "correlation_id", "action_code", "outcome", "reason_code", "auth_method", "policy_version", "source"})
_SENSITIVE_KEY = re.compile(r"(?:password|passwd|secret|token|otp|cookie|authorization|email|phone|address|document|credential|private[_-]?key)", re.I)
_SAFE_VALUE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}$", re.ASCII)
_MAX_VALUE_LENGTH = 128
_FORBIDDEN_CATEGORIES = frozenset({"Cc", "Cf", "Cs", "Zl", "Zp"})


def sanitize_audit_metadata(metadata: Mapping[str, object]) -> dict[str, str]:
    """Return only reviewed, bounded, non-free-text audit tokens.

    Allowlisted field names alone are insufficient: values must also be
    machine-readable codes so callers cannot smuggle names, email addresses,
    free-form notes or document content into audit metadata.
    """
    if not isinstance(metadata, Mapping):
        raise ValueError("Audit metadata must be a mapping")
    if len(metadata) > 64:
        raise ValueError("Audit metadata exceeds the permitted field count")
    safe: dict[str, str] = {}
    for raw_key, raw_value in metadata.items():
        if not isinstance(raw_key, str):
            raise ValueError("Audit metadata keys must be strings")
        if any(unicodedata.category(char) in _FORBIDDEN_CATEGORIES for char in raw_key):
            raise ValueError("Audit metadata keys cannot contain control or invisible formatting characters")
        key = raw_key.strip().casefold()
        if _SENSITIVE_KEY.search(key):
            raise ValueError("Sensitive audit metadata keys are prohibited")
        if key not in _ALLOWED_FIELDS:
            continue
        if not isinstance(raw_value, str):
            raise ValueError("Audit metadata values must be strings")
        value = unicodedata.normalize("NFC", raw_value).strip()
        if not value:
            raise ValueError("Audit metadata values must not be blank")
        if any(unicodedata.category(char) in _FORBIDDEN_CATEGORIES for char in value):
            raise ValueError("Audit metadata cannot contain control or invisible formatting characters")
        if len(value) > _MAX_VALUE_LENGTH:
            raise ValueError("Audit metadata value exceeds the length limit")
        if value.isdigit() or not _SAFE_VALUE.fullmatch(value):
            raise ValueError("Audit metadata values must be bounded machine-readable tokens")
        if key in safe:
            raise ValueError("Audit metadata contains duplicate normalized field names")
        safe[key] = value
    return safe
