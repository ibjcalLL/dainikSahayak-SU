"""Shared text normalization and safety validation for API modules."""
from __future__ import annotations

import unicodedata


def clean_plain_text(value: str) -> str:
    """Normalize ordinary user text and reject controls and line separators."""
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    return value


def clean_user_label(value: str) -> str:
    """Normalize a non-blank label while preserving joiners used by Indic scripts."""
    cleaned = unicodedata.normalize("NFC", value).strip()
    if not cleaned:
        raise ValueError("Enter non-blank text.")
    if any(
        unicodedata.category(char) in {"Cc", "Cs"}
        or (unicodedata.category(char) == "Cf" and char not in {"\u200c", "\u200d"})
        for char in cleaned
    ):
        raise ValueError("Control characters are not allowed.")
    return cleaned


def normalise_safe_text(value: str) -> str:
    """Normalize text, reject control/directional formatting, preserve Indic joiners."""
    value = unicodedata.normalize("NFC", value).strip()
    if any(
        unicodedata.category(character) in {"Cc", "Cs"}
        or (
            unicodedata.category(character) == "Cf"
            and character not in (chr(0x200C), chr(0x200D))
        )
        for character in value
    ):
        raise ValueError("Control and directional formatting characters are not allowed.")
    return value
