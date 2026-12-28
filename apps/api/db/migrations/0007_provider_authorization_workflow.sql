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
 sandbox_authorised_by_admin_id uuid REFERENCES user_accounts(id),
 sandbox_evidence_reference text,
 production_enabled_at timestamptz,
 production_enabled_by_admin_id uuid REFERENCES user_accounts(id),
 suspended_reason text,
 CHECK (workflow_status <> 'sandbox_authorised' OR
   (sandbox_authorised_by_admin_id = selected_by_admin_id
    AND sandbox_evidence_reference IS NOT NULL
    AND length(sandbox_evidence_reference) BETWEEN 1 AND 512)),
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

-- Enforce live account status and server-assigned roles at the database boundary.
CREATE OR REPLACE FUNCTION validate_provider_authorization_reviewer()
RETURNS trigger LANGUAGE plpgsql AS $
DECLARE
  selecting_admin uuid;
  current_cycle integer;
  required_role text;
  reviewer_status text;
BEGIN
  SELECT selected_by_admin_id, review_cycle
    INTO selecting_admin, current_cycle
    FROM provider_authorization_workflows
    WHERE integration_id = NEW.integration_id
    FOR KEY SHARE;
  IF selecting_admin IS NULL OR NEW.reviewer_user_id = selecting_admin THEN
    RAISE EXCEPTION 'selecting administrator cannot review provider authorization';
  END IF;
  IF NEW.review_cycle <> current_cycle THEN
    RAISE EXCEPTION 'provider review must belong to current review cycle';
  END IF;
  required_role := CASE NEW.review_type
    WHEN 'eligibility' THEN 'provider_eligibility_reviewer'
    WHEN 'legal' THEN 'provider_legal_reviewer'
    WHEN 'privacy' THEN 'provider_privacy_reviewer'
    WHEN 'security' THEN 'provider_security_reviewer'
    WHEN 'operations' THEN 'provider_operations_reviewer'
  END;
  SELECT account_status INTO reviewer_status FROM user_accounts WHERE id = NEW.reviewer_user_id;
  IF reviewer_status IS DISTINCT FROM 'active'
    OR NOT EXISTS (SELECT 1 FROM role_assignments
      WHERE user_id = NEW.reviewer_user_id AND role_code = required_role) THEN
    RAISE EXCEPTION 'reviewer must have an active account and assigned specialist role';
  END IF;
  RETURN NEW;
END;
$;
DROP TRIGGER IF EXISTS provider_authorization_reviewer_validate ON provider_authorization_reviews;
CREATE TRIGGER provider_authorization_reviewer_validate
  BEFORE INSERT OR UPDATE ON provider_authorization_reviews
  FOR EACH ROW EXECUTE FUNCTION validate_provider_authorization_reviewer();

CREATE OR REPLACE FUNCTION validate_provider_authorization_workflow()
RETURNS trigger LANGUAGE plpgsql AS $
DECLARE
  admin_status text;
  review_type_count integer;
  reviewer_count integer;
BEGIN
  SELECT account_status INTO admin_status FROM user_accounts WHERE id = NEW.selected_by_admin_id;
  IF admin_status IS DISTINCT FROM 'active'
    OR NOT EXISTS (SELECT 1 FROM role_assignments
      WHERE user_id = NEW.selected_by_admin_id AND role_code = 'administrator') THEN
    RAISE EXCEPTION 'provider control head must be an active assigned administrator';
  END IF;
  IF NEW.workflow_status = 'sandbox_authorised' THEN
    IF NEW.sandbox_authorised_by_admin_id <> NEW.selected_by_admin_id
      OR NEW.sandbox_evidence_reference IS NULL
      OR NOT EXISTS (SELECT 1 FROM provider_authorization_reviews
        WHERE integration_id=NEW.integration_id AND review_cycle=NEW.review_cycle
          AND review_type='eligibility' AND decision='approved')
      OR NOT EXISTS (SELECT 1 FROM provider_authorization_reviews
        WHERE integration_id=NEW.integration_id AND review_cycle=NEW.review_cycle
          AND review_type='legal' AND decision='approved')
      OR NOT EXISTS (SELECT 1 FROM provider_authorization_reviews
        WHERE integration_id=NEW.integration_id AND review_cycle=NEW.review_cycle
          AND review_type='privacy' AND decision='approved') THEN
      RAISE EXCEPTION 'sandbox requires selecting admin, provider grant evidence and eligibility/legal/privacy approvals';
    END IF;
  END IF;
  IF NEW.external_calls_enabled THEN
    SELECT count(DISTINCT review_type), count(DISTINCT reviewer_user_id)
      INTO review_type_count, reviewer_count
      FROM provider_authorization_reviews
      WHERE integration_id = NEW.integration_id
        AND review_cycle = NEW.review_cycle
        AND decision = 'approved';
    IF NEW.workflow_status <> 'production_approved'
      OR NEW.production_enabled_at IS NULL
      OR NEW.production_enabled_by_admin_id <> NEW.selected_by_admin_id
      OR review_type_count <> 5 OR reviewer_count <> 5 THEN
      RAISE EXCEPTION 'production activation requires five distinct approved reviewer seats and selecting administrator';
    END IF;
  END IF;
  RETURN NEW;
END;
$;
DROP TRIGGER IF EXISTS provider_authorization_workflow_validate ON provider_authorization_workflows;
CREATE TRIGGER provider_authorization_workflow_validate
  BEFORE INSERT OR UPDATE ON provider_authorization_workflows
  FOR EACH ROW EXECUTE FUNCTION validate_provider_authorization_workflow();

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
