import unicodedata
from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_23", tags=["mod_23-fee-concession-application"])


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


DocumentCategory = Literal["income_proof", "fee_receipt", "student_identity", "academic_record", "guardian_request", "other"]
Circumstance = Literal["financial_hardship", "single_income_household", "multiple_dependants", "temporary_disruption", "other"]


class FeeConcessionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    student_name: str = Field(min_length=2, max_length=120)
    guardian_name: str = Field(min_length=2, max_length=120)
    institution_name: str = Field(min_length=2, max_length=180)
    institution_location: str = Field(min_length=2, max_length=160)
    course_or_grade: str = Field(min_length=1, max_length=80)
    academic_year: str = Field(min_length=4, max_length=20)
    stated_circumstances: list[Circumstance] = Field(min_length=1, max_length=5)
    requested_concession: str = Field(min_length=2, max_length=500)
    document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=6)
    applicant_notes: str | None = Field(default=None, max_length=500)

    @field_validator("student_name", "guardian_name", "institution_name", "institution_location", "course_or_grade", "academic_year", "requested_concession")
    @classmethod
    def validate_text(cls, value: str) -> str:
        cleaned = _normalise_safe_text(value)
        if not cleaned:
            raise ValueError("Enter non-blank text without control characters.")
        return cleaned

    @field_validator("applicant_notes")
    @classmethod
    def validate_optional_notes(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = _normalise_safe_text(value)
        if len(cleaned) > 500:
            raise ValueError("Notes must not exceed 500 characters.")
        return cleaned or None

    @field_validator("stated_circumstances", "document_categories")
    @classmethod
    def reject_duplicates(cls, value):
        if len(value) != len(set(value)):
            raise ValueError("Selections must not be repeated.")
        return value


@router.post("/draft")
def create_fee_concession_draft(payload: FeeConcessionRequest) -> dict[str, str | list[str]]:
    circumstance_labels = {
        "financial_hardship": "financial hardship (as stated by the applicant)",
        "single_income_household": "single-income household (as stated by the applicant)",
        "multiple_dependants": "multiple dependants (as stated by the applicant)",
        "temporary_disruption": "temporary financial disruption (as stated by the applicant)",
        "other": "other circumstances described by the applicant",
    }
    document_labels = {
        "income_proof": "Income-related supporting document (if required by the institution)",
        "fee_receipt": "Fee receipt",
        "student_identity": "Student identity record",
        "academic_record": "Academic record",
        "guardian_request": "Parent or guardian request",
        "other": "Other supporting document category",
    }
    circumstances = "\n".join(f"- {circumstance_labels[item]}" for item in payload.stated_circumstances)
    documents = "\n".join(f"- {document_labels[item]}" for item in payload.document_categories) or "- No supporting document categories listed"
    notes = payload.applicant_notes or "Not provided"
    draft = (
        "DRAFT APPLICATION — NOT AN ELIGIBILITY DECISION OR CONCESSION APPROVAL\n\n"
        f"To,\nThe Principal / Fee-Concession Committee\n{payload.institution_name}\n{payload.institution_location}\n\n"
        "Subject: Request for consideration of a fee concession\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.guardian_name}, am writing as the parent/guardian of {payload.student_name}, "
        f"who is reported to be enrolled in {payload.course_or_grade} for academic year {payload.academic_year}. "
        "I respectfully request that the institution consider the following request under its applicable policy: "
        f"{payload.requested_concession}.\n\n"
        f"Applicant-stated circumstances (not independently verified):\n{circumstances}\n\n"
        f"Supporting document categories the applicant may provide, subject to the institution's requirements:\n{documents}\n\n"
        f"Additional applicant notes: {notes}.\n\n"
        "Please advise the current eligibility criteria, required evidence, deadlines, review process and any applicable policy. "
        "I understand that the institution alone determines eligibility and any concession. "
        "All statements above are applicant-reported and should be reviewed and corrected before use.\n\n"
        "Yours faithfully,\n"
        f"{payload.guardian_name}\nParent/Guardian of {payload.student_name}"
    )
    return {
        "module_code": "mod_23",
        "module_name": "School / College Fee Concession Application",
        "generated_on": date.today().isoformat(),
        "stated_circumstances": ",".join(payload.stated_circumstances),
        "requested_concession": payload.requested_concession,
        "document_category_count": str(len(payload.document_categories)),
        "draft": draft,
        "supporting_document_checklist": [document_labels[item] for item in payload.document_categories],
        "persistence": "not_saved",
        "submission": "not_submitted",
        "eligibility": "not_assessed",
        "notice": (
            "Preparation-only draft. No eligibility, income, student identity or supporting evidence is verified. "
            "No concession is guaranteed, no official form is submitted, no data is saved and no institution is contacted. "
            "Do not enter Aadhaar/full identity numbers, bank credentials, OTPs or document scans. "
            "For a minor, a parent or legally authorised guardian must review and control any disclosure."
        ),
    }
