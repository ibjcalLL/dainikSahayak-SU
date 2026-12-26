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
    assert password_hash.startswith("$argon2")
    assert verify_password(password, password_hash)
    assert not verify_password("wrong-password", password_hash)


def test_password_policy_rejects_short_passwords():
    import pytest

    with pytest.raises(ValueError):
        hash_password("short")


def test_session_tokens_are_random_and_only_digest_is_persisted():
    first = issue_session_token()
    second = issue_session_token()
    assert first != second
    assert len(hash_session_token(first)) == 64
    assert hash_session_token(first) != first
