import pytest

from dainik_sahayak_api.provider_authorization import (
    ProviderActor, ProviderAuthorization, apply_provider_action,
)

ADMIN = ProviderActor("admin-1", frozenset({"administrator"}), True, True)
ELIGIBILITY = ProviderActor("reviewer-eligibility", frozenset({"provider_eligibility_reviewer"}), True, True)
LEGAL = ProviderActor("reviewer-legal", frozenset({"provider_legal_reviewer"}), True, True)
PRIVACY = ProviderActor("reviewer-privacy", frozenset({"provider_privacy_reviewer"}), True, True)
SECURITY = ProviderActor("reviewer-security", frozenset({"provider_security_reviewer"}), True, True)
OPERATIONS = ProviderActor("reviewer-operations", frozenset({"provider_operations_reviewer"}), True, True)

def candidate():
    return apply_provider_action(ProviderAuthorization("INT-04"), ADMIN, "select_provider",
                                  provider_name="Approved eSign Candidate")

def fully_reviewed_candidate():
    item = candidate()
    item = apply_provider_action(item, ELIGIBILITY, "approve_eligibility", evidence_reference="eligibility:case-01")
    item = apply_provider_action(item, LEGAL, "approve_legal", evidence_reference="legal:review-01")
    item = apply_provider_action(item, PRIVACY, "approve_privacy", evidence_reference="privacy:review-01")
    item = apply_provider_action(item, ADMIN, "authorize_sandbox", evidence_reference="provider:sandbox-grant-01")
    item = apply_provider_action(item, SECURITY, "approve_security", evidence_reference="security:review-01")
    return apply_provider_action(item, OPERATIONS, "approve_operations", evidence_reference="operations:pilot-01")

def test_provider_selection_is_admin_controlled_and_starts_disabled():
    item = candidate()
    assert item.provider_name == "Approved eSign Candidate"
    assert item.selected_by_admin_id == ADMIN.user_id
    assert item.status == "candidate_identified"
    assert item.external_calls_enabled is False

def test_non_admin_cannot_select_provider():
    user = ProviderActor("user-1", frozenset({"user"}), True, True)
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization("INT-01"), user, "select_provider",
                              provider_name="Candidate Provider")

def test_inactive_or_unverified_admin_cannot_select_provider():
    for actor in [
        ProviderActor("admin-1", frozenset({"administrator"}), False, True),
        ProviderActor("admin-1", frozenset({"administrator"}), True, False),
    ]:
        with pytest.raises(ValueError):
            apply_provider_action(ProviderAuthorization("INT-01"), actor, "select_provider",
                                  provider_name="Candidate Provider")

def test_admin_cannot_self_approve_specialist_eligibility():
    item = candidate()
    with pytest.raises(ValueError):
        apply_provider_action(item, ADMIN, "approve_eligibility", evidence_reference="evidence:1")

def test_each_review_requires_its_own_independent_role_and_evidence():
    item = candidate()
    with pytest.raises(ValueError):
        apply_provider_action(item, LEGAL, "approve_eligibility", evidence_reference="evidence:1")
    with pytest.raises(ValueError):
        apply_provider_action(item, ELIGIBILITY, "approve_eligibility")
    item = apply_provider_action(item, ELIGIBILITY, "approve_eligibility", evidence_reference="eligibility:1")
    with pytest.raises(ValueError):
        apply_provider_action(item, ADMIN, "approve_legal", evidence_reference="legal:1")
    with pytest.raises(ValueError):
        apply_provider_action(item, LEGAL, "approve_privacy", evidence_reference="privacy:1")

def test_sandbox_requires_eligibility_legal_and_privacy_approvals():
    item = apply_provider_action(candidate(), ELIGIBILITY, "approve_eligibility", evidence_reference="eligibility:1")
    with pytest.raises(ValueError):
        apply_provider_action(item, ADMIN, "authorize_sandbox", evidence_reference="sandbox:1")
    item = apply_provider_action(item, LEGAL, "approve_legal", evidence_reference="legal:1")
    with pytest.raises(ValueError):
        apply_provider_action(item, ADMIN, "authorize_sandbox", evidence_reference="sandbox:1")
    item = apply_provider_action(item, PRIVACY, "approve_privacy", evidence_reference="privacy:1")
    item = apply_provider_action(item, ADMIN, "authorize_sandbox", evidence_reference="sandbox:grant:1")
    assert item.status == "sandbox_authorised"
    assert item.external_calls_enabled is False

def test_production_activation_requires_all_independent_approvals_and_admin():
    item = fully_reviewed_candidate()
    assert item.status == "pilot_approved"
    assert item.external_calls_enabled is False
    with pytest.raises(ValueError):
        apply_provider_action(item, SECURITY, "enable_production")
    activated = apply_provider_action(item, ADMIN, "enable_production")
    assert activated.status == "production_approved"
    assert activated.external_calls_enabled is True
    assert activated.production_enabled_by_admin_id == ADMIN.user_id

def test_selecting_admin_cannot_become_its_own_reviewer():
    item = candidate()
    self_reviewer = ProviderActor("admin-1", frozenset({"administrator", "provider_eligibility_reviewer"}), True, True)
    with pytest.raises(ValueError):
        apply_provider_action(item, self_reviewer, "approve_eligibility", evidence_reference="eligibility:1")

def test_security_reviewer_can_suspend_and_disable_external_calls():
    item = apply_provider_action(fully_reviewed_candidate(), ADMIN, "enable_production")
    suspended = apply_provider_action(item, SECURITY, "suspend", reason="Provider incident under investigation")
    assert suspended.status == "suspended"
    assert suspended.external_calls_enabled is False

def test_admin_can_revoke_and_revocation_fails_closed():
    revoked = apply_provider_action(candidate(), ADMIN, "revoke")
    assert revoked.status == "rejected"
    assert revoked.external_calls_enabled is False
    assert revoked.provider_name is None

def test_malformed_actor_or_action_fails_closed():
    for actor in [
        ProviderActor("", frozenset({"administrator"}), True, True),
        ProviderActor("admin-1", frozenset({"administrator"}), 1, True),
        ProviderActor("admin-1", {"administrator"}, True, True),
    ]:
        with pytest.raises(ValueError):
            apply_provider_action(ProviderAuthorization("INT-01"), actor, "select_provider",
                                  provider_name="Candidate Provider")
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization("INT-01"), ADMIN, "unknown_action")

def test_one_person_cannot_fill_all_independent_review_roles():
    reviewer = ProviderActor(
        "single-reviewer",
        frozenset({
            "provider_eligibility_reviewer", "provider_legal_reviewer",
            "provider_privacy_reviewer", "provider_security_reviewer",
            "provider_operations_reviewer",
        }),
        True, True,
    )
    item = candidate()
    item = apply_provider_action(item, reviewer, "approve_eligibility", evidence_reference="eligibility:1")
    item = apply_provider_action(item, reviewer, "approve_legal", evidence_reference="legal:1")
    item = apply_provider_action(item, reviewer, "approve_privacy", evidence_reference="privacy:1")
    item = apply_provider_action(item, ADMIN, "authorize_sandbox", evidence_reference="sandbox:1")
    item = apply_provider_action(item, reviewer, "approve_security", evidence_reference="security:1")
    item = apply_provider_action(item, reviewer, "approve_operations", evidence_reference="operations:1")
    with pytest.raises(ValueError, match="Five distinct independent specialist approvals"):
        apply_provider_action(item, ADMIN, "enable_production")

def test_reopening_suspended_provider_requires_fresh_review_cycle():
    active = apply_provider_action(fully_reviewed_candidate(), ADMIN, "enable_production")
    suspended = apply_provider_action(active, SECURITY, "suspend", reason="Provider incident")
    reopened = apply_provider_action(suspended, ADMIN, "reopen_review")
    assert reopened.status == "candidate_identified"
    assert reopened.external_calls_enabled is False
    assert reopened.eligibility_reviewer_id is None
    assert reopened.legal_reviewer_id is None
    assert reopened.privacy_reviewer_id is None
    assert reopened.security_reviewer_id is None
    assert reopened.operations_reviewer_id is None

def test_only_selecting_admin_can_reopen_suspended_provider():
    suspended = apply_provider_action(candidate(), SECURITY, "suspend", reason="Provider incident")
    other_admin = ProviderActor("admin-2", frozenset({"administrator"}), True, True)
    with pytest.raises(ValueError):
        apply_provider_action(suspended, other_admin, "reopen_review")
