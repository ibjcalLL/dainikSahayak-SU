-- Admin-controlled provider lifecycle with independent specialist approvals.
-- Runtime activation remains disabled until authenticated admin APIs are implemented.
ALTER TABLE role_assignments DROP CONSTRAINT IF EXISTS role_assignments_role_code_check;
ALTER TABLE role_assignments ADD CONSTRAINT role_assignments_role_code_check CHECK (
 role_code IN ('user','support_agent','administrator','service_operator',
 'provider_eligibility_reviewer','provider_legal_reviewer','provider_privacy_reviewer',
 'provider_security_reviewer','provider_operations_reviewer'));

CREATE TABLE IF NOT EXISTS provider_authorization_workflows (
 integration_id text PRIMARY KEY CHECK (integration_id ~ '^INT-(0[1-9]|1[0-4])$'),
 provider_name text NOT NULL CHECK (length(provider_name) BETWEEN 2 AND 160),
 selected_by_admin_id uuid NOT NULL REFERENCES user_accounts(id),
 review_cycle integer NOT NULL DEFAULT 1 CHECK (review_cycle > 0),
 workflow_status text NOT NULL DEFAULT 'candidate_identified'
 CHECK (workflow_status IN ('candidate_identified','eligibility_approved','sandbox_authorised','security_approved','pilot_approved','production_approved','suspended','rejected')),
 external_calls_enabled boolean NOT NULL DEFAULT false,
 selected_at timestamptz NOT NULL DEFAULT now(), updated_at timestamptz NOT NULL DEFAULT now(),
 production_enabled_at timestamptz,
 production_enabled_by_admin_id uuid REFERENCES user_accounts(id),
 suspended_reason text,
 CHECK (NOT external_calls_enabled OR (workflow_status='production_approved' AND production_enabled_at IS NOT NULL AND production_enabled_by_admin_id=selected_by_admin_id)));

CREATE TABLE IF NOT EXISTS provider_authorization_reviews (
 id uuid PRIMARY KEY,
 integration_id text NOT NULL REFERENCES provider_authorization_workflows(integration_id) ON DELETE RESTRICT,
 review_cycle integer NOT NULL CHECK (review_cycle > 0),
 review_type text NOT NULL CHECK (review_type IN ('eligibility','legal','privacy','security','operations')),
 reviewer_user_id uuid NOT NULL REFERENCES user_accounts(id),
 decision text NOT NULL CHECK (decision IN ('approved','rejected')),
 evidence_reference text NOT NULL CHECK (length(evidence_reference) BETWEEN 1 AND 512),
 decided_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE (integration_id,review_cycle,review_type,reviewer_user_id));
-- One human cannot occupy multiple independent reviewer seats for an integration.
CREATE UNIQUE INDEX IF NOT EXISTS provider_authorization_one_role_per_reviewer_idx
 ON provider_authorization_reviews(integration_id,review_cycle,reviewer_user_id);
CREATE INDEX IF NOT EXISTS provider_authorization_reviews_lookup_idx
 ON provider_authorization_reviews(integration_id,review_type,decided_at DESC);
CREATE INDEX IF NOT EXISTS provider_authorization_workflows_status_idx
 ON provider_authorization_workflows(workflow_status,updated_at DESC);

-- Append-only journal; callers must insert each event in the same transaction as
-- its state/review change. Store evidence references, never secrets or payloads.
CREATE TABLE IF NOT EXISTS provider_authorization_events (
 id uuid PRIMARY KEY,
 integration_id text NOT NULL REFERENCES provider_authorization_workflows(integration_id) ON DELETE RESTRICT,
 actor_user_id uuid NOT NULL REFERENCES user_accounts(id),
 action text NOT NULL CHECK (length(action) BETWEEN 1 AND 64),
 previous_status text, resulting_status text NOT NULL,
 evidence_reference text,
 correlation_id text NOT NULL CHECK (length(correlation_id) BETWEEN 1 AND 128),
 occurred_at timestamptz NOT NULL DEFAULT now());
DROP TRIGGER IF EXISTS provider_authorization_reviews_no_mutation ON provider_authorization_reviews;
CREATE TRIGGER provider_authorization_reviews_no_mutation
 BEFORE UPDATE OR DELETE ON provider_authorization_reviews
 FOR EACH ROW EXECUTE FUNCTION reject_provider_authorization_event_mutation();

CREATE INDEX IF NOT EXISTS provider_authorization_events_history_idx
 ON provider_authorization_events(integration_id,occurred_at DESC);

CREATE OR REPLACE FUNCTION reject_provider_authorization_event_mutation()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 RAISE EXCEPTION 'provider authorization events are append-only';
END;
$$;
DROP TRIGGER IF EXISTS provider_authorization_events_no_mutation ON provider_authorization_events;
CREATE TRIGGER provider_authorization_events_no_mutation
 BEFORE UPDATE OR DELETE ON provider_authorization_events
 FOR EACH ROW EXECUTE FUNCTION reject_provider_authorization_event_mutation();

INSERT INTO schema_migrations(version) VALUES ('0007_provider_authorization_workflow')
ON CONFLICT (version) DO NOTHING;
