"""Versioned, validated event envelopes shared by platform components."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
from collections.abc import Mapping
from uuid import UUID

_EVENT_TYPE = re.compile(r"^[a-z][a-z0-9_.-]{1,95}$", re.ASCII)
_PRODUCER = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$", re.ASCII)


@dataclass(frozen=True, slots=True)
class PlatformEvent:
    event_id: UUID
    event_type: str
    schema_version: int
    producer: str
    occurred_at: datetime
    payload: Mapping[str, object]


def create_platform_event(
    *,
    event_id: UUID,
    event_type: str,
    schema_version: int,
    producer: str,
    occurred_at: datetime,
    payload: Mapping[str, object],
) -> PlatformEvent:
    """Validate one event without accepting client-controlled implicit defaults."""
    if not isinstance(event_id, UUID):
        raise ValueError("event_id must be a UUID")
    if not isinstance(event_type, str) or not _EVENT_TYPE.fullmatch(event_type):
        raise ValueError("event_type is invalid")
    if isinstance(schema_version, bool) or not isinstance(schema_version, int) or schema_version < 1:
        raise ValueError("schema_version must be a positive integer")
    if not isinstance(producer, str) or not _PRODUCER.fullmatch(producer):
        raise ValueError("producer is invalid")
    if not isinstance(occurred_at, datetime) or occurred_at.tzinfo is None or occurred_at.utcoffset() is None:
        raise ValueError("occurred_at must be timezone-aware")
    if not isinstance(payload, Mapping) or len(payload) > 100:
        raise ValueError("payload must be a bounded mapping")
    copied: dict[str, object] = {}
    for key, value in payload.items():
        if not isinstance(key, str) or not key or len(key) > 80:
            raise ValueError("payload keys must be bounded non-empty strings")
        if not isinstance(value, (str, int, float, bool, type(None), dict, list)):
            raise ValueError("payload values must be JSON-compatible")
        copied[key] = value
    return PlatformEvent(
        event_id=event_id,
        event_type=event_type,
        schema_version=schema_version,
        producer=producer,
        occurred_at=occurred_at,
        payload=MappingProxyType(copied),
    )
