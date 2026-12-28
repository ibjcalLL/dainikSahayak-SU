"""Deterministic, multilingual-friendly catalogue matching and ranking."""
from __future__ import annotations

import unicodedata
from collections.abc import Mapping, Sequence
from typing import Any


def normalize_search_text(value: object) -> str:
    """Canonicalise Unicode, case and whitespace without stripping Indic join controls."""
    return " ".join(unicodedata.normalize("NFC", str(value or "")).casefold().split())


def rank_catalogue_items(
    items: Sequence[Mapping[str, Any]],
    query: str,
    *,
    code_key: str,
    name_key: str,
) -> list[Mapping[str, Any]]:
    """Require every query token to match and rank exact/prefix matches ahead of substrings."""
    normalized_query = normalize_search_text(query)
    tokens = normalized_query.split()
    if not tokens:
        return []
    ranked: list[tuple[int, str, str, Mapping[str, Any]]] = []
    for item in items:
        code = normalize_search_text(item.get(code_key, ""))
        name = normalize_search_text(item.get(name_key, ""))
        searchable = f"{code} {name}"
        if not all(token in searchable for token in tokens):
            continue
        if normalized_query == code or normalized_query == name:
            score = 0
        elif code.startswith(normalized_query) or name.startswith(normalized_query):
            score = 1
        elif any(field.startswith(token) for token in tokens for field in (code, name)):
            score = 2
        else:
            score = 3
        ranked.append((score, code, name, item))
    ranked.sort(key=lambda entry: (entry[0], entry[1], entry[2]))
    return [entry[3] for entry in ranked]
