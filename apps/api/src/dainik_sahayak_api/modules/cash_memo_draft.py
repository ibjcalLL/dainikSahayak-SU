"""Deterministic local cash-memo preview; GST compliance is not assessed."""
from __future__ import annotations

import unicodedata
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_07", tags=["mod_07-cash-memo"])
CENT = Decimal("0.01")


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    return value


def _money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


class BillLine(BaseModel):
    model_config = ConfigDict(extra="forbid")
    description: str = Field(min_length=1, max_length=160)
    quantity: Decimal = Field(gt=0, max_digits=10, decimal_places=3)
    unit_price_inr: Decimal = Field(ge=0, max_digits=12, decimal_places=2)

    @field_validator("description")
    @classmethod
    def safe_description(cls, value: str) -> str:
        return _clean(value)


class CashMemoRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    seller_name: str = Field(min_length=2, max_length=120)
    buyer_name: str | None = Field(default=None, max_length=120)
    lines: list[BillLine] = Field(min_length=1, max_length=100)
    currency: Literal["INR"] = "INR"

    @field_validator("seller_name", "buyer_name")
    @classmethod
    def safe_names(cls, value: str | None) -> str | None:
        return _clean(value) if value is not None else None


@router.post("/preview")
def preview_cash_memo(payload: CashMemoRequest) -> dict[str, object]:
    line_items = []
    subtotal = Decimal("0.00")
    for item in payload.lines:
        line_total = _money(item.quantity * item.unit_price_inr)
        subtotal += line_total
        line_items.append({
            "description": item.description,
            "quantity": str(item.quantity),
            "unit_price_inr": str(_money(item.unit_price_inr)),
            "line_total_inr": str(line_total),
        })
    subtotal = _money(subtotal)
    return {
        "module_code": "mod_07",
        "document_type": "cash_memo_draft",
        "seller_name": payload.seller_name,
        "buyer_name": payload.buyer_name,
        "currency": payload.currency,
        "line_items": line_items,
        "subtotal_inr": str(subtotal),
        "tax_status": "not_calculated",
        "persistence": "not_saved",
        "notice": "Local cash-memo preview only. GST registration, tax rates, invoice compliance and statutory filing are not assessed or certified.",
    }
