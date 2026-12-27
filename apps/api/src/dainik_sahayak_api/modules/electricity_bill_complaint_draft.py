from datetime import date
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_17", tags=["mod_17-electricity-complaint"])

IssueType = Literal[
    "unexpected_bill_amount",
    "meter_reading_discrepancy",
    "incorrect_consumer_details",
    "billing_period_issue",
    "other",
]


class ElectricityComplaintRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    applicant_name: str = Field(min_length=1, max_length=120)
    provider_name: str = Field(min_length=2, max_length=160)
    service_area: str = Field(min_length=2, max_length=120)
    consumer_number_last_four: str | None = Field(default=None, pattern=r"^[0-9]{4}$")
    bill_period_start: date
    bill_period_end: date
    billed_units_kwh: float = Field(gt=0, le=10_000_000, allow_inf_nan=False)
    billed_amount_inr: float = Field(gt=0, le=100_000_000, allow_inf_nan=False)
    issue_type: IssueType
    issue_description: str = Field(min_length=10, max_length=1500)
    meter_reading_previous: float | None = Field(default=None, ge=0, le=1_000_000_000, allow_inf_nan=False)
    meter_reading_current: float | None = Field(default=None, ge=0, le=1_000_000_000, allow_inf_nan=False)

    @field_validator("applicant_name", "provider_name", "service_area", "issue_description")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("This field cannot be blank")
        if any(
            unicodedata.category(character) in {"Cc", "Cs"}
            or (
                unicodedata.category(character) == "Cf"
                and character not in {"\\u200c", "\\u200d"}
            )
            for character in cleaned
        ):
            raise ValueError("Control and directional formatting characters are not allowed.")
        return cleaned

    @model_validator(mode="after")
    def validate_bill_period_and_readings(self):
        if self.bill_period_end < self.bill_period_start:
            raise ValueError("bill_period_end must be on or after bill_period_start")
        if (self.meter_reading_previous is None) != (self.meter_reading_current is None):
            raise ValueError("Provide both meter readings or neither")
        if (
            self.meter_reading_previous is not None
            and self.meter_reading_current is not None
            and self.meter_reading_current < self.meter_reading_previous
        ):
            raise ValueError("Current meter reading cannot be lower than previous reading")
        return self


@router.post("/draft")
def create_electricity_complaint_draft(payload: ElectricityComplaintRequest) -> dict[str, str | None]:
    period = f"{payload.bill_period_start.isoformat()} to {payload.bill_period_end.isoformat()}"
    account_line = (
        f"Consumer number ending: {payload.consumer_number_last_four}"
        if payload.consumer_number_last_four
        else "Consumer number: [add through the provider's secure channel if required]"
    )
    reading_line = "Meter readings: not provided"
    if payload.meter_reading_previous is not None and payload.meter_reading_current is not None:
        difference = payload.meter_reading_current - payload.meter_reading_previous
        reading_line = (
            f"Previous reading: {payload.meter_reading_previous:g} kWh; "
            f"current reading: {payload.meter_reading_current:g} kWh; "
            f"reading difference: {difference:g} kWh"
        )
    issue_labels = {
        "unexpected_bill_amount": "Unexpected bill amount",
        "meter_reading_discrepancy": "Meter reading discrepancy",
        "incorrect_consumer_details": "Incorrect consumer details",
        "billing_period_issue": "Billing period issue",
        "other": "Other billing concern",
    }
    draft = (
        f"To,\nCustomer Grievance Officer\n{payload.provider_name}\n{payload.service_area}\n\n"
        "Subject: Request to review electricity bill\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, request a review of my electricity bill.\n"
        f"{account_line}\nBill period: {period}\n"
        f"Billed consumption: {payload.billed_units_kwh:g} kWh\n"
        f"Billed amount: INR {payload.billed_amount_inr:,.2f}\n"
        f"{reading_line}\nIssue category: {issue_labels[payload.issue_type]}\n"
        f"My description: {payload.issue_description}\n\n"
        "Please verify the bill details and meter-reading records, explain any difference found, "
        "and advise me of the appropriate next steps. I can provide supporting documents through "
        "your authorised secure channel if required.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_17",
        "module_name": "Electricity Bill / Meter Complaint Draft",
        "draft": draft,
        "persistence": "not_saved",
        "notice": (
            "Editable draft only. Figures are user-provided and are not independently verified. "
            "A reading difference is not proof of a billing error. Do not share a full consumer "
            "number or account credentials in an unsecured channel. No complaint has been submitted."
        ),
    }
