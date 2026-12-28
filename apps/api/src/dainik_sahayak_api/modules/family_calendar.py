from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import unicodedata
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_40", tags=["mod_40-family-calendar"])


class FamilyCalendarEventRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=160)
    starts_at: datetime
    ends_at: datetime
    timezone_name: str = Field(min_length=1, max_length=80)
    recurrence: Literal["once", "daily", "weekly"] = "once"
    location_label: str | None = Field(default=None, max_length=160)
    visibility: Literal["private", "selected_members"] = "private"
    participant_ids: list[str] = Field(default_factory=list, max_length=20)

    @field_validator("title", "timezone_name")
    @classmethod
    def clean_text(cls, value):
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
            raise ValueError("Enter valid text without control characters.")
        return value

    @field_validator("location_label")
    @classmethod
    def clean_location(cls, value):
        if value is None:
            return value
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
            raise ValueError("Enter a valid location label.")
        return value

    @model_validator(mode="after")
    def validate_time_and_sharing(self):
        if self.starts_at.tzinfo is None or self.ends_at.tzinfo is None:
            raise ValueError("Event times must include timezone offsets.")
        if self.ends_at <= self.starts_at:
            raise ValueError("Event end must be after event start.")
        try:
            ZoneInfo(self.timezone_name)
        except (ZoneInfoNotFoundError, ValueError):
            raise ValueError("Use a valid IANA timezone name.")
        if len(self.participant_ids) != len(set(self.participant_ids)):
            raise ValueError("Participant IDs must be unique.")
        if self.visibility == "private" and self.participant_ids:
            raise ValueError("Private events cannot include shared participants.")
        if self.visibility == "selected_members" and not self.participant_ids:
            raise ValueError("Select at least one participant for a shared event.")
        return self


@router.post("/event/preview")
def preview_family_calendar_event(payload: FamilyCalendarEventRequest) -> dict:
    return {
        "module_code": "mod_40",
        "title": payload.title,
        "starts_at": payload.starts_at.isoformat(),
        "ends_at": payload.ends_at.isoformat(),
        "timezone": payload.timezone_name,
        "recurrence": payload.recurrence,
        "location_label": payload.location_label,
        "visibility": payload.visibility,
        "participant_count": len(payload.participant_ids),
        "notification_status": "not_scheduled",
        "delivery_status": "not_attempted",
        "persisted": False,
        "notice": "Preview only. No invitation is sent, no calendar is synced and no notification is scheduled.",
    }
