"""Fail-closed preparation previews for SR-04 modules 87–102.

These routes validate small, user-entered metadata envelopes only. They do not
persist records, access external providers, execute transactions, submit legal
or government filings, store credentials/secrets, edit files, or publish listings.
"""
from datetime import date
from math import isfinite
from re import fullmatch
from typing import Any
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

from ..preparation_http import make_preparation_handler

router = APIRouter(tags=["sr04-modules-87-102"])

CONTRACTS: dict[str, tuple[str, ...]] = {
    "mod_87": ("plot_label", "area_value", "area_unit", "crop_label", "season_label", "sowing_date", "harvest_date", "soil_note"),
    "mod_88": ("plot_label", "crop_stage", "irrigation_method", "water_source_label", "water_reading", "reading_unit", "observation_date", "schedule_preference"),
    "mod_89": ("task_label", "plot_label", "worker_reference_masked", "assignment_date", "hours", "agreed_wage_note", "attendance_status", "completion_note"),
    "mod_90": ("policy_reference_masked", "insurer_label", "crop_label", "season_label", "event_date", "observation_note", "evidence_label", "notice_date"),
    "mod_91": ("group_label", "locality", "purpose", "member_reference_masked", "member_role", "membership_status", "meeting_date", "agenda_label"),
    "mod_92": ("agency_label", "application_category", "reference_masked", "submission_date", "status_label", "observation_date", "source_label"),
    "mod_93": ("public_authority", "subject", "information_period", "question_text", "response_language", "applicant_reviewed"),
    "mod_94": ("seller_or_provider_label", "product_or_service", "purchase_date", "issue_category", "issue_summary", "desired_resolution", "evidence_label"),
    "mod_95": ("document_type", "sender_role", "recipient_role", "issue_summary", "event_date", "requested_response_date", "source_reference"),
    "mod_96": ("listing_name", "service_category", "locality", "public_contact", "hours_note", "source_reference", "verified_date", "listing_status"),
    "mod_97": ("purpose", "audience", "tone", "language", "subject", "draft_text", "recipient_syntax_checked"),
    "mod_98": ("source_label", "operation", "output_format", "page_or_frame_count", "redaction_requested", "preview_confirmed"),
    "mod_99": ("format", "payload_text", "human_label", "error_correction", "destination_previewed"),
    # Credential material is intentionally not part of this module's contract.
    "mod_100": ("service_nickname", "account_category", "safety_task", "completion_date", "review_date", "user_reported_complete"),
    "mod_101": ("source_label", "input_format", "output_format", "operation", "quality_preset", "estimated_size_bytes", "output_previewed"),
    "mod_102": ("seller_display_label", "locality", "product_label", "category", "provenance_statement", "price_amount", "currency", "listing_state"),
}
REQUIRED: dict[str, tuple[str, ...]] = {
    "mod_87": ("plot_label", "area_value", "area_unit", "crop_label", "season_label"),
    "mod_88": ("plot_label", "irrigation_method", "water_source_label", "observation_date"),
    "mod_89": ("task_label", "assignment_date", "attendance_status"),
    "mod_90": ("policy_reference_masked", "event_date", "observation_note"),
    "mod_91": ("group_label", "locality", "purpose"),
    "mod_92": ("agency_label", "application_category", "status_label", "observation_date"),
    "mod_93": ("public_authority", "subject", "question_text", "response_language", "applicant_reviewed"),
    "mod_94": ("seller_or_provider_label", "issue_category", "issue_summary", "desired_resolution"),
    "mod_95": ("document_type", "sender_role", "recipient_role", "issue_summary"),
    "mod_96": ("listing_name", "service_category", "locality", "listing_status"),
    "mod_97": ("purpose", "audience", "tone", "language", "draft_text"),
    "mod_98": ("source_label", "operation", "output_format"),
    "mod_99": ("format", "payload_text", "human_label"),
    "mod_100": ("service_nickname", "account_category", "safety_task"),
    "mod_101": ("source_label", "input_format", "output_format", "operation"),
    "mod_102": ("seller_display_label", "locality", "product_label", "category", "listing_state"),
}
DATE_FIELDS = {"sowing_date", "harvest_date", "observation_date", "assignment_date", "event_date", "notice_date", "meeting_date", "submission_date", "purchase_date", "requested_response_date", "verified_date", "completion_date", "review_date"}

class PreparationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    fields: dict[str, Any] = Field(min_length=1, max_length=12)

    @field_validator("fields")
    @classmethod
    def validate_values(cls, values: dict[str, Any]) -> dict[str, Any]:
        for key, value in values.items():
            if not isinstance(key, str) or len(key) > 48 or not key.replace("_", "").isalnum():
                raise ValueError("Field names must be bounded identifiers.")
            if isinstance(value, str):
                cleaned = unicodedata.normalize("NFC", value).strip()
                if not cleaned or len(cleaned) > 1000 or any(unicodedata.category(c) in {"Cc", "Cs"} for c in cleaned):
                    raise ValueError("Text must be non-empty, bounded and free of control characters.")
                values[key] = cleaned
            elif value is not None and not isinstance(value, (int, float, bool)):
                raise ValueError("Nested objects, files and unsupported values are not accepted.")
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
            text_value = str(value)
            if not fullmatch(r"\\d{4}-\\d{2}-\\d{2}", text_value):
                raise ValueError(f"{key} must use exact YYYY-MM-DD format.")
            try:
                date.fromisoformat(text_value)
            except (ValueError, TypeError):
                raise ValueError(f"{key} must be a valid ISO calendar date (YYYY-MM-DD).")
    for key in {"area_value", "water_reading", "hours", "price_amount", "estimated_size_bytes", "page_or_frame_count"}:
        if key in fields:
            value = fields[key]
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or value < 0 or value > 1000000000000:
                raise ValueError(f"{key} must be a finite, bounded non-negative number.")
    if module == "mod_89" and fields.get("attendance_status") not in {"present", "absent", "excused", "unknown"}:
        raise ValueError("attendance_status is not supported.")
    if module == "mod_91" and "membership_status" in fields and fields["membership_status"] not in {"invited", "active", "suspended", "exited"}:
        raise ValueError("membership_status is not supported.")
    if module == "mod_93" and fields.get("applicant_reviewed") is not True:
        raise ValueError("Applicant review must be explicitly confirmed before draft preparation.")
    if module == "mod_97" and "recipient_syntax_checked" in fields and not isinstance(fields["recipient_syntax_checked"], bool):
        raise ValueError("recipient_syntax_checked must be boolean.")
    if module == "mod_98" and fields.get("redaction_requested") is True:
        raise ValueError("Redaction is not performed by this metadata-only preview endpoint.")
    if module == "mod_99" and fields.get("destination_previewed") is True:
        raise ValueError("Destination preview is a client-side confirmation; this endpoint does not open links.")
    if module == "mod_100":
        forbidden = {"password", "passphrase", "otp", "pin", "cvv", "recovery_code", "private_key", "secret"}
        if any(any(token in key.casefold() for token in forbidden) for key in fields):
            raise ValueError("Credential and recovery secrets are never accepted.")
    if module == "mod_102" and "price_amount" in fields and fields.get("currency") not in {"INR"}:
        raise ValueError("Only the domestic INR listing preview is supported in this phase.")
    return {
        "module_code": module,
        "workflow_status": "validated_metadata_preview",
        "record": fields,
        "persisted": False,
        "provider_connected": False,
        "external_action_performed": False,
        "credential_material_accepted": False,
        "payment_or_funds_handled": False,
        "file_content_processed": False,
        "formal_acceptance": "not_accepted",
        "notice": "Metadata preview only. No persistence, provider verification, legal determination, file processing, credential handling, payment or external action occurred.",
    }

for _module in CONTRACTS:
    router.add_api_route(f"/api/v1/modules/{_module}/prepare", make_preparation_handler(_module, prepare, PreparationInput), methods=["POST"], name=f"prepare_{_module}")
