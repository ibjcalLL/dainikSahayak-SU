import pytest

from dainik_sahayak_api.auth import (
    hash_password,
    hash_session_token,
    issue_session_token,
    verify_password,
)


def test_password_hash_verifies_without_storing_plaintext():
    password = "Correct-Horse-Battery-42!"
    password_hash = hash_password(password)
    assert password_hash != password
    assert password_hash.startswith("$argon2id$")
    assert verify_password(password, password_hash)
    assert not verify_password("wrong-password", password_hash)


def test_password_policy_rejects_short_passwords():
    with pytest.raises(ValueError):
        hash_password("short")


def test_password_policy_rejects_oversized_and_non_string_values():
    with pytest.raises(ValueError):
        hash_password("x" * 1025)
    with pytest.raises(ValueError):
        hash_password(None)


def test_malformed_password_hashes_fail_closed():
    assert not verify_password("Correct-Horse-Battery-42!", "not-an-argon2-hash")
    assert not verify_password(None, "$argon2id$invalid")
    assert not verify_password("password", None)


def test_session_tokens_are_random_and_only_digest_is_persisted():
    first = issue_session_token()
    second = issue_session_token()
    assert first != second
    assert len(hash_session_token(first)) == 64
    assert hash_session_token(first) != first


@pytest.mark.parametrize("token", ["", None, "x" * 513])
def test_invalid_session_tokens_are_rejected(token):
    with pytest.raises(ValueError):
        hash_session_token(token)


def test_session_token_with_invalid_unicode_fails_with_stable_value_error():
    with pytest.raises(ValueError, match="Invalid session token"):
        hash_session_token("invalid\ud800token")


def test_password_hash_rejects_invalid_unicode_with_stable_value_error():
    with pytest.raises(ValueError, match="control characters or invisible formatting characters"):
        hash_password("valid-length-\ud800-password")


def test_password_verification_fails_closed_for_invalid_unicode():
    password_hash = hash_password("Correct-Horse-Battery-42!")
    assert not verify_password("invalid-\ud800-password", password_hash)


def test_password_verification_rejects_empty_short_and_oversized_inputs_before_hashing():
    valid_hash = hash_password("Correct-Horse-Battery-42!")
    assert not verify_password("", valid_hash)
    assert not verify_password("short", valid_hash)
    assert not verify_password("x" * 1025, valid_hash)
    assert not verify_password("Correct-Horse-Battery-42!", "x" * 513)


@pytest.mark.parametrize("password", ["valid-length-\n-password", "valid-length-\x00-password"])
def test_password_hash_rejects_control_characters(password):
    with pytest.raises(ValueError, match="control characters"):
        hash_password(password)


def test_password_verification_fails_closed_for_control_characters():
    password_hash = hash_password("Correct-Horse-Battery-42!")
    assert not verify_password("Correct-Horse-\nBattery-42!", password_hash)


@pytest.mark.parametrize("password", ["valid-length-\u202e-password", "valid-length-\u200b-password"])
def test_password_hash_rejects_invisible_formatting_characters(password):
    with pytest.raises(ValueError, match="invisible formatting characters"):
        hash_password(password)


@pytest.mark.parametrize("token", ["short", "token with spaces 123", "token\nwith-control-123", "token/with+unsafe-123"])
def test_session_token_hash_rejects_values_outside_issued_urlsafe_alphabet(token):
    with pytest.raises(ValueError, match="Invalid session token"):
        hash_session_token(token)


def test_issued_session_tokens_have_384_bits_of_urlsafe_entropy():
    import re

    tokens = [issue_session_token() for _ in range(100)]
    assert len(set(tokens)) == 100
    for token in tokens:
        assert len(token) == 64
        assert re.fullmatch(r"[A-Za-z0-9_-]{64}", token)
        digest = hash_session_token(token)
        assert re.fullmatch(r"[0-9a-f]{64}", digest)
        assert digest != token


def test_password_hash_uses_a_fresh_salt_for_identical_passwords():
    password = "Correct-Horse-Battery-42!"
    first_hash = hash_password(password)
    second_hash = hash_password(password)

    assert first_hash != second_hash, "identical passwords must not produce reusable deterministic hashes"
    assert verify_password(password, first_hash)
    assert verify_password(password, second_hash)
    assert not verify_password("different-password-value", first_hash)
