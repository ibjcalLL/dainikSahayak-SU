"""Deterministic account lockout policy for authentication adapters."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass(frozen=True)
class LockoutPolicy:
    max_failed_attempts: int = 5
    lock_duration: timedelta = timedelta(minutes=15)
    def __post_init__(self) -> None:
        if isinstance(self.max_failed_attempts, bool) or not isinstance(self.max_failed_attempts, int):
            raise ValueError("max_failed_attempts must be an integer")
        if not isinstance(self.lock_duration, timedelta):
            raise ValueError("lock_duration must be a timedelta")
        if not 1 <= self.max_failed_attempts <= 20:
            raise ValueError("max_failed_attempts must be between 1 and 20")
        if not timedelta(seconds=1) <= self.lock_duration <= timedelta(hours=24):
            raise ValueError("lock_duration must be between one second and 24 hours")

@dataclass(frozen=True)
class CredentialState:
    failed_attempts: int = 0
    locked_until: datetime | None = None
    def __post_init__(self) -> None:
        if isinstance(self.failed_attempts, bool) or not isinstance(self.failed_attempts, int) or self.failed_attempts < 0:
            raise ValueError("failed_attempts must be a non-negative integer")
        if self.locked_until is not None:
            _require_aware(self.locked_until)

def is_login_allowed(state: CredentialState, *, now: datetime) -> bool:
    if not isinstance(state, CredentialState):
        return False
    try:
        _require_aware(now)
    except ValueError:
        return False
    return state.locked_until is None or now >= state.locked_until

def record_failed_login(state: CredentialState, *, now: datetime, policy: LockoutPolicy = LockoutPolicy()) -> CredentialState:
    if not isinstance(state, CredentialState):
        raise ValueError("state must be a CredentialState")
    if not isinstance(policy, LockoutPolicy):
        raise ValueError("policy must be a LockoutPolicy")
    _require_aware(now)
    if not is_login_allowed(state, now=now):
        return state
    attempts = state.failed_attempts + 1
    if attempts >= policy.max_failed_attempts:
        return CredentialState(attempts, now + policy.lock_duration)
    return CredentialState(attempts, None)

def record_successful_login(state: CredentialState) -> CredentialState:
    """Reset counters only after the password and all required factors verify."""
    if not isinstance(state, CredentialState):
        raise ValueError("state must be a CredentialState")
    return CredentialState()

def _require_aware(value: datetime) -> None:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("Authentication timestamps must be timezone-aware")
