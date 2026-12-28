from datetime import date
from typing import Literal
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_25", tags=["mod_25-employer-noc"])


class EmployerNocDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    workflow: Literal["employee_request", "employer_template"]
    employee_name: str = Field(min_length=2, max_length=120)
    employer_name: str = Field(min_length=2, max_length=160)
    recipient_name: str | None = Field(default=None, max_length=120)
    employee_role: str | None = Field(default=None, max_length=120)
    purpose: str = Field(min_length=3, max_length=240)
    effective_date: date | None = None
    expiry_date: date | None = None
    conditions: str | None = Field(default=None, max_length=400)
    signatory_name: str | None = Field(default=None, max_length=120)
    signatory_role: str | None = Field(default=None, max_length=120)

    @field_validator(
        "employee_name", "employer_name", "recipient_name", "employee_role",
        "purpose", "conditions", "signatory_name", "signatory_role"
    )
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
    def validate_dates_and_workflow(self):
        if self.expiry_date and not self.effective_date:
            raise ValueError("An effective date is required when an expiry date is supplied.")
        if self.effective_date and self.expiry_date and self.expiry_date < self.effective_date:
            raise ValueError("Expiry date must be on or after the effective date.")
        if self.workflow == "employer_template" and not self.signatory_role:
            raise ValueError("Employer templates require a signatory role placeholder.")
        return self


@router.post("/draft")
def create_employer_noc_draft(payload: EmployerNocDraftRequest) -> dict[str, object]:
    purpose = payload.purpose
    role = payload.employee_role or "[Employee role — confirm]"
    recipient = payload.recipient_name or "[Recipient — confirm]"
    effective = payload.effective_date.isoformat() if payload.effective_date else "[Effective date — confirm]"
    expiry = payload.expiry_date.isoformat() if payload.expiry_date else "[Expiry date / not applicable — confirm]"
    conditions = payload.conditions or "[Applicable conditions — confirm with employer]"
    signatory = payload.signatory_name or "[Authorised signatory name — employer to complete]"
    signatory_role = payload.signatory_role or "[Authorised signatory role — employer to complete]"

    if payload.workflow == "employee_request":
        draft = (
            "DRAFT EMPLOYEE REQUEST — NOT AN EMPLOYER NOC OR CONSENT\n\n"
            f"To: {recipient}\n{payload.employer_name}\n\n"
            "Subject: Request for an employer No Objection Certificate\n\n"
            f"I, {payload.employee_name}, working as {role}, request that the employer "
            f"review my request for an NOC for the following purpose: {purpose}\n\n"
            f"Proposed effective date: {effective}\n"
            f"Proposed expiry date: {expiry}\n"
            f"Conditions or context supplied by me: {conditions}\n\n"
            "Please advise the applicable policy and approval process. This request does "
            "not represent employer consent or an issued NOC.\n\n"
            f"Regards,\n{payload.employee_name}"
        )
    else:
        draft = (
            "EMPLOYER NOC TEMPLATE — UNISSUED; EMPLOYER REVIEW AND AUTHORISATION REQUIRED\n\n"
            f"Employer: {payload.employer_name}\n"
            f"Employee: {payload.employee_name}\n"
            f"Role: {role}\n"
            f"Purpose stated for review: {purpose}\n"
            f"Effective date: {effective}\n"
            f"Expiry date: {expiry}\n"
            f"Conditions: {conditions}\n\n"
            "Employer decision: [To be completed by the employer]\n"
            f"Authorised signatory: {signatory}\n"
            f"Signatory role: {signatory_role}\n"
            "Signature and official seal: [Only the authorised employer may complete]\n"
            "Issue date and reference: [Employer to complete]"
        )

    return {
        "module_code": "mod_25",
        "module_name": "Employer No Objection Certificate (NOC)",
        "workflow": payload.workflow,
        "effective_date_user_reported": payload.effective_date.isoformat() if payload.effective_date else None,
        "expiry_date_user_reported": payload.expiry_date.isoformat() if payload.expiry_date else None,
        "signatory_role_provided": "true" if payload.signatory_role else "false",
        "generated_on": date.today().isoformat(),
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "employer_consent": "not_verified",
        "issuance": "not_issued",
        "notice": (
            "Preparation-only text. No employer consent, legal status, signature, seal, "
            "delivery or official NOC is created or verified. Only an authorised employer "
            "representative may approve and issue an NOC. Review every field before use; "
            "do not enter identity numbers, passwords or OTPs. No data is saved and no "
            "recipient is contacted."
        ),
    }
