"""Bounded, privacy-safe labels for platform service-quality metrics."""
from __future__ import annotations

import re
from collections.abc import Mapping

_ALLOWED_METRICS = frozenset({
    "api_request_total",
    "api_request_duration_ms",
    "sync_operation_total",
    "module_workflow_total",
    "provider_request_total",
})
_ALLOWED_LABELS = frozenset({"environment", "module_code", "outcome", "reason_code", "route_code"})
_TOKEN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,63}$", re.ASCII)
_MODULE = re.compile(r"^mod_[0-9]{2,3}$", re.ASCII)


def sanitize_metric_labels(metric_name: str, labels: Mapping[str, str]) -> dict[str, str]:
    """Validate a fixed metric and retain only bounded, low-cardinality tokens.

    Unknown labels are rejected rather than silently emitted. Callers must not
    pass user IDs, request IDs, URLs, free text or personal data as labels.
    """
    if not isinstance(metric_name, str) or metric_name not in _ALLOWED_METRICS:
        raise ValueError("metric name is not allowlisted")
    if not isinstance(labels, Mapping) or len(labels) > len(_ALLOWED_LABELS):
        raise ValueError("metric labels must be a bounded mapping")
    safe: dict[str, str] = {}
    for key, value in labels.items():
        if not isinstance(key, str) or key not in _ALLOWED_LABELS:
            raise ValueError("metric label key is not allowlisted")
        if key in safe:
            raise ValueError("duplicate metric label")
        if not isinstance(value, str) or "://" in value or value.isdigit() or not _TOKEN.fullmatch(value):
            raise ValueError("metric label values must be bounded machine-readable tokens")
        if key == "module_code" and not _MODULE.fullmatch(value):
            raise ValueError("module_code label must use a registered module-code shape")
        if key == "environment" and value not in {"development", "test", "staging", "production"}:
            raise ValueError("environment label is invalid")
        if key == "outcome" and value not in {"success", "failure", "denied", "conflict", "queued"}:
            raise ValueError("outcome label is invalid")
        safe[key] = value
    return safe
