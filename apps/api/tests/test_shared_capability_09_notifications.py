from datetime import datetime, timezone

import pytest

from dainik_sahayak_api.shared_capability_09_notifications import transition_notification


def test_scheduled_is_not_delivered_or_read():
    result = transition_notification("scheduled", "delivery_attempted")
    assert result["state"] == "delivery_attempted"
    assert result["user_read"] is False


def test_delivered_requires_provider_receipt():
    with pytest.raises(ValueError):
        transition_notification("delivery_attempted", "delivered")
    result = transition_notification("delivery_attempted", "delivered", provider_receipt="receipt-123")
    assert result["provider_receipt_present"] is True


def test_terminal_state_cannot_be_reopened_and_naive_time_is_rejected():
    with pytest.raises(ValueError):
        transition_notification("delivered", "delivery_attempted")
    with pytest.raises(ValueError):
        transition_notification("scheduled", "cancelled", occurred_at=datetime(2026, 1, 1))
