"""Bounded, fail-closed preparation APIs for SR-04 modules 57–71.

These routes validate user-entered planning/record metadata only. They do not
persist records, contact providers, dispatch help, schedule notifications,
make eligibility/diagnostic/credit decisions, or perform bank integrations.
"""
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(tags=["sr04-modules-57-71"])

# Per-module allow-lists prevent arbitrary sensitive payloads and make each
# route's deliberately narrow contract explicit.
CONTRACTS: dict[str, tuple[str, ...]] = {
    "mod_57": ("product", "brand_or_variety", "market", "location", "quoted_price", "unit", "quote_date", "source_label"),
    "mod_58": ("equipment", "rental_start", "rental_end", "hours_estimate", "location", "provider_label", "quoted_cost"),
    "mod_59": ("species", "animal_count", "record_date", "feed_note", "observation_note", "location"),
    "mod_60": ("item", "seller_label", "price", "currency", "location", "description", "listing_status"),
    "mod_61": ("activity", "species", "stock_count", "record_date", "feed_note", "observation_note", "location"),
    "mod_62": ("contact_label", "relationship_label", "sharing_opt_in", "preferred_language", "emergency_note"),
    "mod_63": ("document_label", "document_category", "owner_label", "masked_reference", "expiry_date", "sharing_scope"),
    "mod_64": ("asset_label", "maintenance_task", "due_date", "warranty_expiry", "provider_label", "estimated_cost", "notes"),
    "mod_65": ("item", "category", "owner_label", "purchase_date", "purchase_price", "warranty_expiry", "masked_serial", "location"),
    "mod_66": ("task", "assignee_label", "due_date", "priority", "recurrence", "sharing_scope"),
    "mod_67": ("origin", "destination", "travel_date", "travel_mode", "traveller_count", "budget_amount", "accessibility_notes", "stops"),
    "mod_68": ("goal", "habit", "frequency", "target_value", "start_date", "review_date", "reflection"),
    "mod_69": ("occasion_label", "occasion_date", "calendar_system", "reminder_offsets_days", "language", "greeting_preference"),
    "mod_70": ("obligation_label", "principal", "annual_rate_percent", "start_date", "due_date", "payment_amount", "payment_note"),
    "mod_71": ("account_label", "transaction_date", "description", "direction", "amount", "category", "reference_masked", "source_type"),
}

REQUIRED: dict[str, tuple[str, ...]] = {
    "mod_57": ("product", "market", "location", "quoted_price", "unit", "quote_date"),
    "mod_58": ("equipment", "rental_start", "rental_end", "location"),
    "mod_59": ("species", "animal_count", "record_date"),
    "mod_60": ("item", "seller_label", "price", "location"),
    "mod_61": ("activity", "species", "stock_count", "record_date"),
    "mod_62": ("contact_label", "relationship_label", "sharing_opt_in"),
    "mod_63": ("document_label", "document_category", "owner_label", "sharing_scope"),
    "mod_64": ("asset_label", "maintenance_task", "due_date"),
    "mod_65": ("item", "category", "owner_label"),
    "mod_66": ("task", "assignee_label", "due_date", "priority"),
    "mod_67": ("origin", "destination", "travel_date", "travel_mode", "traveller_count"),
    "mod_68": ("goal", "habit", "frequency", "start_date"),
    "mod_69": ("occasion_label", "occasion_date", "calendar_system"),
    "mod_70": ("obligation_label", "principal", "annual_rate_percent", "start_date"),
    "mod_71": ("account_label", "transaction_date", "description", "direction", "amount", "source_type"),
}

class WorkflowInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    fields: dict[str, Any] = Field(min_length=1, max_length=20)

    @field_validator("fields")
    @classmethod
    def bounded_fields(cls, values: dict[str, Any]) -> dict[str, Any]:
        for key, value in values.items():
            if not isinstance(key, str) or len(key) > 48 or not key.replace("_", "").isalnum():
                raise ValueError("Field names must be bounded identifiers.")
            if isinstance(value, str):
                cleaned = unicodedata.normalize("NFC", value).strip()
                if not cleaned or len(cleaned) > 1200 or any(unicodedata.category(c) in {"Cc", "Cs"} for c in cleaned):
                    raise ValueError("Text values must be non-empty, bounded and free of control characters.")
                values[key] = cleaned
            elif isinstance(value, list):
                if len(value) > 30 or any(not isinstance(v, (str, int, float, bool)) for v in value):
                    raise ValueError("Lists must contain at most 30 simple values.")
            elif value is not None and not isinstance(value, (int, float, bool)):
                raise ValueError("Nested objects and unsupported values are not accepted.")
        return values

def _date(value: Any, field: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except (ValueError, TypeError):
        raise ValueError(f"{field} must be an ISO date (YYYY-MM-DD).")

def _amount(value: Any, field: str) -> Decimal:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{field} must be a valid decimal amount.")
    if not amount.is_finite() or amount < 0 or amount > Decimal("1000000000000"):
        raise ValueError(f"{field} is outside the supported non-negative range.")
    return amount

def prepare(module: str, payload: WorkflowInput) -> dict[str, Any]:
    allowed, required = set(CONTRACTS[module]), REQUIRED[module]
    fields = payload.fields
    unknown = sorted(set(fields) - allowed)
    missing = [key for key in required if key not in fields]
    if unknown:
        raise ValueError("Unsupported fields: " + ", ".join(unknown))
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))

    for key, value in fields.items():
        if key.endswith("_date") or key in {"rental_start", "rental_end", "due_date", "warranty_expiry", "expiry_date", "start_date", "review_date"}:
            if value is not None:
                _date(value, key)
    for key in {"quoted_price", "quoted_cost", "price", "estimated_cost", "purchase_price", "budget_amount", "principal", "payment_amount", "amount"}:
        if key in fields and fields[key] is not None:
            _amount(fields[key], key)
    for key in {"animal_count", "stock_count", "hours_estimate", "traveller_count", "target_value"}:
        if key in fields and (not isinstance(fields[key], (int, float)) or isinstance(fields[key], bool) or fields[key] < 0 or fields[key] > 1000000):
            raise ValueError(f"{key} must be a non-negative bounded number.")

    if module == "mod_58" and _date(fields["rental_end"], "rental_end") < _date(fields["rental_start"], "rental_start"):
        raise ValueError("rental_end cannot precede rental_start.")
    if module == "mod_62":
        if fields["sharing_opt_in"] is not True:
            raise ValueError("Explicit opt-in is required before including a trusted contact.")
    if module == "mod_63" and fields["sharing_scope"] not in {"private", "explicit_grant_only"}:
        raise ValueError("Document sharing must remain private or require an explicit grant.")
    if module == "mod_66" and fields["priority"] not in {"low", "normal", "high"}:
        raise ValueError("priority must be low, normal or high.")
    if module == "mod_67" and fields["travel_mode"] not in {"walk", "cycle", "transit", "rail", "bus", "car", "flight", "other"}:
        raise ValueError("travel_mode is not supported.")
    if module == "mod_69":
        offsets = fields.get("reminder_offsets_days", [])
        if not isinstance(offsets, list) or len(offsets) > 6 or any(not isinstance(v, int) or v < 0 or v > 365 for v in offsets):
            raise ValueError("reminder_offsets_days must contain at most six offsets from 0 to 365.")
    if module == "mod_70" and _amount(fields["annual_rate_percent"], "annual_rate_percent") > Decimal("100"):
        raise ValueError("annual_rate_percent must not exceed 100.")
    if module == "mod_71" and fields["direction"] not in {"credit", "debit"}:
        raise ValueError("direction must be credit or debit.")
    return {
        "module_code": module,
        "workflow_status": "validated_user_input_preview",
        "record": fields,
        "persisted": False,
        "provider_connected": False,
        "external_action_performed": False,
        "notification_status": "not_scheduled",
        "formal_acceptance": "not_accepted",
        "notice": "Validated preview only. No durable save, provider verification, external submission, payment, dispatch or notification occurred.",
    }

def _endpoint(module: str):
    def handler(payload: WorkflowInput):
        try:
            return prepare(module, payload)
        except ValueError as exc:
            from fastapi import HTTPException
            raise HTTPException(status_code=422, detail=str(exc)) from exc
    handler.__name__ = f"prepare_{module}"
    return handler

for _module in CONTRACTS:
    router.add_api_route(f"/api/v1/modules/{_module}/prepare", _endpoint(_module), methods=["POST"], name=f"prepare_{_module}")
