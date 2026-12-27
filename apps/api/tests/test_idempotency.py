import pytest

from dainik_sahayak_api.idempotency import idempotency_fingerprint, validate_idempotency_key


KEY = "client-request-0001"


def test_fingerprint_is_stable_and_does_not_expose_raw_key():
    fingerprint = idempotency_fingerprint("user-1", "payment.create", KEY)
    assert fingerprint == idempotency_fingerprint("user-1", "payment.create", KEY)
    assert len(fingerprint) == 64
    assert KEY not in fingerprint


def test_fingerprint_isolated_by_principal_and_operation():
    baseline = idempotency_fingerprint("user-1", "payment.create", KEY)
    assert baseline != idempotency_fingerprint("user-2", "payment.create", KEY)
    assert baseline != idempotency_fingerprint("user-1", "payment.refund", KEY)


@pytest.mark.parametrize("key", ["", "short", "has spaces 123456", "contains/slash-123", "x" * 129, "unicode-ключ-123"])
def test_invalid_keys_are_rejected(key):
    with pytest.raises(ValueError):
        validate_idempotency_key(key)


@pytest.mark.parametrize("principal,operation,key", [
    ("", "payment.create", KEY),
    ("x" * 129, "payment.create", KEY),
    ("user-1", "Payment.Create", KEY),
    ("user-1", "x", KEY),
    ("user-1", "payment.create", None),
])
def test_invalid_fingerprint_scope_is_rejected(principal, operation, key):
    with pytest.raises(ValueError):
        idempotency_fingerprint(principal, operation, key)
