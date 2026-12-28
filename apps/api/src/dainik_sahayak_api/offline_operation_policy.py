"""Explicit execution policy for offline-capable module operations.

This policy is a decision helper; callers must still persist queued mutations
and enforce authentication, consent, idempotency and module authorization.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

OfflineClass = Literal["fully_offline", "cached_read_only", "queued_mutation", "online_only"]


@dataclass(frozen=True, slots=True)
class OfflineDecision:
    allowed: bool
    disposition: Literal["execute", "read_cache", "queue", "deny"]
    reason_code: str


def evaluate_offline_operation(
    *,
    offline_class: OfflineClass,
    online: bool,
    mutation: bool = False,
    external: bool = False,
    cache_available: bool = False,
    durable_queue_available: bool = False,
    idempotency_key_present: bool = False,
    user_confirmed: bool = False,
) -> OfflineDecision:
    """Fail closed for stale reads, unqueueable work and external actions.

    External actions are never queued. They require connectivity and a fresh
    explicit confirmation even when the operation is otherwise online-capable.
    """
    if offline_class not in {"fully_offline", "cached_read_only", "queued_mutation", "online_only"}:
        return OfflineDecision(False, "deny", "unknown_offline_class")
    if any(type(flag) is not bool for flag in (online, mutation, external, cache_available, durable_queue_available, idempotency_key_present, user_confirmed)):
        return OfflineDecision(False, "deny", "invalid_operation_flags")
    if external and (not online or not user_confirmed):
        return OfflineDecision(False, "deny", "external_action_requires_online_confirmation")
    if offline_class == "fully_offline":
        if external:
            return OfflineDecision(False, "deny", "external_action_not_fully_offline")
        return OfflineDecision(True, "execute", "local_operation_allowed")
    if offline_class == "cached_read_only":
        if mutation or external:
            return OfflineDecision(False, "deny", "cached_operation_is_read_only")
        if not cache_available:
            return OfflineDecision(False, "deny", "cache_unavailable")
        return OfflineDecision(True, "read_cache", "cached_read_allowed")
    if offline_class == "queued_mutation":
        if external:
            return OfflineDecision(False, "deny", "external_action_cannot_be_queued")
        if not mutation:
            return OfflineDecision(False, "deny", "queued_mutation_requires_mutation")
        if online:
            return OfflineDecision(True, "execute", "online_mutation_allowed")
        if not durable_queue_available or not idempotency_key_present:
            return OfflineDecision(False, "deny", "durable_queue_and_idempotency_required")
        return OfflineDecision(True, "queue", "offline_mutation_queued")
    if not online:
        return OfflineDecision(False, "deny", "online_connection_required")
    return OfflineDecision(True, "execute", "online_operation_allowed")
