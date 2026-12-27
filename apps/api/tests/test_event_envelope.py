from datetime import datetime, timezone
from uuid import uuid4

import pytest

from dainik_sahayak_api.event_envelope import create_platform_event


def event(**overrides):
    values = {
        "event_id": uuid4(),
        "event_type": "document.created",
        "schema_version": 1,
        "producer": "document_service",
        "occurred_at": datetime(2026, 12, 28, tzinfo=timezone.utc),
        "payload": {"document_id": "doc-1"},
    }
    values.update(overrides)
    return create_platform_event(**values)


def test_event_envelope_is_validated_and_payload_is_read_only():
    result = event()
    assert result.event_type == "document.created"
    with pytest.raises(TypeError):
        result.payload["document_id"] = "changed"


@pytest.mark.parametrize("changes", [
    {"event_id": "not-a-uuid"},
    {"event_type": "Document Created"},
    {"schema_version": 0},
    {"schema_version": True},
    {"producer": "Bad Producer"},
    {"occurred_at": datetime(2026, 12, 28)},
    {"payload": []},
    {"payload": {"x" * 81: "value"}},
    {"payload": {"bad": object()}},
])
def test_event_envelope_rejects_invalid_fields(changes):
    with pytest.raises(ValueError):
        event(**changes)


def test_event_envelope_copies_caller_payload():
    payload = {"status": "created"}
    result = event(payload=payload)
    payload["status"] = "mutated"
    assert result.payload["status"] == "created"
