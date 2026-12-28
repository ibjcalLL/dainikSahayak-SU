import uuid

import pytest
from sqlalchemy import create_engine, text

from dainik_sahayak_api.offline_sync_receipts import (
    OfflineSyncReceiptConflict,
    canonical_sync_payload_sha256,
    record_offline_sync_receipt,
)


@pytest.fixture
def receipt_engine():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    with engine.begin() as connection:
        connection.execute(text("CREATE TABLE offline_sync_receipts ("
            "id TEXT PRIMARY KEY, user_id TEXT NOT NULL, operation_id TEXT NOT NULL, "
            "module_code TEXT NOT NULL, payload_sha256 CHAR(64) NOT NULL, outcome TEXT NOT NULL, "
            "received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, "
            "UNIQUE (user_id, operation_id))"))
    yield engine
    engine.dispose()


def test_receipt_is_persisted_once_and_identical_retry_returns_original(receipt_engine):
    user_id, operation_id = uuid.uuid4(), uuid.uuid4()
    first = record_offline_sync_receipt(
        receipt_engine, user_id=user_id, operation_id=operation_id,
        module_code="mod_01", payload={"title": "leave", "days": 2}, outcome="accepted",
    )
    replay = record_offline_sync_receipt(
        receipt_engine, user_id=user_id, operation_id=operation_id,
        module_code="mod_01", payload={"days": 2, "title": "leave"}, outcome="accepted",
    )
    assert not first.duplicate
    assert replay.duplicate
    assert replay.receipt_id == first.receipt_id
    assert replay.payload_sha256 == first.payload_sha256
    assert replay.outcome == "accepted"


def test_reusing_operation_id_with_different_payload_is_a_conflict(receipt_engine):
    user_id, operation_id = uuid.uuid4(), uuid.uuid4()
    record_offline_sync_receipt(
        receipt_engine, user_id=user_id, operation_id=operation_id,
        module_code="mod_01", payload={"days": 2}, outcome="accepted",
    )
    with pytest.raises(OfflineSyncReceiptConflict):
        record_offline_sync_receipt(
            receipt_engine, user_id=user_id, operation_id=operation_id,
            module_code="mod_01", payload={"days": 3}, outcome="accepted",
        )


def test_operation_ids_are_scoped_to_the_authenticated_user(receipt_engine):
    operation_id = uuid.uuid4()
    first = record_offline_sync_receipt(
        receipt_engine, user_id=uuid.uuid4(), operation_id=operation_id,
        module_code="mod_01", payload={"value": 1}, outcome="accepted",
    )
    second = record_offline_sync_receipt(
        receipt_engine, user_id=uuid.uuid4(), operation_id=operation_id,
        module_code="mod_01", payload={"value": 1}, outcome="accepted",
    )
    assert first.receipt_id != second.receipt_id
    assert not first.duplicate and not second.duplicate


def test_payload_digest_is_canonical_and_rejects_non_json_or_oversized_values():
    assert canonical_sync_payload_sha256({"b": 2, "a": 1}) == canonical_sync_payload_sha256({"a": 1, "b": 2})
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({"not_finite": float("nan")})
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({1: "non-string key"})
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({"nested": {1: "non-string key"}})
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({"tuple": (1, 2)})
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({"large": "x" * 1_048_577})


@pytest.mark.parametrize("kwargs", [
    {"module_code": " "},
    {"module_code": "x" * 65},
    {"outcome": "duplicate"},
    {"user_id": "not-a-uuid"},
    {"operation_id": "not-a-uuid"},
])
def test_receipt_rejects_invalid_metadata(receipt_engine, kwargs):
    values = {
        "user_id": uuid.uuid4(), "operation_id": uuid.uuid4(),
        "module_code": "mod_01", "payload": {"safe": True}, "outcome": "accepted",
    }
    values.update(kwargs)
    with pytest.raises(ValueError):
        record_offline_sync_receipt(receipt_engine, **values)


def test_operation_id_cannot_be_reused_for_a_different_module(receipt_engine):
    user_id, operation_id = uuid.uuid4(), uuid.uuid4()
    record_offline_sync_receipt(
        receipt_engine, user_id=user_id, operation_id=operation_id,
        module_code="mod_01", payload={"same": True}, outcome="accepted",
    )
    with pytest.raises(OfflineSyncReceiptConflict):
        record_offline_sync_receipt(
            receipt_engine, user_id=user_id, operation_id=operation_id,
            module_code="mod_02", payload={"same": True}, outcome="accepted",
        )


@pytest.mark.parametrize("outcome", [None, 1, [], {}, True])
def test_receipt_rejects_non_string_outcome_without_type_error(receipt_engine, outcome):
    with pytest.raises(ValueError, match="outcome"):
        record_offline_sync_receipt(receipt_engine, user_id=uuid.uuid4(), operation_id=uuid.uuid4(),
            module_code="mod_01", payload={"ok": True}, outcome=outcome)


@pytest.mark.parametrize("key", ["bad" + chr(10) + "key", "zero" + chr(0x200B) + "width", "surrogate" + chr(0xD800)])
def test_payload_digest_rejects_unsafe_unicode_object_keys(key):
    with pytest.raises(ValueError, match="object keys cannot contain"):
        canonical_sync_payload_sha256({key: "value"})


def test_payload_digest_rejects_unpaired_surrogate_string_values():
    with pytest.raises(ValueError):
        canonical_sync_payload_sha256({"value": "bad" + chr(0xD800)})


def test_sync_payload_rejects_excessive_aggregate_json_items():
    payload = {"items": [{"values": list(range(200))} for _ in range(100)]}
    with pytest.raises(ValueError, match="total item count"):
        canonical_sync_payload_sha256(payload)
