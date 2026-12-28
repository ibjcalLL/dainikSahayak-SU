"""Session lifetime policy helpers; persistence and HTTP integration remain adapters."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class SessionPolicy:
    absolute_lifetime: timedelta = timedelta(hours=12)
    idle_lifetime: timedelta = timedelta(minutes=30)

    def __post_init__(self) -> None:
        if not isinstance(self.absolute_lifetime, timedelta) or not isinstance(self.idle_lifetime, timedelta):
            raise ValueError("Session lifetimes must be timedeltas")
        if self.absolute_lifetime <= timedelta(0) or self.idle_lifetime <= timedelta(0):
            raise ValueError("Session lifetimes must be positive")
        if self.idle_lifetime > self.absolute_lifetime:
            raise ValueError("Idle lifetime cannot exceed absolute lifetime")


def session_expiry(created_at: datetime, policy: SessionPolicy = SessionPolicy()) -> datetime:
    if not isinstance(policy, SessionPolicy):
        raise ValueError("policy must be a SessionPolicy")
    _require_aware(created_at)
    return created_at + policy.absolute_lifetime


def is_session_active(
    *,
    created_at: datetime,
    expires_at: datetime,
    last_seen_at: datetime | None,
    revoked_at: datetime | None,
    now: datetime,
    policy: SessionPolicy = SessionPolicy(),
) -> bool:
    """Fail closed unless the server-side session is within both lifetime bounds."""
    if not isinstance(policy, SessionPolicy):
        return False
    try:
        for value in (created_at, expires_at, now):
            _require_aware(value)
        if last_seen_at is not None:
            _require_aware(last_seen_at)
        if revoked_at is not None:
            _require_aware(revoked_at)
    except (TypeError, ValueError):
        return False
    if revoked_at is not None or created_at > now or expires_at <= now:
        return False
    if expires_at > created_at + policy.absolute_lifetime:
        return False
    if last_seen_at is not None:
        if last_seen_at < created_at or last_seen_at > now:
            return False
        if now - last_seen_at >= policy.idle_lifetime:
            return False
    elif now - created_at >= policy.idle_lifetime:
        return False
    return True


def _require_aware(value: datetime) -> None:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("Session timestamps must be timezone-aware")
