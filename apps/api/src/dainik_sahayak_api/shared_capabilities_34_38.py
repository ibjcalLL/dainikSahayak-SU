from __future__ import annotations
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator
router = APIRouter(prefix="/api/v1/shared", tags=["sr03-34-38-platform-guardrails"])
class BandwidthRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    network_class: Literal["slow_2g","3g","4g","wifi","offline"]
    payload_bytes: int = Field(ge=0, le=10_000_000)
    user_data_saver: bool = False
@router.post("/sr03/34/bandwidth/plan")
def bandwidth_plan(payload: BandwidthRequest) -> dict[str, object]:
    budgets={"slow_2g":32768,"3g":131072,"4g":524288,"wifi":2097152,"offline":0}
    budget=0 if payload.user_data_saver else budgets[payload.network_class]
    return {"network_class":payload.network_class,"recommended_payload_bytes":budget,"payload_within_budget":payload.payload_bytes<=budget,"recommendation":"defer_or_use_text" if payload.payload_bytes>budget else "within_declared_budget","measurement":"policy_estimate_not_network_measurement"}
class RiskSignalRequest(BaseModel):
    model_config=ConfigDict(extra="forbid")
    event_type: Literal["login","export","payment_intent","profile_change","unknown"]
    failed_attempts:int=Field(ge=0,le=1000)
    new_device:bool=False
    high_value_action:bool=False
@router.post("/sr03/35/risk/signals")
def risk_signals(payload:RiskSignalRequest)->dict[str,object]:
    signals=[]
    if payload.failed_attempts>=5: signals.append("repeated_failed_attempts")
    if payload.new_device: signals.append("new_device_context")
    if payload.high_value_action: signals.append("high_impact_action_context")
    if payload.event_type=="unknown": signals.append("unknown_event_type")
    return {"signals":signals,"signal_count":len(signals),"risk_band":"review_required" if signals else "no_rule_triggered","decision":"none","blocked":False,"fraud_finding":False,"notice":"Rule signals are not a fraud finding or eligibility decision."}
class BackupManifestRequest(BaseModel):
    model_config=ConfigDict(extra="forbid")
    backup_id:str=Field(min_length=8,max_length=80,pattern=r"^[A-Za-z0-9_-]+$")
    schema_version:str=Field(min_length=1,max_length=32)
    record_count:int=Field(ge=0,le=1_000_000)
    encrypted:bool
    checksum_present:bool
@router.post("/sr03/36/backup/manifest/validate")
def validate_backup_manifest(payload:BackupManifestRequest)->dict[str,object]:
    issues=[]
    if not payload.encrypted: issues.append("encryption_not_confirmed")
    if not payload.checksum_present: issues.append("integrity_checksum_missing")
    return {"manifest_valid":not issues,"issues":issues,"backup_created":False,"restore_performed":False,"notice":"Manifest validation only; no backup bytes were stored or restored."}
class QualitySnapshotRequest(BaseModel):
    model_config=ConfigDict(extra="forbid")
    service_id:str=Field(min_length=2,max_length=80,pattern=r"^[a-zA-Z0-9_-]+$")
    total_requests:int=Field(ge=0,le=10_000_000)
    failed_requests:int=Field(ge=0,le=10_000_000)
    latency_p95_ms:int=Field(ge=0,le=600_000)
    @field_validator("failed_requests")
    @classmethod
    def failures_not_above_total(cls,value:int,info):
        total=info.data.get("total_requests")
        if total is not None and value>total: raise ValueError("failed_requests cannot exceed total_requests")
        return value
@router.post("/sr03/37/quality/summary")
def quality_summary(payload:QualitySnapshotRequest)->dict[str,object]:
    rate=round(payload.failed_requests/payload.total_requests*100,2) if payload.total_requests else 0.0
    return {"service_id":payload.service_id,"failure_rate_percent":rate,"latency_p95_ms_reported":payload.latency_p95_ms,"quality_band":"degraded" if rate>=5 or payload.latency_p95_ms>=3000 else "within_policy","source":"caller_supplied_aggregate","availability_verified":False}
class AdminPolicyPreviewRequest(BaseModel):
    model_config=ConfigDict(extra="forbid")
    actor_role:Literal["anonymous","user","support","operator","administrator"]
    requested_action:Literal["read_public_status","read_own_data","export_own_data","manage_users","change_provider","change_security_policy"]
    authenticated:bool
    mfa_verified:bool=False
@router.post("/sr03/38/admin/policy-preview")
def admin_policy_preview(payload:AdminPolicyPreviewRequest)->dict[str,object]:
    privileged=payload.requested_action in {"manage_users","change_provider","change_security_policy"}
    allowed=(payload.authenticated and payload.actor_role=="administrator" and payload.mfa_verified) if privileged else (payload.authenticated if payload.requested_action!="read_public_status" else True)
    return {"policy_preview":"allow_candidate" if allowed else "deny","enforcement_performed":False,"session_verified":False,"notice":"Policy preview only; this endpoint does not authenticate, authorise or execute privileged operations."}
