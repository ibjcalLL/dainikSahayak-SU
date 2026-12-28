"""Safe idempotency-key validation and request-bound fingerprints."""
from __future__ import annotations
import hashlib, json, math, re, unicodedata
from collections.abc import Mapping
_KEY_PATTERN = re.compile(r"^[A-Za-z0-9._~-]{16,128}$", re.ASCII)
_OPERATION_PATTERN = re.compile(r"^[a-z][a-z0-9_.:-]{1,95}$", re.ASCII)
_MAX_PAYLOAD = 1_048_576

def validate_idempotency_key(value: str) -> str:
    if not isinstance(value, str) or not _KEY_PATTERN.fullmatch(value):
        raise ValueError("Idempotency key must be 16–128 safe ASCII characters")
    return value

def _validate_principal_id(principal_id: str) -> str:
    if not isinstance(principal_id, str) or not principal_id or len(principal_id) > 128:
        raise ValueError("principal_id must be a non-empty bounded string")
    normalized = unicodedata.normalize("NFC", principal_id)
    if any(unicodedata.category(char) in {"Cc", "Cf", "Cs"} for char in normalized):
        raise ValueError("principal_id cannot contain control or invisible formatting characters")
    if len(normalized.encode("utf-8")) > 512:
        raise ValueError("principal_id exceeds the UTF-8 byte limit")
    return normalized

def idempotency_fingerprint(principal_id: str, operation: str, key: str) -> str:
    principal = _validate_principal_id(principal_id)
    if not isinstance(operation, str) or not _OPERATION_PATTERN.fullmatch(operation) or any(unicodedata.category(char) in {"Cc", "Cf", "Cs"} for char in operation):
        raise ValueError("operation must be a bounded lowercase operation code")
    validated_key = validate_idempotency_key(key)
    digest = hashlib.sha256()
    digest.update(b"dainik-sahayak:idempotency:v1\\0")
    for component in (principal, operation, validated_key):
        encoded = component.encode("utf-8")
        digest.update(len(encoded).to_bytes(4, "big"))
        digest.update(encoded)
    return digest.hexdigest()

def _validate_json(value: object, depth: int = 0, budget: list[int] | None = None) -> None:
    if budget is None:
        budget = [0]
    budget[0] += 1
    if budget[0] > 20_000:
        raise ValueError("request payload exceeds the permitted total item count")
    if depth > 16:
        raise ValueError("request payload nesting exceeds the permitted depth")
    if isinstance(value, str):
        if len(value) > 65536:
            raise ValueError("request payload string exceeds the permitted length")
        if any(unicodedata.category(char) == "Cs" for char in value):
            raise ValueError("request payload strings cannot contain invalid Unicode surrogates")
        return
    if value is None or isinstance(value, (bool, int)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("request payload numbers must be finite")
        return
    if isinstance(value, list):
        if len(value) > 10000:
            raise ValueError("request payload array is too large")
        for item in value: _validate_json(item, depth + 1, budget)
        return
    if isinstance(value, Mapping):
        if len(value) > 10000 or any(not isinstance(key, str) for key in value):
            raise ValueError("request payload object keys must be bounded strings")
        normalized_keys: set[str] = set()
        for key, item in value.items():
            normalized_key = unicodedata.normalize("NFC", key)
            if normalized_key in normalized_keys:
                raise ValueError("request payload object keys contain duplicate Unicode-normalized names")
            normalized_keys.add(normalized_key)
            if any(unicodedata.category(char) in {"Cc", "Cf", "Cs"} for char in key):
                raise ValueError("request payload object keys cannot contain control or invisible formatting characters")
            _validate_json(item, depth + 1, budget)
        return
    raise ValueError("request payload must contain only JSON values")

def idempotency_request_fingerprint(principal_id: str, operation: str, key: str,
                                    request_payload: object) -> str:
    _validate_json(request_payload)
    try:
        canonical = json.dumps(request_payload, ensure_ascii=False, allow_nan=False,
                               sort_keys=True, separators=(",", ":")).encode("utf-8")
    except (TypeError, ValueError, UnicodeEncodeError) as error:
        raise ValueError("request payload cannot be canonically encoded") from error
    if len(canonical) > _MAX_PAYLOAD:
        raise ValueError("request payload exceeds the permitted size")
    scope = bytes.fromhex(idempotency_fingerprint(principal_id, operation, key))
    digest = hashlib.sha256()
    digest.update(b"dainik-sahayak:idempotency-request:v1\\0")
    digest.update(scope)
    digest.update(len(canonical).to_bytes(8, "big"))
    digest.update(canonical)
    return digest.hexdigest()
