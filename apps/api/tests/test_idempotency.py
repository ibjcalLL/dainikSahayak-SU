import pytest
from dainik_sahayak_api.idempotency import idempotency_fingerprint, idempotency_request_fingerprint, validate_idempotency_key

def test_valid_idempotency_key_is_preserved():
    assert validate_idempotency_key("request-key-12345") == "request-key-12345"

@pytest.mark.parametrize("key", ["", "short", "has space", "x"*129, "বাংলা-key"])
def test_invalid_idempotency_key_is_rejected(key):
    with pytest.raises(ValueError): validate_idempotency_key(key)

def test_fingerprint_is_deterministic_and_scoped():
    key="request-key-12345"
    value=idempotency_fingerprint("user-1","leave.create",key)
    assert value == idempotency_fingerprint("user-1","leave.create",key)
    assert value != idempotency_fingerprint("user-2","leave.create",key)

def test_request_fingerprint_canonicalizes_object_key_order():
    key="request-key-12345"
    a=idempotency_request_fingerprint("user-1","leave.create",key,{"b":2,"a":1})
    b=idempotency_request_fingerprint("user-1","leave.create",key,{"a":1,"b":2})
    assert a == b

def test_request_fingerprint_changes_when_payload_changes():
    key="request-key-12345"
    a=idempotency_request_fingerprint("user-1","leave.create",key,{"days":2})
    b=idempotency_request_fingerprint("user-1","leave.create",key,{"days":3})
    assert a != b

@pytest.mark.parametrize("payload", [{"v":float("nan")},{"v":object()},{1:"bad"},{"v":"x"*1048577}])
def test_request_fingerprint_rejects_invalid_or_oversized_json(payload):
    with pytest.raises(ValueError):
        idempotency_request_fingerprint("user-1","leave.create","request-key-12345",payload)

@pytest.mark.parametrize("principal,operation,key", [
    ("", "leave.create", "request-key-12345"),
    ("x" * 129, "leave.create", "request-key-12345"),
    ("user-1", "Leave.Create", "request-key-12345"),
    ("user-1", "x", "request-key-12345"),
])
def test_invalid_fingerprint_scope_is_rejected(principal, operation, key):
    with pytest.raises(ValueError):
        idempotency_fingerprint(principal, operation, key)


@pytest.mark.parametrize("principal", ["user\u202eadmin", "user\u200bname", "user\nname"])
def test_principal_scope_rejects_invisible_or_control_characters(principal):
    with pytest.raises(ValueError, match="principal_id"):
        idempotency_fingerprint(principal, "leave.create", "request-key-12345")


def test_principal_scope_normalizes_unicode_before_fingerprinting():
    composed = idempotency_fingerprint("caf\u00e9-user", "leave.create", "request-key-12345")
    decomposed = idempotency_fingerprint("cafe\u0301-user", "leave.create", "request-key-12345")
    assert composed == decomposed


@pytest.mark.parametrize("operation", ["leave.create\u200b", "leave.\u202ecreate", "leave.create\n"])
def test_operation_scope_rejects_invisible_or_control_characters(operation):
    with pytest.raises(ValueError, match="operation"):
        idempotency_fingerprint("user-1", operation, "request-key-12345")


@pytest.mark.parametrize("key", ["bad\nkey", "zero\u200bwidth", "hidden\u202evalue"])
def test_request_fingerprint_rejects_unsafe_unicode_in_object_keys(key):
    with pytest.raises(ValueError, match="object keys cannot contain"):
        idempotency_request_fingerprint("user-1", "leave.create", "request-key-12345", {key: "value"})


def test_idempotency_key_rejects_unpaired_surrogate_values():
    with pytest.raises(ValueError):
        validate_idempotency_key("request-" + chr(0xD800) + "-key")



def test_request_fingerprint_rejects_unicode_equivalent_object_keys():
    with pytest.raises(ValueError, match="duplicate Unicode-normalized"):
        idempotency_request_fingerprint(
            "user-1", "leave.create", "request-key-12345",
            {"Café": "first", "Cafe" + chr(0x0301): "second"},
        )


@pytest.mark.parametrize("value", ["x" * 65537, "invalid" + chr(0xD800)])
def test_request_fingerprint_rejects_oversized_or_surrogate_nested_strings(value):
    with pytest.raises(ValueError):
        idempotency_request_fingerprint("user-1", "leave.create", "request-key-12345", {"nested": {"value": value}})


def test_request_fingerprint_rejects_excessive_aggregate_json_items():
    payload = {"items": [{"values": list(range(200))} for _ in range(100)]}
    with pytest.raises(ValueError, match="total item count"):
        idempotency_request_fingerprint("user-1", "leave.create", "request-key-12345", payload)
