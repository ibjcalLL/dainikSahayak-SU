from datetime import datetime, timedelta, timezone

import pytest

from dainik_sahayak_api.credential_policy import (
    CredentialState,
    LockoutPolicy,
    is_login_allowed,
    record_failed_login,
    record_successful_login,
)


NOW = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)


def test_lockout_starts_at_configured_failure_threshold():
    state = CredentialState()
    for _ in range(4):
        state = record_failed_login(state, now=NOW)
    assert state.failed_attempts == 4
    assert state.locked_until is None
    state = record_failed_login(state, now=NOW)
    assert state.failed_attempts == 5
    assert state.locked_until == NOW + timedelta(minutes=15)
    assert not is_login_allowed(state, now=NOW)


def test_attempts_during_lockout_do_not_extend_lock_or_increment_counter():
    state = CredentialState(5, NOW + timedelta(minutes=15))
    assert record_failed_login(state, now=NOW) == state


def test_login_is_allowed_at_exact_lock_expiry():
    state = CredentialState(5, NOW + timedelta(minutes=15))
    assert is_login_allowed(state, now=NOW + timedelta(minutes=15))


def test_expired_lock_allows_new_failure_window():
    state = CredentialState(5, NOW)
    updated = record_failed_login(state, now=NOW + timedelta(seconds=1))
    assert updated.failed_attempts == 6
    assert updated.locked_until == NOW + timedelta(seconds=1) + timedelta(minutes=15)


def test_successful_login_resets_lockout_state():
    assert record_successful_login(CredentialState(7, NOW + timedelta(minutes=2))) == CredentialState()


def test_policy_rejects_unbounded_values():
    with pytest.raises(ValueError):
        LockoutPolicy(max_failed_attempts=0)
    with pytest.raises(ValueError):
        LockoutPolicy(lock_duration=timedelta(days=2))


def test_naive_time_fails_closed_for_login_check():
    assert not is_login_allowed(CredentialState(), now=datetime(2026, 12, 28, 12))


@pytest.mark.parametrize("attempts", [-1, True, False, 1.5, "2"])
def test_credential_state_rejects_non_integer_or_negative_failure_counters(attempts):
    with pytest.raises(ValueError, match="non-negative integer"):
        CredentialState(failed_attempts=attempts)


@pytest.mark.parametrize("kwargs", [
    {"max_failed_attempts": True}, {"max_failed_attempts": 2.5},
    {"max_failed_attempts": "5"}, {"lock_duration": 900},
])
def test_lockout_policy_rejects_wrong_configuration_types(kwargs):
    with pytest.raises(ValueError):
        LockoutPolicy(**kwargs)
