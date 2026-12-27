import pytest

from dainik_sahayak_api.sync_retry import RetryPolicy, retry_delay_seconds


def test_retry_delay_grows_exponentially_and_respects_cap():
    policy = RetryPolicy(max_attempts=8, base_delay_seconds=2, max_delay_seconds=10)
    assert [retry_delay_seconds(i, policy) for i in range(1, 8)] == [2, 4, 8, 10, 10, 10, 10]


def test_retry_stops_at_maximum_attempt():
    policy = RetryPolicy(max_attempts=3)
    assert retry_delay_seconds(1, policy) == 2
    assert retry_delay_seconds(2, policy) == 4
    assert retry_delay_seconds(3, policy) is None


@pytest.mark.parametrize("attempt", [0, -1, True, 1.5, "2"])
def test_invalid_attempt_number_is_rejected(attempt):
    with pytest.raises((TypeError, ValueError)):
        retry_delay_seconds(attempt)


@pytest.mark.parametrize("kwargs", [
    {"max_attempts": 0}, {"max_attempts": 21}, {"base_delay_seconds": 0},
    {"base_delay_seconds": 3601}, {"max_delay_seconds": 1}, {"max_delay_seconds": 86401},
    {"max_attempts": True},
])
def test_invalid_retry_policy_is_rejected(kwargs):
    with pytest.raises((TypeError, ValueError)):
        RetryPolicy(**kwargs)
