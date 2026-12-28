from datetime import datetime, timezone


_ALLOWED = {"scheduled", "delivery_attempted", "delivered", "failed", "unknown", "cancelled"}
_TRANSITIONS = {
    "scheduled": {"delivery_attempted", "cancelled"},
    "delivery_attempted": {"delivered", "failed", "unknown"},
    "unknown": {"delivery_attempted", "delivered", "failed"},
    "delivered": set(), "failed": set(), "cancelled": set(),
}


def transition_notification(current: str, target: str, *, provider_receipt: str | None = None,
                            occurred_at: datetime | None = None) -> dict:
    if current not in _ALLOWED or target not in _ALLOWED:
        raise ValueError("Unknown notification state.")
    if target not in _TRANSITIONS[current]:
        raise ValueError("Notification state transition is not permitted.")
    if target == "delivered" and (not isinstance(provider_receipt, str) or not provider_receipt.strip()):
        raise ValueError("Delivered status requires an attributable provider receipt.")
    when = occurred_at or datetime.now(timezone.utc)
    if when.tzinfo is None or when.utcoffset() is None:
        raise ValueError("Notification event time must be timezone-aware.")
    return {
        "previous_state": current,
        "state": target,
        "occurred_at": when.isoformat(),
        "provider_receipt_present": bool(provider_receipt and provider_receipt.strip()),
        "user_read": False,
        "notice": "Scheduled or delivered does not mean the user read or acted on the notification.",
    }
