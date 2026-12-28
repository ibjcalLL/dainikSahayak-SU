from datetime import datetime, timezone


_ALLOWED_ACTIONS = {"read", "edit", "export", "share"}


def evaluate_family_share(*, owner_id: str, actor_id: str, grant: dict | None,
                          action: str, now: datetime | None = None) -> dict:
    """Default-deny record-level sharing decision; callers must still authenticate actor identity."""
    if not owner_id or not actor_id or len(owner_id) > 128 or len(actor_id) > 128:
        raise ValueError("Owner and actor identifiers are required and bounded.")
    if action not in _ALLOWED_ACTIONS:
        raise ValueError("Unsupported sharing action.")
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None or current.utcoffset() is None:
        raise ValueError("Decision time must be timezone-aware.")
    if actor_id == owner_id:
        return {"allowed": True, "reason": "record_owner", "scope": action}
    if not isinstance(grant, dict):
        return {"allowed": False, "reason": "no_explicit_grant", "scope": None}
    if grant.get("grantee_id") != actor_id or grant.get("revoked") is not False:
        return {"allowed": False, "reason": "grant_mismatch_or_revoked", "scope": None}
    scopes = grant.get("scopes")
    if not isinstance(scopes, list) or action not in scopes:
        return {"allowed": False, "reason": "scope_not_granted", "scope": None}
    expires = grant.get("expires_at")
    if expires is not None:
        if not isinstance(expires, datetime) or expires.tzinfo is None or expires <= current:
            return {"allowed": False, "reason": "grant_expired_or_invalid", "scope": None}
    return {"allowed": True, "reason": "explicit_scoped_grant", "scope": action}
