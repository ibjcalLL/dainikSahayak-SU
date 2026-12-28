"""Fail-closed provider authorization policy. Construct actors from verified server-side sessions and live database RBAC only; never from client input. Persist state, review and audit event atomically."""
from __future__ import annotations
import unicodedata
from dataclasses import dataclass, replace
from typing import Literal

ProviderStatus = Literal["unidentified", "candidate_identified", "eligibility_approved", "sandbox_authorised", "security_approved", "pilot_approved", "production_approved", "suspended", "rejected"]
INTEGRATION_IDS = frozenset(f"INT-{n:02d}" for n in range(1, 15))
REVIEW_ROLES = {"eligibility":"provider_eligibility_reviewer","legal":"provider_legal_reviewer","privacy":"provider_privacy_reviewer","security":"provider_security_reviewer","operations":"provider_operations_reviewer"}
ALLOWED_ROLES = frozenset({"administrator", *REVIEW_ROLES.values()})
REVIEW_FIELDS = (("eligibility_reviewer_id","eligibility_evidence"),("legal_reviewer_id","legal_evidence"),("privacy_reviewer_id","privacy_evidence"),("security_reviewer_id","security_evidence"),("operations_reviewer_id","operations_evidence"))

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
    review_cycle: int = 1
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

def _clean(value: str | None, minimum: int, maximum: int) -> str | None:
    if not isinstance(value, str):
        return None
    value = unicodedata.normalize("NFC", value).strip()
    if not minimum <= len(value) <= maximum or any(unicodedata.category(c).startswith("C") for c in value):
        return None
    return value

def _valid_actor(actor: ProviderActor) -> bool:
    return (isinstance(actor, ProviderActor) and isinstance(actor.user_id, str)
        and _clean(actor.user_id, 1, 128) is not None and isinstance(actor.roles, frozenset)
        and bool(actor.roles) and actor.roles.issubset(ALLOWED_ROLES)
        and actor.authenticated is True and actor.session_active is True)

def _reviewer(actor: ProviderActor, role: str, record: ProviderAuthorization) -> bool:
    if role not in actor.roles or "administrator" in actor.roles or actor.user_id == record.selected_by_admin_id:
        return False
    prior = {getattr(record, field) for field, _ in REVIEW_FIELDS if getattr(record, field)}
    return actor.user_id not in prior

def _validate_record(record: ProviderAuthorization) -> None:
    if not isinstance(record.integration_id, str) or record.integration_id not in INTEGRATION_IDS or type(record.review_cycle) is not int or record.review_cycle < 1:
        raise ValueError("Unsupported integration identifier")
    if record.external_calls_enabled is not False and record.status != "production_approved":
        raise ValueError("External calls may only be enabled in production-approved state")
    if record.status == "production_approved":
        reviewers = [getattr(record, field) for field, _ in REVIEW_FIELDS]
        if (not record.selected_by_admin_id or record.production_enabled_by_admin_id != record.selected_by_admin_id
            or any(not reviewer for reviewer in reviewers) or len(set(reviewers)) != 5
            or record.selected_by_admin_id in reviewers or record.external_calls_enabled is not True):
            raise ValueError("Production state lacks complete independent authorization")
    if record.status == "rejected" and record.external_calls_enabled:
        raise ValueError("Rejected provider cannot have external calls enabled")

def apply_provider_action(record: ProviderAuthorization, actor: ProviderActor, action: str, *,
                          evidence_reference: str | None = None, provider_name: str | None = None,
                          reason: str | None = None) -> ProviderAuthorization:
    if not isinstance(record, ProviderAuthorization) or not _valid_actor(actor):
        raise ValueError("Authenticated active server-derived actor is required")
    _validate_record(record)
    admin = "administrator" in actor.roles
    selecting_admin = admin and actor.user_id == record.selected_by_admin_id

    if action == "select_provider":
        name = _clean(provider_name, 2, 160)
        if not admin or record.status != "unidentified" or name is None:
            raise ValueError("Active administrator and valid provider name required")
        return replace(record, provider_name=name, selected_by_admin_id=actor.user_id, status="candidate_identified")

    if action == "approve_eligibility":
        if record.status not in {"candidate_identified","eligibility_approved"} or record.eligibility_reviewer_id:
            raise ValueError("Candidate required; approval immutable until fresh review")
        if not _reviewer(actor, REVIEW_ROLES["eligibility"], record) or not _clean(evidence_reference,1,512):
            raise ValueError("Independent eligible reviewer and evidence required")
        return replace(record, eligibility_reviewer_id=actor.user_id, eligibility_evidence=_clean(evidence_reference,1,512), status="eligibility_approved")

    if action in {"approve_legal","approve_privacy"}:
        if record.status not in {"eligibility_approved","sandbox_authorised"}:
            raise ValueError("Eligibility approval required before legal/privacy review")
        key = "legal" if action == "approve_legal" else "privacy"
        reviewer_field, evidence_field = f"{key}_reviewer_id", f"{key}_evidence"
        if getattr(record, reviewer_field) or not _reviewer(actor, REVIEW_ROLES[key], record) or not _clean(evidence_reference,1,512):
            raise ValueError("Independent eligible reviewer and evidence required; no duplicate approval")
        return replace(record, **{reviewer_field:actor.user_id,evidence_field:_clean(evidence_reference,1,512)})

    if action == "authorize_sandbox":
        if not selecting_admin or record.status != "eligibility_approved" or not record.legal_reviewer_id or not record.privacy_reviewer_id or record.sandbox_authorised_by_admin_id or not _clean(evidence_reference,1,512):
            raise ValueError("Selecting admin, independent legal/privacy approvals and provider sandbox grant required")
        return replace(record,sandbox_authorised_by_admin_id=actor.user_id,sandbox_evidence=_clean(evidence_reference,1,512),status="sandbox_authorised")

    if action == "approve_security":
        if record.status != "sandbox_authorised" or record.security_reviewer_id or not _reviewer(actor,REVIEW_ROLES["security"],record) or not _clean(evidence_reference,1,512):
            raise ValueError("Sandbox and independent security review evidence required")
        return replace(record,security_reviewer_id=actor.user_id,security_evidence=_clean(evidence_reference,1,512),status="security_approved")

    if action == "approve_operations":
        if record.status != "security_approved" or record.operations_reviewer_id or not _reviewer(actor,REVIEW_ROLES["operations"],record) or not _clean(evidence_reference,1,512):
            raise ValueError("Security approval and independent operations evidence required")
        return replace(record,operations_reviewer_id=actor.user_id,operations_evidence=_clean(evidence_reference,1,512),status="pilot_approved")

    if action == "enable_production":
        if not selecting_admin or record.status != "pilot_approved":
            raise ValueError("Only selecting administrator may activate fully reviewed provider")
        updated = replace(record,status="production_approved",production_enabled_by_admin_id=actor.user_id,external_calls_enabled=True)
        _validate_record(updated)
        return updated

    if action == "suspend":
        clean_reason = _clean(reason,3,512)
        if not (admin or "provider_security_reviewer" in actor.roles) or record.status in {"unidentified","rejected"} or clean_reason is None:
            raise ValueError("Administrator/security reviewer, identified provider and bounded reason required")
        return replace(record,status="suspended",external_calls_enabled=False,suspended_reason=clean_reason)

    if action == "reopen_review":
        if not selecting_admin or record.status != "suspended":
            raise ValueError("Only selecting administrator may reopen suspended provider")
        return replace(record,status="candidate_identified",review_cycle=record.review_cycle + 1,eligibility_reviewer_id=None,eligibility_evidence=None,
            legal_reviewer_id=None,legal_evidence=None,privacy_reviewer_id=None,privacy_evidence=None,
            sandbox_authorised_by_admin_id=None,sandbox_evidence=None,security_reviewer_id=None,security_evidence=None,
            operations_reviewer_id=None,operations_evidence=None,production_enabled_by_admin_id=None,
            external_calls_enabled=False,suspended_reason=None)

    if action == "revoke":
        if not selecting_admin or record.status in {"unidentified","rejected"}:
            raise ValueError("Only selecting administrator may revoke identified provider")
        return ProviderAuthorization(integration_id=record.integration_id,status="rejected",
            suspended_reason="Authorization revoked by selecting administrator")
    raise ValueError("Unsupported provider authorization action")
