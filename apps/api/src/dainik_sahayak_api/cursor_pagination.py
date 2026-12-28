"""Composable cursor pagination for bounded in-memory catalogue snapshots."""
from __future__ import annotations
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Generic, TypeVar
from .pagination import paginate
from .pagination_cursor import decode_page_cursor, encode_page_cursor
T = TypeVar("T")
@dataclass(frozen=True, slots=True)
class CursorPage(Generic[T]):
    items: tuple[T, ...]
    limit: int
    total: int
    has_more: bool
    next_cursor: str | None
def paginate_with_cursor(items: Sequence[T], *, limit: int, scope: str, secret: bytes,
                         cursor: str | None = None, max_limit: int = 100) -> CursorPage[T]:
    """Page a stable snapshot with a signed cursor and a hard resource ceiling."""
    if isinstance(items, (str, bytes, bytearray)) or not isinstance(items, Sequence):
        raise ValueError("items must be a non-text sequence snapshot")
    # Validate cursor configuration even when this page has no continuation token.
    encode_page_cursor(offset=0, scope=scope, secret=secret)
    if isinstance(max_limit, bool) or not isinstance(max_limit, int) or not 1 <= max_limit <= 100:
        raise ValueError("max_limit must be an integer between 1 and 100")
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= max_limit:
        raise ValueError("limit is outside the permitted range")
    offset = 0 if cursor is None else decode_page_cursor(token=cursor, scope=scope, secret=secret)
    if offset > len(items):
        raise ValueError("cursor offset is beyond the supplied snapshot")
    page = paginate(items, limit=limit, offset=offset, max_limit=max_limit)
    next_cursor = encode_page_cursor(offset=page.next_offset, scope=scope, secret=secret) if page.has_more and page.next_offset is not None else None
    return CursorPage(items=page.items, limit=page.limit, total=page.total, has_more=page.has_more, next_cursor=next_cursor)
