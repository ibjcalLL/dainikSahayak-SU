"""Security primitives for the Stable Release identity boundary.

Public authentication routes stay disabled until an approved identity/challenge
 delivery provider is configured. Never persist raw passwords or bearer tokens.
"""
from __future__ import annotations

import hashlib
import re
import secrets
import unicodedata

from pwdlib import PasswordHash
from pwdlib.exceptions import UnknownHashError

_password_hasher = PasswordHash.recommended()


def _password_has_unsafe_controls(password: str) -> bool:
    return any(unicodedata.category(character) in {"Cc", "Cf", "Cs"} for character in password)


def hash_password(password: str) -> str:
    """Hash a password with the recommended Argon2id configuration."""
    if not isinstance(password, str) or len(password) < 12:
        raise ValueError("Password must contain at least 12 characters")
    if len(password) > 1024:
        raise ValueError("Password is too long")
    if _password_has_unsafe_controls(password):
        raise ValueError("Password contains control characters or invisible formatting characters")
    try:
        return _password_hasher.hash(password)
    except UnicodeError as error:
        raise ValueError("Password contains invalid Unicode") from error


def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password without exposing hash details to callers."""
    if not isinstance(password, str) or not isinstance(password_hash, str):
        return False
    if not 12 <= len(password) <= 1024 or _password_has_unsafe_controls(password) or not password_hash or len(password_hash) > 512:
        return False
    try:
        return _password_hasher.verify(password, password_hash)
    except (ValueError, TypeError, UnicodeError, UnknownHashError):
        return False


def issue_session_token() -> str:
    """Create a high-entropy opaque bearer token; store only its digest."""
    return secrets.token_urlsafe(48)


def hash_session_token(token: str) -> str:
    """Return the SHA-256 hex digest for constant-format database lookup."""
    if not isinstance(token, str) or not re.fullmatch(r"[A-Za-z0-9_-]{16,512}", token, re.ASCII):
        raise ValueError("Invalid session token")
    try:
        encoded = token.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ValueError("Invalid session token") from error
    return hashlib.sha256(encoded).hexdigest()
