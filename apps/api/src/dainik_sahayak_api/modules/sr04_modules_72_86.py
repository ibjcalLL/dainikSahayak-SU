"""Fail-closed preparation APIs for SR-04 modules 72–86.

These endpoints validate minimal user-entered planning metadata only. They do not
store financial, educational, health or identity records, connect providers,
make tax/clinical/insurance decisions, or perform external actions.
"""
from datetime import date
from decimal import Decimal, InvalidOperation
import math
import re
from typing import Any
import unicodedata

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(tags=["sr04-modules-72-86"])

CONTRACTS: dict[str, tuple[str, ...]] = {
    "mod_72": ("period_label", "record_kind", "document_label", "record_date", "currency", "amount"),
    "mod_73": ("item_label", "sku_masked", "quantity", "unit", "reorder_threshold", "record_date"),
    "mod_74": ("vendor_label", "category", "contact_label", "terms_label", "review_date"),
    "mod_75": ("customer_label", "segment", "contact_preference", "next_follow_up_date", "consent_to_contact"),
    "mod_76": ("period_label", "metric_name", "metric_value", "currency", "source_label"),
    "mod_77": ("course_label", "provider_label", "start_date", "target_date", "progress_percent", "status"),
    "mod_78": ("exam_label", "subject_label", "study_date", "topic_label", "target_score"),
    "mod_79": ("role_label", "interview_date", "practice_topic", "practice_status"),
    "mod_80": ("skill_label", "target_role", "learning_action", "target_date", "progress_percent"),
    "mod_81": ("class_label", "session_date", "attendance_status", "student_reference_masked"),
    # Health-related contracts deliberately exclude diagnoses, symptoms, reports,
    # medication, treatment and other clinical content.
    "mod_82": ("provider_label", "appointment_date", "appointment_mode", "visit_purpose_label"),
    "mod_83": ("document_label", "document_kind", "document_date", "owner_reference_masked"),
    "mod_84": ("vaccine_label", "planned_date", "person_reference_masked", "status"),
    "mod_85": ("policy_label", "claim_reference_masked", "claim_date", "claim_stage"),
    "mod_86": ("activity_label", "activity_date", "duration_minutes", "water_ml", "self_reported_note"),
}
REQUIRED: dict[str, tuple[str, ...]] = {
    "mod_72": ("period_label", "record_kind", "record_date"),
    "mod_73": ("item_label", "quantity", "unit"),
    "mod_74": ("vendor_label", "category"),
    "mod_75": ("customer_label", "segment"),
    "mod_76": ("period_label", "metric_name", "metric_value"),
    "mod_77": ("course_label", "start_date"),
    "mod_78": ("exam_label", "subject_label", "study_date"),
    "mod_79": ("role_label", "practice_topic"),
    "mod_80": ("skill_label", "target_role"),
    "mod_81": ("class_label", "session_date", "attendance_status"),
    "mod_82": ("provider_label", "appointment_date", "appointment_mode"),
    "mod_83": ("document_label", "document_kind"),
    "mod_84": ("vaccine_label", "planned_date", "status"),
    "mod_85": ("policy_label", "claim_stage"),
    "mod_86": ("activity_label", "activity_date"),
}
DATE_FIELDS = {"record_date", "review_date", "next_follow_up_date", "start_date", "target_date", "study_date", "interview_date", "session_date", "appointment_date", "document_date", "planned_date", "claim_date", "activity_date"}

class PreparationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    fields: dict[str, Any] = Field(min_length=1, max_length=12)

    @field_validator("fields")
    @classmethod
    def validate_bounded_values(cls, values: dict[str, Any]) -> dict[str, Any]:
        for key, value in values.items():
            if not isinstance(key, str) or len(key) > 48 or not key.replace("_", "").isalnum():
                raise ValueError("Field names must be bounded identifiers.")
            if isinstance(value, str):
                cleaned = unicodedata.normalize("NFC", value).strip()
                if not cleaned or len(cleaned) > 300 or any(unicodedata.category(c) in {"Cc", "Cs"} for c in cleaned):
                    raise ValueError("Text must be non-empty, bounded and free of control characters.")
                values[key] = cleaned
            elif value is not None and not isinstance(value, (int, float, bool)):
                raise ValueError("Nested objects and unsupported values are not accepted.")
        return values

def prepare(module: str, payload: PreparationInput) -> dict[str, Any]:
    fields = payload.fields
    unknown = sorted(set(fields) - set(CONTRACTS[module]))
    missing = [key for key in REQUIRED[module] if key not in fields]
    if unknown:
        raise ValueError("Unsupported fields: " + ", ".join(unknown))
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))
    for key, value in fields.items():
        if key in DATE_FIELDS and value is not None:
            try:
                text_value = str(value)
                if not re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", text_value):
                    raise ValueError
                date.fromisoformat(text_value)
            except (ValueError, TypeError):
                raise ValueError(f"{key} must be an ISO date (YYYY-MM-DD).")
    for key in {"amount", "metric_value", "target_score"}:
        if key in fields:
            try:
                number = Decimal(str(fields[key]))
            except (InvalidOperation, ValueError):
                raise ValueError(f"{key} must be numeric.")
            if not number.is_finite() or number < 0 or number > Decimal("1000000000000"):
                raise ValueError(f"{key} is outside the supported non-negative range.")
    for key in {"quantity", "reorder_threshold", "progress_percent", "duration_minutes", "water_ml"}:
        if key in fields:
            value = fields[key]
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or value < 0
                or value > 1000000
            ):
                raise ValueError(f"{key} must be a finite, bounded non-negative number.")
    if module == "mod_75" and fields.get("consent_to_contact") is not True:
        raise ValueError("Explicit contact consent is required.")
    if module == "mod_81" and fields["attendance_status"] not in {"present", "absent", "excused", "unknown"}:
        raise ValueError("attendance_status is not supported.")
    if module in {"mod_77", "mod_80"} and "progress_percent" in fields and fields["progress_percent"] > 100:
        raise ValueError("progress_percent must not exceed 100.")
    return {
        "module_code": module,
        "workflow_status": "validated_metadata_preview",
        "record": fields,
        "persisted": False,
        "provider_connected": False,
        "clinical_or_tax_decision_made": False,
        "external_action_performed": False,
        "formal_acceptance": "not_accepted",
        "notice": "Metadata preview only. No sensitive record storage, provider verification, tax/clinical/insurance decision or external action occurred.",
    }

def _handler(module: str):
    def handler(payload: PreparationInput):
        try:
            return prepare(module, payload)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
    handler.__name__ = f"prepare_{module}"
    return handler

for _module in CONTRACTS:
    router.add_api_route(f"/api/v1/modules/{_module}/prepare", _handler(_module), methods=["POST"], name=f"prepare_{_module}")
