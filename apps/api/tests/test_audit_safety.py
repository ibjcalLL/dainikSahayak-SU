import pytest

from dainik_sahayak_api.audit_safety import sanitize_audit_metadata


def test_only_allowlisted_metadata_fields_are_retained():
    assert sanitize_audit_metadata({
        "request_id": "req-123",
        "reason_code": "session_revoked",
        "user_agent": "not-approved",
    }) == {"request_id": "req-123", "reason_code": "session_revoked"}


@pytest.mark.parametrize("key", [
    "password", "access_token", "otp_value", "email_address",
    "authorization_header", "private_key_reference",
])
def test_sensitive_metadata_keys_are_rejected(key):
    with pytest.raises(ValueError, match="Sensitive"):
        sanitize_audit_metadata({key: "must-not-be-logged"})


@pytest.mark.parametrize("value", [123, None, {"nested": "value"}, ["secret"]])
def test_non_string_metadata_values_are_rejected(value):
    with pytest.raises(ValueError, match="strings"):
        sanitize_audit_metadata({"reason_code": value})


def test_metadata_machine_tokens_are_trimmed_and_bounded():
    assert sanitize_audit_metadata({"reason_code": "  session_revoked  "}) == {"reason_code": "session_revoked"}
    with pytest.raises(ValueError, match="length"):
        sanitize_audit_metadata({"reason_code": "x" * 129})


def test_control_characters_are_rejected():
    with pytest.raises(ValueError, match="control"):
        sanitize_audit_metadata({"reason_code": "ok\nsecret"})


@pytest.mark.parametrize("value", ["safe\u202ehidden", "line\u2028break", "line\u2029break", "zero\u200bwidth"])
def test_invisible_unicode_formatting_and_line_controls_are_rejected(value):
    with pytest.raises(ValueError, match="invisible formatting"):
        sanitize_audit_metadata({"reason_code": value})


@pytest.mark.parametrize("metadata", [
    {"reason_code": "first", "REASON_CODE": "second"},
    {" action_code ": "create", "ACTION_CODE": "delete"},
])
def test_duplicate_normalized_allowlisted_keys_are_rejected(metadata):
    with pytest.raises(ValueError, match="duplicate normalized"):
        sanitize_audit_metadata(metadata)


@pytest.mark.parametrize("value", ["", "   ", "\t\n"])
def test_allowlisted_audit_metadata_rejects_blank_values(value):
    with pytest.raises(ValueError, match="must not be blank"):
        sanitize_audit_metadata({"reason_code": value})


def test_audit_metadata_rejects_unpaired_surrogate_values():
    with pytest.raises(ValueError):
        sanitize_audit_metadata({"reason_code": "bad" + chr(0xD800)})


@pytest.mark.parametrize("key", ["reason_code\u202e", "reason_code\u200b", "reason_code" + chr(0xD800)])
def test_audit_metadata_rejects_unsafe_unicode_in_keys_even_when_not_allowlisted(key):
    with pytest.raises(ValueError, match="keys cannot contain"):
        sanitize_audit_metadata({key: "value"})


def test_audit_metadata_rejects_oversized_mapping_before_processing():
    metadata = {f"unknown_{index}": "ignored" for index in range(65)}
    with pytest.raises(ValueError, match="field count"):
        sanitize_audit_metadata(metadata)
