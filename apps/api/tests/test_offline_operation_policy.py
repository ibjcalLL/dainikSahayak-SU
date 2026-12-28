import pytest

from dainik_sahayak_api.offline_operation_policy import evaluate_offline_operation


def test_fully_offline_local_mutation_is_allowed_but_external_action_is_not():
    decision = evaluate_offline_operation(offline_class="fully_offline", online=False, mutation=True)
    assert (decision.allowed, decision.disposition) == (True, "execute")
    denied = evaluate_offline_operation(offline_class="fully_offline", online=True, external=True, user_confirmed=True)
    assert not denied.allowed


def test_cached_read_requires_available_cache_and_never_allows_mutation():
    assert evaluate_offline_operation(offline_class="cached_read_only", online=False, cache_available=True).allowed
    assert not evaluate_offline_operation(offline_class="cached_read_only", online=False).allowed
    assert not evaluate_offline_operation(offline_class="cached_read_only", online=True, mutation=True, cache_available=True).allowed


def test_offline_mutation_requires_durable_queue_and_idempotency():
    denied = evaluate_offline_operation(offline_class="queued_mutation", online=False, mutation=True)
    assert denied.reason_code == "durable_queue_and_idempotency_required"
    allowed = evaluate_offline_operation(offline_class="queued_mutation", online=False, mutation=True, durable_queue_available=True, idempotency_key_present=True)
    assert (allowed.allowed, allowed.disposition) == (True, "queue")


def test_external_actions_are_never_queued_and_need_fresh_confirmation():
    assert not evaluate_offline_operation(offline_class="queued_mutation", online=False, mutation=True, external=True, durable_queue_available=True, idempotency_key_present=True).allowed
    assert not evaluate_offline_operation(offline_class="online_only", online=True, external=True).allowed
    assert evaluate_offline_operation(offline_class="online_only", online=True, external=True, user_confirmed=True).allowed


@pytest.mark.parametrize("offline_class", ["unknown", None, 1])
def test_unknown_offline_class_fails_closed(offline_class):
    assert not evaluate_offline_operation(offline_class=offline_class, online=True).allowed


def test_invalid_flags_fail_closed():
    assert not evaluate_offline_operation(offline_class="online_only", online=1).allowed
