import pytest
from dainik_sahayak_api.provider_authorization import ProviderActor, ProviderAuthorization, apply_provider_action

ADMIN=ProviderActor("admin-1",frozenset({"administrator"}),True,True)
ELIGIBILITY=ProviderActor("eligibility-1",frozenset({"provider_eligibility_reviewer"}),True,True)
LEGAL=ProviderActor("legal-1",frozenset({"provider_legal_reviewer"}),True,True)
PRIVACY=ProviderActor("privacy-1",frozenset({"provider_privacy_reviewer"}),True,True)
SECURITY=ProviderActor("security-1",frozenset({"provider_security_reviewer"}),True,True)
OPERATIONS=ProviderActor("operations-1",frozenset({"provider_operations_reviewer"}),True,True)

def candidate():
    return apply_provider_action(ProviderAuthorization("INT-04"),ADMIN,"select_provider",provider_name="eSign Candidate")

def reviewed():
    x=apply_provider_action(candidate(),ELIGIBILITY,"approve_eligibility",evidence_reference="eligibility:1")
    x=apply_provider_action(x,LEGAL,"approve_legal",evidence_reference="legal:1")
    x=apply_provider_action(x,PRIVACY,"approve_privacy",evidence_reference="privacy:1")
    x=apply_provider_action(x,ADMIN,"authorize_sandbox",evidence_reference="provider-grant:1")
    x=apply_provider_action(x,SECURITY,"approve_security",evidence_reference="security:1")
    return apply_provider_action(x,OPERATIONS,"approve_operations",evidence_reference="operations:1")

def test_selection_is_admin_only_and_fail_closed():
    x=candidate()
    assert x.status=="candidate_identified" and not x.external_calls_enabled
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization("INT-01"),ProviderActor("u",frozenset({"user"}),True,True),"select_provider",provider_name="Provider")

@pytest.mark.parametrize("integration_id",["INT-00","INT-15","INT-1","INT-01-extra","INT-99","OTHER-01"])
def test_only_registered_integration_ids(integration_id):
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization(integration_id),ADMIN,"select_provider",provider_name="Provider")

@pytest.mark.parametrize("actor",[ProviderActor("a",frozenset({"administrator"}),False,True),ProviderActor("a",frozenset({"administrator"}),True,False),ProviderActor("a",frozenset({"administrator","owner"}),True,True)])
def test_invalid_actor_rejected(actor):
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization("INT-01"),actor,"select_provider",provider_name="Provider")

@pytest.mark.parametrize("name",[" ","x","A\nB","A\x00B"])
def test_invalid_provider_name_rejected(name):
    with pytest.raises(ValueError):
        apply_provider_action(ProviderAuthorization("INT-01"),ADMIN,"select_provider",provider_name=name)

def test_admin_cannot_self_approve_even_with_multiple_roles():
    x=candidate()
    dual=ProviderActor("admin-1",frozenset({"administrator","provider_eligibility_reviewer"}),True,True)
    with pytest.raises(ValueError):
        apply_provider_action(x,dual,"approve_eligibility",evidence_reference="eligibility:1")

def test_review_requires_correct_role_and_opaque_evidence_reference():
    x=candidate()
    with pytest.raises(ValueError):
        apply_provider_action(x,LEGAL,"approve_eligibility",evidence_reference="evidence:1")
    for evidence in ("","  ","x\nY","x\x00Y"):
        with pytest.raises(ValueError):
            apply_provider_action(x,ELIGIBILITY,"approve_eligibility",evidence_reference=evidence)

def test_same_person_cannot_fill_multiple_reviewer_seats():
    dual=ProviderActor("reviewer-x",frozenset({"provider_eligibility_reviewer","provider_legal_reviewer"}),True,True)
    x=apply_provider_action(candidate(),dual,"approve_eligibility",evidence_reference="eligibility:1")
    with pytest.raises(ValueError):
        apply_provider_action(x,dual,"approve_legal",evidence_reference="legal:1")

def test_sandbox_requires_all_pre_sandbox_gates_and_selecting_admin():
    x=apply_provider_action(candidate(),ELIGIBILITY,"approve_eligibility",evidence_reference="eligibility:1")
    with pytest.raises(ValueError):
        apply_provider_action(x,ADMIN,"authorize_sandbox",evidence_reference="sandbox:1")
    x=apply_provider_action(x,LEGAL,"approve_legal",evidence_reference="legal:1")
    x=apply_provider_action(x,PRIVACY,"approve_privacy",evidence_reference="privacy:1")
    other=ProviderActor("admin-2",frozenset({"administrator"}),True,True)
    with pytest.raises(ValueError):
        apply_provider_action(x,other,"authorize_sandbox",evidence_reference="provider-grant:1")
    x=apply_provider_action(x,ADMIN,"authorize_sandbox",evidence_reference="provider-grant:1")
    assert x.status=="sandbox_authorised" and not x.external_calls_enabled

def test_production_activation_requires_five_distinct_specialists():
    x=reviewed()
    with pytest.raises(ValueError):
        apply_provider_action(x,SECURITY,"enable_production")
    active=apply_provider_action(x,ADMIN,"enable_production")
    assert active.status=="production_approved" and active.external_calls_enabled
    assert active.production_enabled_by_admin_id=="admin-1"

def test_security_reviewer_can_suspend_and_disable_external_calls():
    active=apply_provider_action(reviewed(),ADMIN,"enable_production")
    paused=apply_provider_action(active,SECURITY,"suspend",reason="Security incident review")
    assert paused.status=="suspended" and not paused.external_calls_enabled

def test_only_selecting_admin_can_reopen_or_revoke():
    x=candidate()
    other=ProviderActor("admin-2",frozenset({"administrator"}),True,True)
    with pytest.raises(ValueError):
        apply_provider_action(x,other,"revoke")
    paused=apply_provider_action(x,SECURITY,"suspend",reason="Review pause")
    with pytest.raises(ValueError):
        apply_provider_action(paused,other,"reopen_review")
    reopened=apply_provider_action(paused,ADMIN,"reopen_review")
    assert reopened.status=="candidate_identified" and reopened.eligibility_reviewer_id is None
    assert reopened.review_cycle == paused.review_cycle + 1

def test_revoke_is_terminal_and_fail_closed():
    revoked=apply_provider_action(candidate(),ADMIN,"revoke")
    assert revoked.status=="rejected" and not revoked.external_calls_enabled and revoked.provider_name is None
