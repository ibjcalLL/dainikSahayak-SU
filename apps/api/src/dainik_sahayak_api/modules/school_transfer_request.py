import unicodedata
from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_22", tags=["mod_22-school-transfer-certificate"])


def _normalise_safe_text(value: str) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if any(
        unicodedata.category(character) in {"Cc", "Cs"}
        or (
            unicodedata.category(character) == "Cf"
            and character not in (chr(0x200C), chr(0x200D))
        )
        for character in value
    ):
        raise ValueError("Control and directional formatting characters are not allowed.")
    return value


DocumentCategory = Literal["student_identity", "school_record", "fee_receipt", "parent_request", "other"]
TransferReason = Literal["relocation", "family_choice", "course_change", "completed_stage", "other"]
Purpose = Literal["school_admission", "relocation", "personal_record", "other"]


class SchoolTransferRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    student_name: str = Field(min_length=2, max_length=120)
    guardian_name: str = Field(min_length=2, max_length=120)
    current_school_name: str = Field(min_length=2, max_length=180)
    school_location: str = Field(min_length=2, max_length=160)
    class_or_grade: str = Field(min_length=1, max_length=40)
    academic_year: str = Field(min_length=4, max_length=20)
    transfer_reason: TransferReason
    purpose: Purpose
    last_attendance_date: date | None = None
    destination_school: str | None = Field(default=None, min_length=2, max_length=180)
    document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=5)

    @field_validator("student_name", "guardian_name", "current_school_name", "school_location", "class_or_grade", "academic_year")
    @classmethod
    def non_blank_text(cls, value: str) -> str:
        cleaned = _normalise_safe_text(value)
        if not cleaned:
            raise ValueError("This field cannot be blank.")
        return cleaned

    @field_validator("destination_school", mode="before")
    @classmethod
    def optional_destination(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = _normalise_safe_text(value)
        return cleaned or None

    @field_validator("document_categories")
    @classmethod
    def unique_document_categories(cls, value: list[DocumentCategory]) -> list[DocumentCategory]:
        if len(value) != len(set(value)):
            raise ValueError("Document categories must not be repeated.")
        return value

    @model_validator(mode="after")
    def validate_attendance_date(self):
        if self.last_attendance_date and self.last_attendance_date > date.today():
            raise ValueError("Last attendance date cannot be in the future.")
        return self


@router.post("/draft")
def create_school_transfer_request(payload: SchoolTransferRequest) -> dict[str, str]:
    reasons = {
        "relocation": "family relocation",
        "family_choice": "family decision",
        "course_change": "change in course or educational plan",
        "completed_stage": "completion of the current educational stage",
        "other": "another reason to be explained to the school",
    }
    purposes = {
        "school_admission": "seeking admission to another school",
        "relocation": "relocation and continuity of education",
        "personal_record": "personal record keeping",
        "other": "another stated purpose",
    }
    labels = {
        "student_identity": "Student identity record",
        "school_record": "School record",
        "fee_receipt": "Fee receipt",
        "parent_request": "Parent or guardian request",
        "other": "Other supporting document category",
    }
    documents = "\n".join(f"- {labels[item]}" for item in payload.document_categories)
    if not documents:
        documents = "- No supporting document categories listed"
    attendance = payload.last_attendance_date.isoformat() if payload.last_attendance_date else "Not provided"
    destination = payload.destination_school or "Not specified"
    draft = (
        "DRAFT REQUEST — NOT A TRANSFER CERTIFICATE OR SCHOOL APPROVAL\n\n"
        f"To,\nThe Head of Institution\n{payload.current_school_name}\n{payload.school_location}\n\n"
        "Subject: Request for guidance and issuance of a School Transfer Certificate\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.guardian_name}, as the parent/guardian of {payload.student_name}, "
        f"request guidance on the process for a School Transfer Certificate. The student is reported "
        f"to be studying in {payload.class_or_grade} during academic year {payload.academic_year}.\n"
        f"Stated reason for request: {reasons[payload.transfer_reason]}.\n"
        f"Stated purpose: {purposes[payload.purpose]}.\n"
        f"Last attendance date, if known: {attendance}.\n"
        f"Proposed destination school, if known: {destination}.\n\n"
        f"Supporting document categories that may be available:\n{documents}\n\n"
        "Please confirm the current school procedure, any outstanding formalities, applicable fees, "
        "required documents, expected processing time and the authorised collection method. "
        "All details above are supplied by the applicant and have not been independently verified. "
        "The school alone determines its records, eligibility, dues and whether a certificate can be issued.\n\n"
        "Yours faithfully,\n"
        f"{payload.guardian_name}\nParent/Guardian of {payload.student_name}"
    )
    return {
        "module_code": "mod_22",
        "module_name": "School Transfer Certificate (TC) Request",
        "generated_on": date.today().isoformat(),
        "transfer_reason": payload.transfer_reason,
        "purpose": payload.purpose,
        "last_attendance_date": payload.last_attendance_date.isoformat() if payload.last_attendance_date else "not_provided",
        "destination_school": payload.destination_school or "not_specified",
        "document_category_count": str(len(payload.document_categories)),
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "source_status": "school-specific rules, fees and jurisdictional requirements not verified",
        "notice": (
            "Preparation-only request draft. This is not a transfer certificate, school record, "
            "admission approval or legal advice. No student identity, enrolment, attendance, dues or "
            "eligibility is verified; no fee is paid, record is changed, certificate is issued, data is "
            "saved or request is submitted. Confirm requirements directly with the current school. "
            "Do not enter Aadhaar/full identity numbers, document scans, OTPs or account credentials."
        ),
    }
