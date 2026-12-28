from datetime import date
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_26", tags=["mod_26-job-resignation-letter"])


class ResignationLetterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    employee_name: str = Field(min_length=2, max_length=120)
    recipient_name: str = Field(min_length=2, max_length=120)
    organisation: str = Field(min_length=2, max_length=180)
    job_title: str = Field(min_length=2, max_length=120)
    notice_date: date
    proposed_last_working_day: date
    notice_period_days: int = Field(ge=0, le=365)
    reason: str | None = Field(default=None, max_length=240)
    handover_notes: str | None = Field(default=None, max_length=500)

    @field_validator(
        "employee_name", "recipient_name", "organisation", "job_title",
        "reason", "handover_notes"
    )
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(
            unicodedata.category(ch) in {"Cc", "Cs"}
            or (unicodedata.category(ch) == "Cf" and ch not in {"\u200c", "\u200d"})
            for ch in value
        ):
            raise ValueError("Enter non-blank text without control or formatting characters.")
        return value

    @model_validator(mode="after")
    def validate_dates(self):
        if self.proposed_last_working_day < self.notice_date:
            raise ValueError("Proposed last working day must not precede the notice date.")
        if (self.proposed_last_working_day - self.notice_date).days > 366:
            raise ValueError("The proposed date range must not exceed 367 calendar days.")
        return self


@router.post("/draft")
def create_resignation_letter_draft(payload: ResignationLetterRequest) -> dict[str, object]:
    reason = f"Reason stated by me: {payload.reason}" if payload.reason else None
    handover = payload.handover_notes or "[Add handover details if applicable]"
    paragraphs = [
        "DRAFT RESIGNATION LETTER — REVIEW BEFORE USE",
        "",
        f"To: {payload.recipient_name}",
        payload.organisation,
        "",
        "Subject: Resignation from my position",
        "",
        f"I, {payload.employee_name}, am writing to submit my resignation from my role "
        f"as {payload.job_title}. My notice date is {payload.notice_date.isoformat()}, "
        f"and I propose {payload.proposed_last_working_day.isoformat()} as my last working day.",
        f"Notice period entered by me: {payload.notice_period_days} day(s). "
        "This value is user-provided and has not been checked against any contract or policy.",
    ]
    if reason:
        paragraphs.extend(["", reason])
    paragraphs.extend([
        "",
        f"Handover: {handover}",
        "",
        "Please confirm the applicable process and whether the proposed date is acceptable. "
        "This draft does not establish acceptance, settlement, release or any legal conclusion.",
        "",
        "Sincerely,",
        payload.employee_name,
    ])
    return {
        "module_code": "mod_26",
        "module_name": "Job Resignation Letter",
        "generated_on": date.today().isoformat(),
        "notice_period_days_user_reported": payload.notice_period_days,
        "notice_date_user_reported": payload.notice_date.isoformat(),
        "handover_notes_provided": "true" if payload.handover_notes else "false",
        "proposed_last_working_day": payload.proposed_last_working_day.isoformat(),
        "draft": "\n".join(paragraphs),
        "persistence": "not_saved",
        "submission": "not_submitted",
        "employer_acceptance": "not_verified",
        "notice_obligation": "not_assessed",
        "notice": (
            "Preparation-only draft. Notice period and dates are supplied by you and are "
            "not checked against your employment contract, employer policy or applicable law. "
            "No resignation is sent, accepted or recorded. Review all details before use. "
            "Do not include passwords, OTPs or unnecessary identity information."
        ),
    }
