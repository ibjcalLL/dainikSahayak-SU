from datetime import date

from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_01", tags=["mod_01-leave-application"])


class LeaveApplicationRequest(BaseModel):
    applicant_name: str = Field(min_length=1, max_length=120)
    recipient_name: str = Field(min_length=1, max_length=120)
    institution_name: str = Field(min_length=1, max_length=180)
    reason: str = Field(min_length=3, max_length=1000)
    start_date: date
    end_date: date
    additional_details: str | None = Field(default=None, max_length=1000)

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on or after start_date")
        return self


@router.post("/draft")
def create_leave_application_draft(payload: LeaveApplicationRequest) -> dict[str, str | None]:
    date_range = (
        payload.start_date.isoformat()
        if payload.start_date == payload.end_date
        else f"{payload.start_date.isoformat()} to {payload.end_date.isoformat()}"
    )
    details = f"\nAdditional details: {payload.additional_details}" if payload.additional_details else ""
    draft = (
        f"To,\n{payload.recipient_name}\n{payload.institution_name}\n\n"
        "Subject: Request for leave\n\n"
        "Respected Sir/Madam,\n\n"
        f"I am {payload.applicant_name}. I respectfully request leave for {date_range}. "
        f"Reason: {payload.reason}.{details}\n\n"
        "Kindly consider my request and grant me leave for the period stated above.\n\n"
        "Thank you.\n\nYours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_01",
        "module_name": "Leave Application (School / Office)",
        "draft_language": "en",
        "draft": draft,
        "persistence": "not_saved",
        "notice": "This is an editable draft only. Review all details before using it.",
    }
