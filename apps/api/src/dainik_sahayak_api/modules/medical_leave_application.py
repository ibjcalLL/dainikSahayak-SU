import unicodedata
from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_24", tags=["mod_24-medical-leave-application"])


class MedicalLeaveRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    applicant_name: str = Field(min_length=2, max_length=120)
    recipient: str = Field(min_length=2, max_length=120)
    organisation: str = Field(min_length=2, max_length=180)
    leave_start: date
    leave_end: date
    reason: str | None = Field(default=None, max_length=240)
    handover_contact: str | None = Field(default=None, max_length=120)

    @field_validator("applicant_name", "recipient", "organisation", "reason", "handover_contact")
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(
            unicodedata.category(ch) in {"Cc", "Cs"}
            or (unicodedata.category(ch) == "Cf" and ch not in (chr(0x200C), chr(0x200D)))
            for ch in value
        ):
            raise ValueError("Enter non-blank text without control or directional formatting characters.")
        return value

    @model_validator(mode="after")
    def validate_dates(self):
        if self.leave_end < self.leave_start:
            raise ValueError("Leave end date must be on or after the start date.")
        if (self.leave_end - self.leave_start).days > 365:
            raise ValueError("Leave period must not exceed 366 calendar days.")
        return self


@router.post("/draft")
def create_medical_leave_draft(payload: MedicalLeaveRequest) -> dict[str, object]:
    duration = (payload.leave_end - payload.leave_start).days + 1
    reason = payload.reason or "I need to request leave for personal health-related reasons."
    handover = payload.handover_contact or "I will coordinate any necessary handover directly."
    draft = (
        "DRAFT MEDICAL-LEAVE REQUEST — NOT A MEDICAL CERTIFICATE OR APPROVAL\n\n"
        f"To,\n{payload.recipient}\n{payload.organisation}\n\n"
        "Subject: Request for medical leave\n\n"
        f"Dear {payload.recipient},\n\n"
        f"I, {payload.applicant_name}, request leave from {payload.leave_start.isoformat()} "
        f"to {payload.leave_end.isoformat()} ({duration} calendar day(s)). "
        f"{reason}\n\n{handover}\n\n"
        "Please let me know the applicable process and any documentation genuinely required "
        "under your policy. The details in this draft are supplied by me and have not been "
        "medically verified.\n\nYours sincerely,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_24",
        "module_name": "Medical Leave Application",
        "generated_on": date.today().isoformat(),
        "leave_start": payload.leave_start.isoformat(),
        "leave_end": payload.leave_end.isoformat(),
        "reason_provided": "true" if payload.reason else "false",
        "leave_days": duration,
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "medical_verification": "not_performed",
        "approval": "not_requested",
        "notice": (
            "Preparation-only draft. No diagnosis, fitness assessment, medical certificate, "
            "employer decision or approval is created or verified. The reason is optional; "
            "generic wording is available. Do not enter diagnosis details, medical record "
            "numbers, identity numbers, passwords or OTPs. Review and edit the entire draft "
            "before using it. No data is saved and no recipient is contacted."
        ),
    }
