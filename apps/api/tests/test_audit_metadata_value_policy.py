import pytest

from dainik_sahayak_api.audit_safety import sanitize_audit_metadata


@pytest.mark.parametrize("value", [
    "person@example.com",
    "Asha Das",
    "Call customer about the case",
    "1234567890",
    "masked account ****1234",
    "https://example.com/path?token=secret",
])
def test_audit_allowlisted_values_reject_free_text_and_personal_data(value):
    with pytest.raises(ValueError, match="machine-readable tokens"):
        sanitize_audit_metadata({"reason_code": value})


@pytest.mark.parametrize("value", ["request-123", "session_revoked", "auth.password", "api:v1", "mod_03"])
def test_audit_allowlisted_values_accept_bounded_machine_tokens(value):
    assert sanitize_audit_metadata({"reason_code": value}) == {"reason_code": value}
