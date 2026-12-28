"""Editable rental agreement draft; not legal advice or statutory validation."""
from __future__ import annotations

import unicodedata
from datetime import date
from decimal import Decimal
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_04", tags=["mod_04-rent-agreement-draft"])
AgreementKind = Literal["residential", "commercial"]


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    return value


class RentAgreementRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    agreement_kind: AgreementKind
    landlord_name: str = Field(min_length=2, max_length=120)
    tenant_name: str = Field(min_length=2, max_length=120)
    property_description: str = Field(min_length=5, max_length=500)
    start_date: date
    end_date: date
    monthly_rent_inr: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    security_deposit_inr: Decimal = Field(ge=0, max_digits=12, decimal_places=2)
    notice_period_days: int = Field(ge=0, le=365)

    @field_validator("landlord_name", "tenant_name", "property_description")
    @classmethod
    def safe_text(cls, value: str) -> str:
        return _clean(value)

    @model_validator(mode="after")
    def valid_term(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self


@router.post("/draft")
def create_rent_agreement_draft(payload: RentAgreementRequest) -> dict[str, object]:
    kind = "Residential" if payload.agreement_kind == "residential" else "Commercial"
    draft = "\n".join([
        f"{kind} Rent Agreement — Draft for Review",
        "",
        f"Landlord: {payload.landlord_name}",
        f"Tenant: {payload.tenant_name}",
        f"Property: {payload.property_description}",
        f"Term: {payload.start_date.isoformat()} to {payload.end_date.isoformat()}",
        f"Monthly rent: INR {payload.monthly_rent_inr:.2f}",
        f"Security deposit: INR {payload.security_deposit_inr:.2f}",
        f"Notice period: {payload.notice_period_days} days",
        "",
        "The parties should review all terms and obtain jurisdiction-appropriate professional advice before signing.",
        "No stamp duty, registration fee, enforceability or legal compliance determination is made by this draft.",
    ])
    return {
        "module_code": "mod_04",
        "agreement_kind": payload.agreement_kind,
        "draft": draft,
        "document_status": "editable_draft",
        "persistence": "not_saved",
        "legal_review": "required",
        "notice": "This is a drafting aid, not legal advice, a signed agreement or a registered instrument.",
    }
