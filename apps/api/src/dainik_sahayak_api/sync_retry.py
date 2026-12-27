"""Bounded retry scheduling policy for offline-first sync workers."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RetryPolicy:
    max_attempts: int = 8
    base_delay_seconds: int = 2
    max_delay_seconds: int = 300

    def __post_init__(self) -> None:
        values = (self.max_attempts, self.base_delay_seconds, self.max_delay_seconds)
        if any(isinstance(value, bool) or not isinstance(value, int) for value in values):
            raise TypeError("retry policy values must be integers")
        if not 1 <= self.max_attempts <= 20:
            raise ValueError("max_attempts must be between 1 and 20")
        if not 1 <= self.base_delay_seconds <= 3600:
            raise ValueError("base_delay_seconds must be between 1 and 3600")
        if not self.base_delay_seconds <= self.max_delay_seconds <= 86400:
            raise ValueError("max_delay_seconds must be between base delay and 86400")


def retry_delay_seconds(attempt_number: int, policy: RetryPolicy = RetryPolicy()) -> int | None:
    """Return the capped delay after a failed attempt, or None when exhausted."""
    if isinstance(attempt_number, bool) or not isinstance(attempt_number, int):
        raise TypeError("attempt_number must be an integer")
    if attempt_number < 1:
        raise ValueError("attempt_number must be positive")
    if attempt_number >= policy.max_attempts:
        return None
    exponent = min(attempt_number - 1, 30)
    return min(policy.base_delay_seconds * (2 ** exponent), policy.max_delay_seconds)
