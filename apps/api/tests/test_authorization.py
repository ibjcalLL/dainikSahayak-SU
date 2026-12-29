from datetime import datetime, timedelta, timezone
import pytest
from dainik_sahayak_api.authorization import Principal, ProtectedResource, ResourceGrant, authorize_resource_action

NOW = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)
RESOURCE = ProtectedResource("document", "doc-17", "owner-1")
OWNER = Principal("owner-1", frozenset({"user"}), True, True)
DELEGATE = Principal("member-2", frozenset({"user"}), True, True)
ADMIN = Principal("operator-3", frozenset({"administrator"}), True, True)

def grant(**overrides):
    values = {"grantor_id": "owner-1", "subject_id": "member-2", "resource_type": "document",
              "resource_id": "doc-17", "actions": frozenset({"read"}),
              "purpose_code": "family_assistance", "expires_at": NOW + timedelta(hours=1)}
    values.update(overrides)
    return ResourceGrant(**values)

def test_owner_can_access_owned_resource_with_active_session():
    assert authorize_resource_action(OWNER, RESOURCE, "update", now=NOW)

@pytest.mark.parametrize("principal", [
    Principal("member-2", frozenset({"user"}), False, True),
    Principal("member-2", frozenset({"user"}), True, False),
    Principal("", frozenset({"user"}), True, True),
])
def test_missing_identity_or_active_session_fails_closed(principal):
    assert not authorize_resource_action(principal, RESOURCE, "read", now=NOW, grant=grant())

def test_exact_owner_issued_grant_allows_only_matching_action_and_purpose():
    assert authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=grant(), purpose_code="family_assistance")
    assert not authorize_resource_action(DELEGATE, RESOURCE, "update", now=NOW, grant=grant(), purpose_code="family_assistance")
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=grant(), purpose_code="unrelated")

def test_grant_from_non_owner_is_denied_even_when_everything_else_matches():
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=grant(grantor_id="attacker-9"), purpose_code="family_assistance")

def test_cross_account_access_without_grant_is_denied_even_for_admin():
    assert not authorize_resource_action(ADMIN, RESOURCE, "read", now=NOW)
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW)

@pytest.mark.parametrize("action", [None, [], {}, 1, True])
def test_unhashable_or_non_string_actions_fail_closed_without_raising(action):
    assert not authorize_resource_action(OWNER, RESOURCE, action, now=NOW)

@pytest.mark.parametrize("changes", [
    {"grantor_id": "another-owner"}, {"subject_id": "other-user"},
    {"resource_type": "health_record"}, {"resource_id": "another-document"},
    {"expires_at": NOW}, {"revoked_at": NOW - timedelta(minutes=1)},
    {"actions": frozenset({"delete"})},
])
def test_mismatched_expired_revoked_or_wrong_action_grants_are_denied(changes):
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=grant(**changes), purpose_code="family_assistance")

def test_naive_clock_and_unknown_action_fail_closed():
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=datetime(2026, 12, 28), grant=grant(), purpose_code="family_assistance")
    assert not authorize_resource_action(OWNER, RESOURCE, "admin", now=NOW)

def test_malformed_grant_fields_fail_closed_without_raising():
    for candidate in [grant(actions={"read"}), grant(actions=frozenset({"admin"})),
                      grant(purpose_code=None), grant(expires_at="tomorrow"),
                      grant(revoked_at="yesterday"), grant(grantor_id=None)]:
        assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=candidate, purpose_code="family_assistance")

@pytest.mark.parametrize("principal", [
    Principal(7, frozenset({"user"}), True, True),
    Principal("member-2", {"user"}, True, True),
    Principal("member-2", frozenset({1}), True, True),
    Principal("member-2", frozenset({"user"}), 1, True),
])
def test_malformed_principal_types_fail_closed(principal):
    assert not authorize_resource_action(principal, RESOURCE, "read", now=NOW, grant=grant(), purpose_code="family_assistance")

@pytest.mark.parametrize("resource", [
    ProtectedResource(7, "doc-17", "owner-1"),
    ProtectedResource("document", None, "owner-1"),
    ProtectedResource("document", "doc-17", 1),
])
def test_malformed_resource_identity_types_fail_closed(resource):
    assert not authorize_resource_action(OWNER, resource, "read", now=NOW)

 
def test_delegated_resource_grant_expires_at_exact_instant_and_not_before():
    expiry = NOW + timedelta(seconds=1)
    candidate = grant(expires_at=expiry)
    assert authorize_resource_action(DELEGATE, RESOURCE, "read", now=NOW, grant=candidate, purpose_code="family_assistance")
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=expiry, grant=candidate, purpose_code="family_assistance")
    assert not authorize_resource_action(DELEGATE, RESOURCE, "read", now=expiry + timedelta(microseconds=1), grant=candidate, purpose_code="family_assistance")
