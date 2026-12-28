"""Versioned, deeply immutable platform event envelopes."""
from __future__ import annotations
import math
import re
import unicodedata
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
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

def _freeze_json(value: object, depth: int = 0, budget: list[int] | None = None) -> object:
    if budget is None:
        budget = [0]
    budget[0] += 1
    if budget[0] > 10_000:
        raise ValueError("payload exceeds the permitted total item count")
    if depth > 8:
        raise ValueError("payload nesting exceeds the permitted depth")
    if value is None or isinstance(value, bool):
        return value
    if isinstance(value, int):
        if not -(2**63) <= value <= 2**63 - 1:
            raise ValueError("payload integers must fit the signed 64-bit range")
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("payload numbers must be finite")
        return value
    if isinstance(value, str):
        if len(value) > 4096:
            raise ValueError("payload strings exceed the permitted length")
        if any(unicodedata.category(character) == "Cs" for character in value):
            raise ValueError("payload strings cannot contain invalid Unicode surrogates")
        if any(unicodedata.category(character) == "Cc" or (unicodedata.category(character) == "Cf" and character not in {"\u200c", "\u200d"}) for character in value):
            raise ValueError("payload strings cannot contain control or formatting characters")
        return value
    if isinstance(value, Mapping):
        if len(value) > 100:
            raise ValueError("payload objects exceed the permitted item count")
        copied = {}
        for key, item in value.items():
            if not isinstance(key, str) or not key or len(key) > 80:
                raise ValueError("payload keys must be bounded non-empty strings")
            if any(unicodedata.category(character) in {"Cc", "Cf", "Cs"} for character in key):
                raise ValueError("payload keys must not contain control or formatting characters")
            if len(key.encode("utf-8")) > 256:
                raise ValueError("payload keys must be bounded non-empty strings")
            normalized_key = unicodedata.normalize("NFC", key)
            if normalized_key in copied:
                raise ValueError("payload keys contain duplicate Unicode-normalized names")
            copied[normalized_key] = _freeze_json(item, depth + 1, budget)
        return MappingProxyType(copied)
    if isinstance(value, (list, tuple)):
        if len(value) > 100:
            raise ValueError("payload arrays exceed the permitted item count")
        return tuple(_freeze_json(item, depth + 1, budget) for item in value)
    raise ValueError("payload values must be JSON-compatible")

def create_platform_event(*, event_id: UUID, event_type: str, schema_version: int,
                          producer: str, occurred_at: datetime,
                          payload: Mapping[str, object]) -> PlatformEvent:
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
    return PlatformEvent(event_id, event_type, schema_version, producer, occurred_at, _freeze_json(payload))
