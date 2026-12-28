from datetime import date, time
import unicodedata
from typing import Literal
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_38", tags=["mod_38-medicine-health-reminder"])

RepeatRule = Literal["once", "daily", "weekly"]


def _clean_health_text(value: str) -> str:
    cleaned = unicodedata.normalize("NFC", value).strip()
    if not cleaned:
        raise ValueError("Enter non-blank text.")
    if any(
        unicodedata.category(char) in {"Cc", "Cs"}
        or (unicodedata.category(char) == "Cf" and char not in {"\u200c", "\u200d"})
        for char in cleaned
    ):
        raise ValueError("Control characters are not allowed.")
    return cleaned


class MedicineReminderPreparationRequest(BaseModel):
    """Collect only user-transcribed instructions for a review-only reminder preview."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    medicine_label: str = Field(min_length=1, max_length=120)
    schedule_text: str = Field(min_length=3, max_length=500)
    start_date: date
    end_date: date | None = None
    reminder_time: time
    timezone_name: str = Field(min_length=1, max_length=80)
    repeat_rule: RepeatRule
    weekdays: list[StrictInt] = Field(default_factory=list, max_length=7)
    user_confirms_transcription: StrictBool

    @field_validator("medicine_label", "schedule_text", "timezone_name")
    @classmethod
    def clean_text(cls, value: str) -> str:
        return _clean_health_text(value)

    @field_validator("weekdays")
    @classmethod
    def validate_weekdays(cls, values: list[int]) -> list[int]:
        if any(day < 0 or day > 6 for day in values):
            raise ValueError("Weekdays must use ISO-independent values 0 (Monday) through 6 (Sunday).")
        if len(values) != len(set(values)):
            raise ValueError("Weekdays must not be repeated.")
        return values

    @model_validator(mode="after")
    def validate_schedule_preview(self):
        if self.end_date is not None and self.end_date < self.start_date:
            raise ValueError("end_date must not precede start_date.")
        if self.repeat_rule == "weekly" and not self.weekdays:
            raise ValueError("Choose at least one weekday for a weekly reminder.")
        if self.repeat_rule != "weekly" and self.weekdays:
            raise ValueError("Weekdays are only valid for a weekly reminder.")
        if not self.user_confirms_transcription:
            raise ValueError("Review and confirm the transcribed instructions before continuing.")
        try:
            ZoneInfo(self.timezone_name)
        except (ZoneInfoNotFoundError, ValueError):
            raise ValueError("Use a valid IANA timezone name.")
        return self


@router.post("/prepare")
def prepare_medicine_reminder(payload: MedicineReminderPreparationRequest) -> dict:
    """Return a non-persistent preview; this endpoint never creates or sends a reminder."""
    return {
        "module_code": "mod_38",
        "module_name": "Medicine & Health Reminder",
        "preview": {
            "medicine_label": payload.medicine_label,
            "schedule_text_as_entered": payload.schedule_text,
            "start_date": payload.start_date.isoformat(),
            "end_date": payload.end_date.isoformat() if payload.end_date else None,
            "local_time": payload.reminder_time.isoformat(timespec="minutes"),
            "timezone": payload.timezone_name,
            "repeat_rule": payload.repeat_rule,
            "weekdays": payload.weekdays,
        },
        "provenance": "user_entered_or_user_transcribed; not clinically verified",
        "review_required": True,
        "record_saved": False,
        "notification_scheduled": False,
        "dose_event_logging": "not_available",
        "caregiver_sharing": "not_available",
        "notice": (
            "Preview only: no reminder is saved, scheduled or delivered. Enter the schedule exactly as supplied "
            "by your clinician or medicine packaging and verify it independently before using any reminder feature. "
            "This service does not interpret instructions, recommend medicines or doses, check interactions, "
            "diagnose conditions, or advise treatment changes. A reminder or notification cannot confirm that a "
            "medicine was taken. Do not submit patient identifiers, medical documents, passwords or OTPs."
        ),
    }
