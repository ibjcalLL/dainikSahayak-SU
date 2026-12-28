from datetime import datetime, timedelta, timezone

from dainik_sahayak_api.shared_capability_08_family_sharing import evaluate_family_share


def test_owner_can_access_own_record():
    assert evaluate_family_share(owner_id="a", actor_id="a", grant=None, action="read")["allowed"]


def test_family_relationship_without_explicit_grant_is_denied():
    result = evaluate_family_share(owner_id="a", actor_id="b", grant=None, action="read")
    assert result == {"allowed": False, "reason": "no_explicit_grant", "scope": None}


def test_grant_is_action_scoped_and_expiring():
    now = datetime.now(timezone.utc)
    grant = {"grantee_id": "b", "revoked": False, "scopes": ["read"], "expires_at": now + timedelta(hours=1)}
    assert evaluate_family_share(owner_id="a", actor_id="b", grant=grant, action="read", now=now)["allowed"]
    assert not evaluate_family_share(owner_id="a", actor_id="b", grant=grant, action="export", now=now)["allowed"]
    assert not evaluate_family_share(owner_id="a", actor_id="b", grant=grant, action="read", now=now + timedelta(hours=2))["allowed"]
