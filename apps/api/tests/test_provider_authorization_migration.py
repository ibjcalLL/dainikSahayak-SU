from pathlib import Path

MIGRATION = Path(__file__).parents[1] / "db" / "migrations" / "0007_provider_authorization_workflow.sql"

def test_provider_authorization_migration_adds_admin_and_specialist_roles():
    sql = MIGRATION.read_text(encoding="utf-8")
    assert "role_assignments_role_code_check" in sql
    for role in (
        "administrator", "provider_eligibility_reviewer", "provider_legal_reviewer",
        "provider_privacy_reviewer", "provider_security_reviewer", "provider_operations_reviewer",
    ):
        assert f"'{role}'" in sql

def test_provider_workflow_is_fail_closed_and_auditable():
    sql = MIGRATION.read_text(encoding="utf-8")
    assert "CREATE TABLE IF NOT EXISTS provider_authorization_workflows" in sql
    assert "selected_by_admin_id uuid NOT NULL REFERENCES user_accounts(id)" in sql
    assert "external_calls_enabled boolean NOT NULL DEFAULT false" in sql
    assert "production_enabled_by_admin_id uuid REFERENCES user_accounts(id)" in sql
    assert "production_enabled_by_admin_id = selected_by_admin_id" in sql
    assert "workflow_status = 'production_approved' AND production_enabled_at IS NOT NULL" in sql
    assert "CREATE TABLE IF NOT EXISTS provider_authorization_reviews" in sql
    assert "reviewer_user_id uuid NOT NULL REFERENCES user_accounts(id)" in sql
    assert "evidence_reference text NOT NULL" in sql
    assert "UNIQUE (integration_id, review_type, reviewer_user_id)" in sql
    assert "VALUES ('0007_provider_authorization_workflow')" in sql
