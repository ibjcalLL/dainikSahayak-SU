from pathlib import Path

MIGRATION = Path(__file__).parents[1] / "db" / "migrations" / "0007_provider_authorization_workflow.sql"


def test_provider_authorization_migration_adds_specialist_roles():
    sql = MIGRATION.read_text(encoding="utf-8")
    for role in ("administrator", "provider_eligibility_reviewer", "provider_legal_reviewer",
                 "provider_privacy_reviewer", "provider_security_reviewer", "provider_operations_reviewer"):
        assert f"'{role}'" in sql


def test_provider_workflow_is_fail_closed_and_auditable():
    sql = MIGRATION.read_text(encoding="utf-8")
    assert "external_calls_enabled boolean NOT NULL DEFAULT false" in sql
    assert "production_enabled_by_admin_id=selected_by_admin_id" in sql
    assert "provider_authorization_one_role_per_reviewer_idx" in sql
    assert "review_cycle integer NOT NULL DEFAULT 1" in sql
    assert "UNIQUE (integration_id,review_cycle,review_type,reviewer_user_id)" in sql
    assert "provider_authorization_reviews_no_mutation" in sql
    assert "CREATE TABLE IF NOT EXISTS provider_authorization_events" in sql
    assert "provider_authorization_events_no_mutation" in sql
    assert "sandbox_authorised_by_admin_id" in sql
    assert "sandbox_evidence_reference" in sql
    assert "validate_provider_authorization_reviewer" in sql
    assert "validate_provider_authorization_workflow" in sql
    assert "BEFORE UPDATE OR DELETE" in sql
    assert "ON DELETE RESTRICT" in sql
    assert "VALUES ('0007_provider_authorization_workflow')" in sql
