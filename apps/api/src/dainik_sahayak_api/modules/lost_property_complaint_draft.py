"""Factual lost-property complaint drafting; no police filing or tracking."""
from __future__ import annotations

import re
import unicodedata
from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_05", tags=["mod_05-lost-property-complaint"])
IncidentType = Literal["mobile_phone", "document", "other"]
_MASKED_ID = re.compile(r"^(?:[*Xx•]{3,12})[A-Za-z0-9]{0,6}$", re.ASCII)


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value.strip())
    if not value or any(unicodedata.category(ch) in {"Cc", "Cs", "Zl", "Zp"} for ch in value):
        raise ValueError("Enter plain text without control characters.")
    if re.search(r"(?<![0-9])[0-9]{14,17}(?![0-9])", value):
        raise ValueError("Do not enter a full IMEI or sensitive document number.")
    return value


class LostPropertyRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    incident_type: IncidentType
    incident_date: date | None = None
    location_description: str | None = Field(default=None, max_length=240)
    item_description: str = Field(min_length=3, max_length=300)
    masked_reference: str | None = Field(default=None, max_length=20)
    facts_provided_by_user: str | None = Field(default=None, max_length=1000)
    actions_already_taken: str | None = Field(default=None, max_length=500)

    @field_validator("location_description", "item_description", "facts_provided_by_user", "actions_already_taken")
    @classmethod
    def safe_text(cls, value: str | None) -> str | None:
        return _clean(value) if value is not None else None

    @field_validator("masked_reference")
    @classmethod
    def masked_reference_only(cls, value: str | None) -> str | None:
        if value is not None and not _MASKED_ID.fullmatch(value):
            raise ValueError("Use a masked identifier only.")
        return value


@router.post("/draft")
def create_lost_property_draft(payload: LostPropertyRequest) -> dict[str, object]:
    label = {"mobile_phone": "Mobile phone", "document": "Document", "other": "Personal item"}[payload.incident_type]
    lines = [f"Subject: Report of lost {label.lower()}", "", "I wish to report the following loss based only on the facts I have provided."]
    if payload.incident_date:
        lines.append(f"Approximate date: {payload.incident_date.isoformat()}")
    if payload.location_description:
        lines.append(f"Location: {payload.location_description}")
    lines.append(f"Item description: {payload.item_description}")
    if payload.masked_reference:
        lines.append(f"Masked reference: {payload.masked_reference}")
    if payload.facts_provided_by_user:
        lines.extend(["", "Additional facts supplied by me:", payload.facts_provided_by_user])
    if payload.actions_already_taken:
        lines.extend(["", "Actions already taken (user-reported):", payload.actions_already_taken])
    lines.extend(["", "Please advise the appropriate official reporting process.", "", "Draft only. Unknown details have not been guessed; review every statement before use."])
    return {
        "module_code": "mod_05",
        "incident_type": payload.incident_type,
        "draft": "\n".join(lines),
        "persistence": "not_saved",
        "submission_status": "not_submitted",
        "notice": "This service does not contact police, file an FIR, track devices, block SIMs or guarantee recovery.",
    }
