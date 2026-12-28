"""Deterministic, non-persistent customer credit-ledger calculation preview."""
from __future__ import annotations

import unicodedata
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_08", tags=["mod_08-customer-credit-ledger"])
CENT = Decimal("0.01")


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    return value


class LedgerEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")
    entry_type: Literal["credit", "repayment"]
    amount_inr: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    entry_date: date
    note: str | None = Field(default=None, max_length=200)

    @field_validator("note")
    @classmethod
    def safe_note(cls, value: str | None) -> str | None:
        return _clean(value) if value is not None else None


class CreditLedgerPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    customer_alias: str = Field(min_length=1, max_length=80)
    entries: list[LedgerEntry] = Field(min_length=1, max_length=500)

    @field_validator("customer_alias")
    @classmethod
    def safe_alias(cls, value: str) -> str:
        return _clean(value)


@router.post("/preview")
def preview_credit_ledger(payload: CreditLedgerPreviewRequest) -> dict[str, object]:
    balance = Decimal("0.00")
    credits = Decimal("0.00")
    repayments = Decimal("0.00")
    history = []
    for index, entry in enumerate(payload.entries, start=1):
        amount = entry.amount_inr.quantize(CENT, rounding=ROUND_HALF_UP)
        if entry.entry_type == "credit":
            credits += amount
            balance += amount
        else:
            if amount > balance:
                return {
                    "module_code": "mod_08",
                    "valid": False,
                    "error_code": "repayment_exceeds_outstanding_balance",
                    "entry_index": index,
                    "persistence": "not_saved",
                    "notice": "Review the repayment allocation; no ledger record has been saved.",
                }
            repayments += amount
            balance -= amount
        history.append({
            "entry_index": index,
            "entry_type": entry.entry_type,
            "entry_date": entry.entry_date.isoformat(),
            "amount_inr": str(amount),
            "running_balance_inr": str(balance.quantize(CENT, rounding=ROUND_HALF_UP)),
        })
    return {
        "module_code": "mod_08",
        "valid": True,
        "customer_alias": payload.customer_alias,
        "total_credit_inr": str(credits.quantize(CENT, rounding=ROUND_HALF_UP)),
        "total_repayment_inr": str(repayments.quantize(CENT, rounding=ROUND_HALF_UP)),
        "outstanding_balance_inr": str(balance.quantize(CENT, rounding=ROUND_HALF_UP)),
        "history": history,
        "persistence": "not_saved",
        "reminder_status": "not_sent",
        "notice": "Calculation preview only. No customer ledger is persisted and no reminder or debt-collection message is sent.",
    }
