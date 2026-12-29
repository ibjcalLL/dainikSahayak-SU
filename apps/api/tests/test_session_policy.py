from datetime import datetime, timedelta, timezone

import pytest

from dainik_sahayak_api.session_policy import SessionPolicy, is_session_active, session_expiry


NOW = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)


def active(**overrides):
    values = {
        "created_at": NOW - timedelta(minutes=5),
        "expires_at": NOW + timedelta(hours=1),
        "last_seen_at": NOW - timedelta(minutes=2),
        "revoked_at": None,
        "now": NOW,
    }
    values.update(overrides)
    return is_session_active(**values)


def test_session_expiry_uses_absolute_lifetime():
    assert session_expiry(NOW) == NOW + timedelta(hours=12)


def test_active_session_within_absolute_and_idle_bounds_is_accepted():
    assert active()


@pytest.mark.parametrize("changes", [
    {"revoked_at": NOW - timedelta(seconds=1)},
    {"expires_at": NOW},
    {"created_at": NOW + timedelta(seconds=1)},
    {"last_seen_at": NOW + timedelta(seconds=1)},
    {"last_seen_at": NOW - timedelta(minutes=31)},
    {"expires_at": NOW + timedelta(days=2)},
])
def test_revoked_expired_future_idle_or_overlong_session_is_rejected(changes):
    assert not active(**changes)


def test_idle_limit_applies_when_last_seen_is_absent():
    assert not active(last_seen_at=None, created_at=NOW - timedelta(minutes=31))


def test_naive_timestamps_fail_closed():
    assert not active(now=datetime(2026, 12, 28, 12))


def test_policy_rejects_invalid_lifetime_relationships():
    with pytest.raises(ValueError):
        SessionPolicy(absolute_lifetime=timedelta(minutes=1), idle_lifetime=timedelta(minutes=2))
    with pytest.raises(ValueError):
        SessionPolicy(absolute_lifetime=timedelta(0), idle_lifetime=timedelta(minutes=1))


@pytest.mark.parametrize("kwargs", [
    {"absolute_lifetime": 3600},
    {"idle_lifetime": 30},
    {"absolute_lifetime": None},
    {"idle_lifetime": True},
])
def test_policy_rejects_non_timedelta_lifetime_types(kwargs):
    with pytest.raises(ValueError, match="timedeltas"):
        SessionPolicy(**kwargs)


def test_session_helpers_fail_closed_for_invalid_policy_objects():
    with pytest.raises(ValueError, match="SessionPolicy"):
        session_expiry(NOW, policy=None)
    assert not is_session_active(
        created_at=NOW - timedelta(minutes=1),
        expires_at=NOW + timedelta(hours=1),
        last_seen_at=NOW,
        revoked_at=None,
        now=NOW,
        policy=None,
    )


def test_session_is_rejected_at_exact_idle_lifetime_boundary():
    assert not active(last_seen_at=NOW - timedelta(minutes=30))


def test_session_is_rejected_at_exact_absolute_expiry_boundary():
    created = NOW - timedelta(hours=12)
    assert not active(created_at=created, expires_at=NOW, last_seen_at=NOW)


def test_session_expiry_is_exactly_twelve_hours_after_creation():
    created = NOW - timedelta(minutes=1)
    assert session_expiry(created) == created + timedelta(hours=12)
