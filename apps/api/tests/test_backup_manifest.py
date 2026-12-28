import hashlib
from dataclasses import replace
from datetime import datetime, timezone
import uuid

import pytest

from dainik_sahayak_api.backup_manifest import BackupManifest, validate_backup_manifest, verify_backup_artifact


def manifest(**changes):
    artifact = b"synthetic encrypted backup"
    values = {
        "backup_id": uuid.uuid4(),
        "scope": "full",
        "schema_version": "1.0.0",
        "created_at": datetime(2026, 12, 28, tzinfo=timezone.utc),
        "artifact_size_bytes": len(artifact),
        "artifact_sha256": hashlib.sha256(artifact).hexdigest(),
        "encryption": "AES-256-GCM",
        "key_reference": "kms:backup-key:v1",
    }
    values.update(changes)
    return BackupManifest(**values)


def test_valid_full_backup_manifest_and_artifact_verify():
    artifact = b"synthetic encrypted backup"
    candidate = manifest()
    assert validate_backup_manifest(candidate) is candidate
    assert verify_backup_artifact(candidate, artifact)


def test_artifact_length_or_digest_mismatch_fails_closed():
    candidate = manifest()
    assert not verify_backup_artifact(candidate, b"tampered")
    assert not verify_backup_artifact(candidate, b"synthetic encrypted backup!")


def test_incremental_backup_requires_distinct_parent_id():
    parent = uuid.uuid4()
    assert validate_backup_manifest(manifest(scope="incremental", parent_backup_id=parent))
    with pytest.raises(ValueError, match="require a parent"):
        validate_backup_manifest(manifest(scope="incremental"))
    candidate = manifest()
    with pytest.raises(ValueError, match="own parent"):
        validate_backup_manifest(replace(candidate, scope="incremental", parent_backup_id=candidate.backup_id))


@pytest.mark.parametrize("changes, message", [
    ({"schema_version": "latest"}, "semantic versioning"),
    ({"created_at": datetime(2026, 12, 28)}, "timezone-aware"),
    ({"artifact_size_bytes": 0}, "artifact size"),
    ({"artifact_sha256": "z" * 64}, "SHA-256"),
    ({"encryption": "none"}, "AES-256-GCM"),
    ({"key_reference": "raw-secret-value with spaces"}, "non-secret key identifier"),
    ({"scope": "unknown"}, "scope"),
])
def test_invalid_manifest_metadata_is_rejected(changes, message):
    with pytest.raises(ValueError, match=message):
        validate_backup_manifest(manifest(**changes))


def test_verifier_rejects_non_bytes_artifact():
    assert not verify_backup_artifact(manifest(), "not bytes")
