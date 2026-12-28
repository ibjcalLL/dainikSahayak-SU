"""Validate backup manifests and verify artifact bytes before restore.

This module does not create, encrypt, upload or restore backups. It validates
the integrity metadata a future backup adapter must supply.
"""
from __future__ import annotations

import hashlib
import hmac
import re
import uuid
from dataclasses import dataclass
from datetime import datetime

_SHA256 = re.compile(r"^[0-9a-f]{64}$", re.ASCII)
_VERSION = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$", re.ASCII)
_KEY_REFERENCE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}$", re.ASCII)
_MAX_ARTIFACT_BYTES = 10 * 1024 * 1024 * 1024


@dataclass(frozen=True, slots=True)
class BackupManifest:
    backup_id: uuid.UUID
    scope: str
    schema_version: str
    created_at: datetime
    artifact_size_bytes: int
    artifact_sha256: str
    encryption: str
    key_reference: str
    parent_backup_id: uuid.UUID | None = None


def validate_backup_manifest(manifest: BackupManifest) -> BackupManifest:
    """Reject incomplete, ambiguous or unsafe backup metadata."""
    if not isinstance(manifest, BackupManifest):
        raise ValueError("backup manifest has an invalid type")
    if not isinstance(manifest.backup_id, uuid.UUID):
        raise ValueError("backup_id must be a UUID")
    if manifest.scope not in {"full", "incremental"}:
        raise ValueError("backup scope must be full or incremental")
    if not isinstance(manifest.schema_version, str) or not _VERSION.fullmatch(manifest.schema_version):
        raise ValueError("schema_version must use numeric semantic versioning")
    if not isinstance(manifest.created_at, datetime) or manifest.created_at.tzinfo is None or manifest.created_at.utcoffset() is None:
        raise ValueError("created_at must be timezone-aware")
    if type(manifest.artifact_size_bytes) is not int or not 1 <= manifest.artifact_size_bytes <= _MAX_ARTIFACT_BYTES:
        raise ValueError("artifact size is outside the permitted range")
    if not isinstance(manifest.artifact_sha256, str) or not _SHA256.fullmatch(manifest.artifact_sha256):
        raise ValueError("artifact_sha256 must be a lowercase SHA-256 digest")
    if manifest.encryption != "AES-256-GCM":
        raise ValueError("backup artifact must declare AES-256-GCM encryption")
    if not isinstance(manifest.key_reference, str) or not _KEY_REFERENCE.fullmatch(manifest.key_reference):
        raise ValueError("key_reference must be a non-secret key identifier")
    if manifest.scope == "full" and manifest.parent_backup_id is not None:
        raise ValueError("full backups cannot declare a parent backup")
    if manifest.scope == "incremental" and not isinstance(manifest.parent_backup_id, uuid.UUID):
        raise ValueError("incremental backups require a parent backup UUID")
    if manifest.parent_backup_id == manifest.backup_id:
        raise ValueError("backup cannot be its own parent")
    return manifest


def verify_backup_artifact(manifest: BackupManifest, artifact: bytes) -> bool:
    """Verify byte length and SHA-256 before any restore adapter consumes data."""
    validate_backup_manifest(manifest)
    if not isinstance(artifact, bytes):
        return False
    if len(artifact) != manifest.artifact_size_bytes:
        return False
    actual = hashlib.sha256(artifact).hexdigest()
    return hmac.compare_digest(actual, manifest.artifact_sha256)
