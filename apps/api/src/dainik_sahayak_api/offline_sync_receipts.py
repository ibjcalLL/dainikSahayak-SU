"""Durable, principal-scoped offline sync receipt persistence."""
from __future__ import annotations
import hashlib, json, math, re, unicodedata, uuid
from dataclasses import dataclass
from typing import Literal
from sqlalchemy import text
from sqlalchemy.engine import Engine
SyncOutcome = Literal["accepted", "rejected", "conflict"]
_MODULE_CODE = re.compile(r"^[A-Za-z0-9_-]{2,64}$", re.ASCII)
_MAX_PAYLOAD_BYTES = 1_048_576
class OfflineSyncReceiptConflict(ValueError):
    """An operation identifier was reused with a different payload."""
@dataclass(frozen=True, slots=True)
class OfflineSyncReceiptResult:
    receipt_id: uuid.UUID
    payload_sha256: str
    outcome: SyncOutcome
    duplicate: bool
def _validate_json_value(value: object, depth: int = 0, budget: list[int] | None = None) -> None:
    if budget is None:
        budget = [0]
    budget[0] += 1
    if budget[0] > 20_000: raise ValueError("sync payload exceeds the permitted total item count")
    if depth > 16: raise ValueError("sync payload nesting exceeds the permitted depth")
    if value is None or type(value) in {str, bool, int}: return
    if type(value) is float:
        if not math.isfinite(value): raise ValueError("sync payload numbers must be finite")
        return
    if type(value) is list:
        if len(value) > 10000: raise ValueError("sync payload array is too large")
        for item in value: _validate_json_value(item, depth + 1, budget)
        return
    if type(value) is dict:
        if len(value) > 10000 or any(type(key) is not str for key in value): raise ValueError("sync payload object keys must be bounded strings")
        for key, item in value.items():
            if any(unicodedata.category(char) in {"Cc", "Cf", "Cs"} for char in key):
                raise ValueError("sync payload object keys cannot contain control or invisible formatting characters")
            _validate_json_value(item, depth + 1, budget)
        return
    raise ValueError("sync payload must contain only JSON values")
def canonical_sync_payload_sha256(payload: object) -> str:
    if type(payload) is not dict: raise ValueError("sync payload must be a JSON object")
    _validate_json_value(payload)
    try:
        canonical = json.dumps(payload, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    except (TypeError, ValueError, UnicodeEncodeError, RecursionError) as error:
        raise ValueError("sync payload must contain only valid JSON values") from error
    if len(canonical) > _MAX_PAYLOAD_BYTES: raise ValueError("sync payload exceeds the permitted size")
    return hashlib.sha256(canonical).hexdigest()
def record_offline_sync_receipt(engine: Engine, *, user_id: uuid.UUID, operation_id: uuid.UUID,
                                module_code: str, payload: object, outcome: SyncOutcome) -> OfflineSyncReceiptResult:
    """Insert once per user/operation; identical retries return the original receipt."""
    if not isinstance(user_id, uuid.UUID) or not isinstance(operation_id, uuid.UUID):
        raise ValueError("sync receipt identifiers must be UUID values")
    if not isinstance(module_code, str) or not _MODULE_CODE.fullmatch(module_code):
        raise ValueError("module_code is invalid")
    if not isinstance(outcome, str) or outcome not in {"accepted", "rejected", "conflict"}:
        raise ValueError("sync receipt outcome is invalid")
    digest = canonical_sync_payload_sha256(payload)
    receipt_id = uuid.uuid4()
    parameters = {"id": str(receipt_id), "user_id": str(user_id), "operation_id": str(operation_id),
                  "module_code": module_code, "payload_sha256": digest, "outcome": outcome}
    with engine.begin() as connection:
        inserted = connection.execute(text(
            "INSERT INTO offline_sync_receipts (id, user_id, operation_id, module_code, payload_sha256, outcome) "
            "VALUES (:id, :user_id, :operation_id, :module_code, :payload_sha256, :outcome) "
            "ON CONFLICT (user_id, operation_id) DO NOTHING RETURNING id, payload_sha256, outcome"
        ), parameters).mappings().first()
        if inserted is not None:
            return OfflineSyncReceiptResult(uuid.UUID(str(inserted["id"])), str(inserted["payload_sha256"]).strip(), inserted["outcome"], False)
        existing = connection.execute(text(
            "SELECT id, module_code, payload_sha256, outcome FROM offline_sync_receipts "
            "WHERE user_id = :user_id AND operation_id = :operation_id"
        ), {"user_id": str(user_id), "operation_id": str(operation_id)}).mappings().one_or_none()
        if existing is None: raise RuntimeError("offline sync receipt conflict could not be resolved")
        existing_digest = str(existing["payload_sha256"]).strip()
        if existing_digest != digest or existing["module_code"] != module_code:
            raise OfflineSyncReceiptConflict("operation identifier was reused with different operation content")
        return OfflineSyncReceiptResult(uuid.UUID(str(existing["id"])), existing_digest, existing["outcome"], True)
