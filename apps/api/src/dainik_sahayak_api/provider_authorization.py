"""Admin-governed, fail-closed provider authorization workflow.

This module is a policy/state-machine foundation, not an active admin API. Callers
must derive actor identity and roles from a verified server-side session. Provider
credentials and tokens are deliberately outside this workflow.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Literal

ProviderStatus = Literal[
    "unidentified", "candidate_identified", "eligibility_approved",
    "sandbox_authorised", "security_approved", "pilot_approved",
    "production_approved", "suspended", "rejected",
]

@dataclass(frozen=True)
class ProviderActor:
    user_id: str
    roles: frozenset[str]
    authenticated: bool
    session_active: bool

@dataclass(frozen=True)
class ProviderAuthorization:
    integration_id: str
    provider_name: str | None = None
    selected_by_admin_id: str | None = None
    status: ProviderStatus = "unidentified"
    eligibility_reviewer_id: str | None = None
    eligibility_evidence: str | None = None
    legal_reviewer_id: str | None = None
    legal_evidence: str | None = None
    privacy_reviewer_id: str | None = None
    privacy_evidence: str | None = None
    sandbox_authorised_by_admin_id: str | None = None
    sandbox_evidence: str | None = None
    security_reviewer_id: str | None = None
    security_evidence: str | None = None
    operations_reviewer_id: str | None = None
    operations_evidence: str | None = None
    production_enabled_by_admin_id: str | None = None
    external_calls_enabled: bool = False
    suspended_reason: str | None = None

def _valid_actor(actor: ProviderActor) -> bool:
    return (
        isinstance(actor, ProviderActor)
        and isinstance(actor.user_id, str) and bool(actor.user_id.strip())
        and isinstance(actor.roles, frozenset)
        and all(isinstance(role, str) and role for role in actor.roles)
        and actor.authenticated is True and actor.session_active is True
    )

def _reviewer(actor: ProviderActor, role: str, admin_id: str | None) -> bool:
    return role in actor.roles and actor.user_id != admin_id

def _evidence(value: str | None) -> bool:
    return isinstance(value, str) and 1 <= len(value.strip()) <= 512

def apply_provider_action(
    record: ProviderAuthorization,
    actor: ProviderActor,
    action: str,
    *,
    evidence_reference: str | None = None,
    provider_name: str | None = None,
    reason: str | None = None,
) -> ProviderAuthorization:
    """Apply one authorized transition; invalid or untrusted requests fail closed."""
    if not isinstance(record, ProviderAuthorization) or not _valid_actor(actor):
        raise ValueError("Authenticated active server-derived actor is required")
    if not isinstance(record.integration_id, str) or not record.integration_id.startswith("INT-"):
        raise ValueError("Invalid integration identifier")
    if record.external_calls_enabled and record.status != "production_approved":
        raise ValueError("Inconsistent provider activation state")
    is_admin = "administrator" in actor.roles

    if action == "select_provider":
        if not is_admin or record.status != "unidentified":
            raise ValueError("Only an administrator may select an unidentified provider")
        if not isinstance(provider_name, str) or not 2 <= len(provider_name.strip()) <= 160:
            raise ValueError("A valid provider name is required")
        return replace(record, provider_name=provider_name.strip(),
                       selected_by_admin_id=actor.user_id, status="candidate_identified")

    if action == "approve_eligibility":
        if record.status not in {"candidate_identified", "eligibility_approved"}:
            raise ValueError("Provider candidate must be identified first")
        if not _reviewer(actor, "provider_eligibility_reviewer", record.selected_by_admin_id) or not _evidence(evidence_reference):
            raise ValueError("Independent eligibility reviewer and evidence are required")
        return replace(record, eligibility_reviewer_id=actor.user_id,
                       eligibility_evidence=evidence_reference.strip(), status="eligibility_approved")

    if action == "approve_legal":
        if record.status not in {"eligibility_approved", "sandbox_authorised"}:
            raise ValueError("Eligibility approval is required before legal review")
        if not _reviewer(actor, "provider_legal_reviewer", record.selected_by_admin_id) or not _evidence(evidence_reference):
            raise ValueError("Independent legal reviewer and evidence are required")
        return replace(record, legal_reviewer_id=actor.user_id, legal_evidence=evidence_reference.strip())

    if action == "approve_privacy":
        if record.status not in {"eligibility_approved", "sandbox_authorised"}:
            raise ValueError("Eligibility approval is required before privacy review")
        if not _reviewer(actor, "provider_privacy_reviewer", record.selected_by_admin_id) or not _evidence(evidence_reference):
            raise ValueError("Independent privacy reviewer and evidence are required")
        return replace(record, privacy_reviewer_id=actor.user_id, privacy_evidence=evidence_reference.strip())

    if action == "authorize_sandbox":
        if not is_admin or record.status != "eligibility_approved":
            raise ValueError("Administrator and eligibility approval are required for sandbox authorization")
        if not record.legal_reviewer_id or not record.privacy_reviewer_id:
            raise ValueError("Independent legal and privacy approvals are required")
        if not _evidence(evidence_reference):
            raise ValueError("Written provider sandbox authorization evidence is required")
        return replace(record, sandbox_authorised_by_admin_id=actor.user_id,
                       sandbox_evidence=evidence_reference.strip(), status="sandbox_authorised")

    if action == "approve_security":
        if record.status != "sandbox_authorised":
            raise ValueError("Sandbox authorization is required before security review")
        if not _reviewer(actor, "provider_security_reviewer", record.selected_by_admin_id) or not _evidence(evidence_reference):
            raise ValueError("Independent security reviewer and evidence are required")
        return replace(record, security_reviewer_id=actor.user_id,
                       security_evidence=evidence_reference.strip(), status="security_approved")

    if action == "approve_operations":
        if record.status != "security_approved":
            raise ValueError("Security approval is required before operational review")
        if not _reviewer(actor, "provider_operations_reviewer", record.selected_by_admin_id) or not _evidence(evidence_reference):
            raise ValueError("Independent operations reviewer and evidence are required")
        return replace(record, operations_reviewer_id=actor.user_id,
                       operations_evidence=evidence_reference.strip(), status="pilot_approved")

    if action == "enable_production":
        if not is_admin or record.status != "pilot_approved":
            raise ValueError("Administrator and completed pilot approval are required")
        reviewer_ids = {
            record.eligibility_reviewer_id, record.legal_reviewer_id,
            record.privacy_reviewer_id, record.security_reviewer_id,
            record.operations_reviewer_id,
        }
        if (None in reviewer_ids or record.selected_by_admin_id in reviewer_ids or len(reviewer_ids) != 5):
            raise ValueError("Five distinct independent specialist approvals are required")
        if actor.user_id != record.selected_by_admin_id:
            raise ValueError("Only the selecting administrator may activate this provider")
        return replace(record, status="production_approved",
                       production_enabled_by_admin_id=actor.user_id, external_calls_enabled=True)

    if action == "suspend":
        if not (is_admin or "provider_security_reviewer" in actor.roles):
            raise ValueError("Administrator or security reviewer is required to suspend a provider")
        if not isinstance(reason, str) or not 3 <= len(reason.strip()) <= 512:
            raise ValueError("A bounded suspension reason is required")
        return replace(record, status="suspended", external_calls_enabled=False,
                       suspended_reason=reason.strip())

    if action == "reopen_review":
        if not is_admin or actor.user_id != record.selected_by_admin_id or record.status != "suspended":
            raise ValueError("Only the selecting administrator may reopen a suspended provider for fresh review")
        return replace(
            record,
            status="candidate_identified",
            eligibility_reviewer_id=None, eligibility_evidence=None,
            legal_reviewer_id=None, legal_evidence=None,
            privacy_reviewer_id=None, privacy_evidence=None,
            sandbox_authorised_by_admin_id=None, sandbox_evidence=None,
            security_reviewer_id=None, security_evidence=None,
            operations_reviewer_id=None, operations_evidence=None,
            production_enabled_by_admin_id=None,
            external_calls_enabled=False, suspended_reason=None,
        )

    if action == "revoke":
        if not is_admin or not record.selected_by_admin_id:
            raise ValueError("Administrator is required to revoke provider authorization")
        return ProviderAuthorization(integration_id=record.integration_id, status="rejected",
                                     suspended_reason="Authorization revoked by administrator")

    raise ValueError("Unsupported provider authorization action")
