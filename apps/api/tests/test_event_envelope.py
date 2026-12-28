from datetime import datetime, timezone
from uuid import uuid4
import pytest
from dainik_sahayak_api.event_envelope import create_platform_event

def event(**changes):
    data = dict(event_id=uuid4(), event_type="document.created", schema_version=1,
                producer="document_service", occurred_at=datetime(2026,12,28,tzinfo=timezone.utc),
                payload={"document_id":"doc-1"})
    data.update(changes)
    return create_platform_event(**data)

def test_event_payload_is_read_only():
    result = event()
    with pytest.raises(TypeError):
        result.payload["document_id"] = "changed"

def test_nested_payload_is_deeply_immutable_and_detached():
    source = {"nested":{"labels":["new","review"]}}
    result = event(payload=source)
    source["nested"]["labels"].append("changed")
    assert result.payload["nested"]["labels"] == ("new","review")
    with pytest.raises(TypeError):
        result.payload["nested"]["status"] = "bad"
    with pytest.raises(AttributeError):
        result.payload["nested"]["labels"].append("bad")

@pytest.mark.parametrize("payload", [
    {"v":float("nan")}, {"v":float("inf")}, {1:"bad"}, {"v":"x"*4097},
    {"v":[[[[[[[[[0]]]]]]]]]}, {"v":list(range(101))}, {"v":object()},
])
def test_nested_payload_rejects_invalid_or_unbounded_json(payload):
    with pytest.raises(ValueError):
        event(payload=payload)

@pytest.mark.parametrize("changes", [
    {"event_id": "not-a-uuid"}, {"event_type": "Document Created"},
    {"schema_version": 0}, {"schema_version": True}, {"producer": "Bad Producer"},
    {"occurred_at": datetime(2026, 12, 28)}, {"payload": []},
    {"payload": {"x" * 81: "value"}}, {"payload": {"bad": object()}},
])
def test_event_envelope_rejects_invalid_fields(changes):
    with pytest.raises(ValueError):
        event(**changes)


@pytest.mark.parametrize("key", ["bad" + chr(10) + "key", "bad" + chr(0) + "key", "bad" + chr(0x202E) + "key", "bad" + chr(0xD800) + "key"])
def test_event_payload_rejects_unsafe_object_keys(key):
    with pytest.raises(ValueError, match="control or formatting"):
        event(payload={key: "value"})


def test_event_payload_rejects_unpaired_unicode_surrogate_values():
    with pytest.raises(ValueError, match="invalid Unicode surrogates"):
        event(payload={"description": "invalid" + chr(0xD800)})


def test_event_payload_rejects_canonically_equivalent_object_keys():
    with pytest.raises(ValueError, match="duplicate Unicode-normalized"):
        event(payload={"Café": "first", "Cafe\u0301": "second"})


@pytest.mark.parametrize("value", [2**63, -(2**63)-1])
def test_event_payload_rejects_unbounded_integer_values(value):
    with pytest.raises(ValueError, match="signed 64-bit"):
        event(payload={"count": value})


@pytest.mark.parametrize("value", ["line\nbreak", "hidden\u202evalue"])
def test_event_payload_rejects_control_formatting_and_surrogate_string_values(value):
    with pytest.raises(ValueError, match="control or formatting"):
        event(payload={"description": value})


def test_event_payload_preserves_indic_joiners_in_string_values():
    result = event(payload={"description": "কর্মী\u200dপরীক্ষা"})
    assert result.payload["description"] == "কর্মী\u200dপরীক্ষা"


def test_event_payload_keys_are_bounded_by_utf8_bytes():
    # 65 emoji are 65 code points but 260 UTF-8 bytes, exceeding the 256-byte ceiling.
    payload = {"😀" * 65: "value"}
    with pytest.raises(ValueError, match="bounded non-empty strings"):
        create_platform_event(
            event_id=uuid4(), event_type="record.created", schema_version=1,
            producer="test", occurred_at=datetime(2026, 12, 28, tzinfo=timezone.utc), payload=payload,
        )


def test_event_payload_keys_at_utf8_byte_ceiling_are_accepted():
    # 64 emoji encode to exactly 256 UTF-8 bytes and remain within the character limit.
    payload = {"😀" * 64: "value"}
    result = event(payload=payload)
    assert result.payload["😀" * 64] == "value"


def test_event_payload_enforces_a_total_nested_item_budget():
    payload = {"items": [{"values": list(range(100))} for _ in range(100)]}
    with pytest.raises(ValueError, match="total item count"):
        event(payload=payload)
