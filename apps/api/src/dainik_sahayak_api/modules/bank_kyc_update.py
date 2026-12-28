"""Safe, non-transactional bank KYC/mobile update preparation (SR-04 mod_02)."""
from __future__ import annotations

import re
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_02", tags=["mod_02-bank-kyc-preparation"])

RequestKind = Literal["kyc_update", "registered_mobile_change"]
_MASKED_REFERENCE = re.compile(r"^(?:[*Xx•]{3,12})[0-9]{0,4}$", re.ASCII)
_FORBIDDEN_SECRET_PATTERNS = (
    re.compile(r"(?i)\b(?:otp|one[ -]?time password|pin|cvv|password)\b"),
    re.compile(r"(?<![0-9])[0-9]{12,19}(?![0-9])"),
)


def _clean_text(value: str) -> str:
    cleaned = unicodedata.normalize("NFC", value.strip())
    if not cleaned:
        raise ValueError("This field must not be blank.")
    if any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in cleaned):
        raise ValueError("Control characters are not allowed.")
    return cleaned


class BankPreparationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    request_kind: RequestKind
    bank_name: str | None = Field(default=None, min_length=2, max_length=120)
    masked_customer_reference: str | None = Field(default=None, max_length=16)
    contact_preference: Literal["branch", "official_app", "official_website", "phone"] | None = None

    @field_validator("bank_name")
    @classmethod
    def validate_bank_name(cls, value: str | None) -> str | None:
        return _clean_text(value) if value is not None else None

    @field_validator("masked_customer_reference")
    @classmethod
    def validate_masked_reference(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if not _MASKED_REFERENCE.fullmatch(value):
            raise ValueError("Use a masked reference only, such as ****1234.")
        return value

    @model_validator if False else field_validator
    @classmethod
    def placeholder(cls, value):
        return value


def _checklist(request_kind: RequestKind) -> list[str]:
    common = [
        "Use only the bank's official, independently verified contact channel.",
        "Keep passwords, PINs, OTPs, CVVs and full card/account numbers private.",
        "Carry only documents specifically requested by the bank through its official channel.",
        "Confirm the bank's instructions directly; this assistant does not verify identity or change an account.",
    ]
    if request_kind == "kyc_update":
        return [
            "Ask the bank which KYC update is required and which current documents are accepted.",
            "Check whether an in-person visit or an official bank-controlled digital process is required.",
            *common,
        ]
    return [
        "Ask the bank how to update the registered mobile number and what identity checks are required.",
        "Keep access to the old number only if the bank's official process requires it; do not share OTPs.",
        *common,
    ]


@router.post("/prepare")
def prepare_bank_update(payload: BankPreparationRequest) -> dict[str, object]:
    """Return generic preparation guidance; no bank API or persistence is invoked."""
    kind_label = (
        "KYC update" if payload.request_kind == "kyc_update"
        else "registered mobile number change"
    )
    lines = [
        f"Subject: Request for {kind_label}",
        "",
        "To the Bank Manager / Customer Support,",
        "",
        f"I would like guidance on the official process for a {kind_label}.",
    ]
    if payload.bank_name:
        lines.append(f"Bank: {payload.bank_name}")
    if payload.masked_customer_reference:
        lines.append(f"Masked customer reference: {payload.masked_customer_reference}")
    lines.extend([
        "",
        "Please advise the required documents and authorised steps.",
        "",
        "This is a user-editable preparation draft, not a bank submission or confirmation.",
    ])
    return {
        "module_code": "mod_02",
        "request_kind": payload.request_kind,
        "checklist": _checklist(payload.request_kind),
        "draft": "\n".join(lines),
        "persistence": "not_saved",
        "provider_status": "not_connected",
        "official_status": "not_verified",
        "notice": "Use the bank's official channel. Never provide passwords, PINs, OTPs or CVVs.",
    }
