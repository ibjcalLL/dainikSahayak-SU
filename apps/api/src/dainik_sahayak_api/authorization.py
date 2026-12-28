"""Deny-by-default resource authorization primitives.

Callers must supply server-derived principal/resource data. Client role and owner
claims must never be passed through as trusted values.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime

_ALLOWED_ACTIONS = frozenset({"read", "update", "delete", "share"})

@dataclass(frozen=True)
class Principal:
    user_id: str
    roles: frozenset[str]
    authenticated: bool
    session_active: bool

@dataclass(frozen=True)
class ProtectedResource:
    resource_type: str
    resource_id: str
    owner_id: str

@dataclass(frozen=True)
class ResourceGrant:
    grantor_id: str
    subject_id: str
    resource_type: str
    resource_id: str
    actions: frozenset[str]
    purpose_code: str
    expires_at: datetime
    revoked_at: datetime | None = None

def authorize_resource_action(principal: Principal, resource: ProtectedResource, action: str, *,
                              now: datetime, grant: ResourceGrant | None = None,
                              purpose_code: str | None = None) -> bool:
    """Return whether one authenticated principal may perform one exact action."""
    if not isinstance(principal, Principal) or not isinstance(resource, ProtectedResource):
        return False
    if (not isinstance(principal.user_id, str) or not principal.user_id
        or not isinstance(principal.roles, frozenset)
        or any(not isinstance(role, str) or not role for role in principal.roles)
        or not isinstance(principal.authenticated, bool)
        or not isinstance(principal.session_active, bool)
        or not principal.authenticated or not principal.session_active):
        return False
    if not isinstance(action, str) or action not in _ALLOWED_ACTIONS:
        return False
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return False
    if any(not isinstance(value, str) or not value
           for value in (resource.resource_type, resource.resource_id, resource.owner_id)):
        return False
    if principal.user_id == resource.owner_id:
        return True
    if not isinstance(grant, ResourceGrant):
        return False
    if not isinstance(grant.actions, frozenset) or not grant.actions or not grant.actions.issubset(_ALLOWED_ACTIONS):
        return False
    if not isinstance(grant.purpose_code, str) or not grant.purpose_code:
        return False
    if not isinstance(grant.expires_at, datetime):
        return False
    if grant.revoked_at is not None and not isinstance(grant.revoked_at, datetime):
        return False
    # A grant is valid only when the resource owner issued it.
    if not isinstance(grant.grantor_id, str) or grant.grantor_id != resource.owner_id:
        return False
    if not isinstance(grant.subject_id, str) or grant.subject_id != principal.user_id:
        return False
    if grant.resource_type != resource.resource_type or grant.resource_id != resource.resource_id:
        return False
    if action not in grant.actions or purpose_code != grant.purpose_code:
        return False
    if grant.revoked_at is not None:
        return False
    if grant.expires_at.tzinfo is None or grant.expires_at.utcoffset() is None:
        return False
    return now < grant.expires_at
