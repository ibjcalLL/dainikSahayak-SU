from datetime import date
from decimal import Decimal
import re
import unicodedata
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_41", tags=["mod_41-bill-reminder"])


class BillReminderRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    biller_label: str = Field(min_length=1, max_length=120)
    bill_category: Literal["electricity", "water", "gas", "telecom", "rent", "insurance", "other"]
    masked_reference: str = Field(min_length=4, max_length=32)
    due_date: date
    amount_inr: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)
    recurrence: Literal["once", "monthly", "quarterly", "yearly"] = "once"
    payment_status_note: Literal["not_marked_paid", "user_reports_paid", "disputed"] = "not_marked_paid"

    @field_validator("biller_label")
    @classmethod
    def clean_biller(cls, value):
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
            raise ValueError("Enter a valid biller name.")
        return value

    @field_validator("masked_reference")
    @classmethod
    def require_masked_reference(cls, value):
        value = value.strip()
        if not re.fullmatch(r"(?:[*Xx•-]{2,}[0-9]{2,4}|[0-9]{2,4}[*Xx•-]{2,})", value):
            raise ValueError("Reference must be masked; do not enter a full account or consumer number.")
        return value

    @field_validator("amount_inr", mode="before")
    @classmethod
    def decimal_string_only(cls, value):
        if value is not None and not isinstance(value, str):
            raise ValueError("Amount must be a decimal string.")
        return value


@router.post("/prepare")
def prepare_bill_reminder(payload: BillReminderRequest) -> dict:
    return {
        "module_code": "mod_41",
        "biller_label": payload.biller_label,
        "bill_category": payload.bill_category,
        "masked_reference": payload.masked_reference,
        "due_date": payload.due_date.isoformat(),
        "amount_inr": format(payload.amount_inr, ".2f") if payload.amount_inr is not None else None,
        "recurrence": payload.recurrence,
        "payment_status_note": payload.payment_status_note,
        "payment_status_provenance": "user_reported_only",
        "reminder_status": "not_scheduled",
        "payment_initiated": False,
        "persisted": False,
        "notice": "Preparation only. No biller lookup, payment, settlement or notification delivery is performed.",
    }
