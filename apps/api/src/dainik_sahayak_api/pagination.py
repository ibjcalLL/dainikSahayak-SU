"""Bounded, deterministic pagination primitives for shared platform services."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Page(Generic[T]):
    items: tuple[T, ...]
    limit: int
    offset: int
    total: int
    has_more: bool
    next_offset: int | None


def paginate(
    items: Sequence[T],
    *,
    limit: int,
    offset: int = 0,
    max_limit: int = 100,
    max_offset: int = 100_000,
) -> Page[T]:
    """Slice a stable sequence while enforcing explicit resource bounds."""
    if isinstance(items, (str, bytes, bytearray)) or not isinstance(items, Sequence):
        raise TypeError("items must be a non-text sequence")
    for name, value in (("limit", limit), ("offset", offset), ("max_limit", max_limit), ("max_offset", max_offset)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer")
    if not 1 <= max_limit <= 100 or not 0 <= max_offset <= 1_000_000:
        raise ValueError("pagination bounds exceed the permitted resource ceilings")
    if not 1 <= limit <= max_limit:
        raise ValueError("limit is outside the permitted range")
    if not 0 <= offset <= max_offset:
        raise ValueError("offset is outside the permitted range")
    snapshot = tuple(items)
    total = len(snapshot)
    selected = snapshot[offset : offset + limit]
    has_more = offset + len(selected) < total
    return Page(
        items=selected,
        limit=limit,
        offset=offset,
        total=total,
        has_more=has_more,
        next_offset=offset + len(selected) if has_more else None,
    )
