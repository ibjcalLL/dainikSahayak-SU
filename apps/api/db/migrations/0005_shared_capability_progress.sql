-- Record partial delivery honestly; catalogue presence is not implementation evidence.
UPDATE shared_capability_catalog
SET lifecycle_status = 'in_development',
    updated_at = now()
WHERE capability_id IN (2, 3, 5, 13, 16, 17, 18, 19, 34)
  AND lifecycle_status = 'planned';

INSERT INTO schema_migrations(version)
VALUES ('0005_shared_capability_progress')
ON CONFLICT (version) DO NOTHING;
