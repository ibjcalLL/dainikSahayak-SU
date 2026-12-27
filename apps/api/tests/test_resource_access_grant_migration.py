from pathlib import Path


MIGRATION = Path(__file__).parents[1] / "db" / "migrations" / "0006_resource_access_grants.sql"


def test_resource_grant_migration_enforces_narrow_expiring_delegation():
    sql = MIGRATION.read_text(encoding="utf-8")
    assert "CREATE TABLE IF NOT EXISTS resource_access_grants" in sql
    assert "grantor_user_id uuid NOT NULL REFERENCES user_accounts(id)" in sql
    assert "subject_user_id uuid NOT NULL REFERENCES user_accounts(id)" in sql
    assert "action_codes text[] NOT NULL" in sql
    assert "ARRAY['read', 'update', 'delete', 'share']::text[]" in sql
    assert "purpose_code text NOT NULL" in sql
    assert "expires_at timestamptz NOT NULL" in sql
    assert "revoked_at timestamptz" in sql
    assert "CHECK (expires_at > created_at)" in sql
    assert "CHECK (grantor_user_id <> subject_user_id)" in sql
    assert "VALUES ('0006_resource_access_grants')" in sql
