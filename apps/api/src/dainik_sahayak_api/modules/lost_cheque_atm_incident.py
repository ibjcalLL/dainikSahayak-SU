"""User-controlled lost cheque/card incident preparation; no bank action."""
from __future__ import annotations

import re
import unicodedata
from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_03", tags=["mod_03-lost-cheque-atm-incident"])
IncidentKind = Literal["lost_card", "lost_cheque_book", "suspected_unauthorised_activity"]
_MASKED_REFERENCE = re.compile(r"^(?:[*Xx•]{3,12})[0-9]{0,4}$", re.ASCII)


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    if re.search(r"(?<![0-9])[0-9]{12,19}(?![0-9])", value):
        raise ValueError("Do not enter full card or account numbers.")
    if re.search(r"(?i)\b(?:otp|pin|cvv|password|passcode)\b", value):
        raise ValueError("Do not enter banking credentials or secrets.")
    return value


class LostCardIncidentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    incident_kind: IncidentKind
    bank_name: str | None = Field(default=None, min_length=2, max_length=100)
    incident_date: date | None = None
    masked_reference: str | None = Field(default=None, max_length=16)
    user_notes: str | None = Field(default=None, max_length=500)

    @field_validator("bank_name", "user_notes")
    @classmethod
    def safe_user_text(cls, value: str | None) -> str | None:
        return _clean(value) if value is not None else None

    @field_validator("masked_reference")
    @classmethod
    def masked_only(cls, value: str | None) -> str | None:
        if value is not None and not _MASKED_REFERENCE.fullmatch(value):
            raise ValueError("Use a masked reference only, for example ****1234.")
        return value


def _checklist(kind: IncidentKind) -> list[str]:
    common = [
        "Contact the bank only through a channel independently verified from official bank materials.",
        "Never share a PIN, OTP, CVV, password or full card/account number.",
        "Record the time and channel of your contact attempt for your own reference.",
        "Ask the bank to explain its official blocking or stop-payment process and follow it directly.",
    ]
    if kind == "lost_card":
        return ["If a payment card is missing, contact the issuer promptly using its official channel.", *common]
    if kind == "lost_cheque_book":
        return ["If a cheque book is missing, ask the bank about its official stop-payment procedure for affected leaves.", *common]
    return ["If you suspect unauthorised activity, contact the bank's official fraud-reporting channel promptly.", *common]


@router.post("/prepare")
def prepare_lost_card_incident(payload: LostCardIncidentRequest) -> dict[str, object]:
    label = {
        "lost_card": "Lost payment card",
        "lost_cheque_book": "Lost cheque book",
        "suspected_unauthorised_activity": "Suspected unauthorised activity",
    }[payload.incident_kind]
    lines = [f"Subject: {label} — incident report draft", "", "I am reporting the following incident for the bank's review."]
    if payload.bank_name:
        lines.append(f"Bank: {payload.bank_name}")
    if payload.incident_date:
        lines.append(f"Approximate incident date: {payload.incident_date.isoformat()}")
    if payload.masked_reference:
        lines.append(f"Masked reference: {payload.masked_reference}")
    if payload.user_notes:
        lines.extend(["", "User-provided notes:", payload.user_notes])
    lines.extend(["", "Please advise the official next steps.", "", "Preparation draft only. No card has been blocked and no cheque stop-payment has been placed by this service."])
    return {
        "module_code": "mod_03",
        "incident_kind": payload.incident_kind,
        "checklist": _checklist(payload.incident_kind),
        "draft": "\n".join(lines),
        "persistence": "not_saved",
        "provider_status": "not_connected",
        "official_status": "not_verified",
        "notice": "This tool does not access bank accounts, block cards, stop cheques or reverse payments.",
    }
