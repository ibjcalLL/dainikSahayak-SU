from datetime import date
import re
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_36", tags=["mod_36-income-scholarship-certificate"])

IncomeSource = Literal["salary", "self_employment", "agriculture", "pension", "other"]
IncomeBand = Literal["below_50000", "50000_to_100000", "100000_to_200000", "200000_to_500000", "above_500000", "prefer_not_to_say"]
DocumentCategory = Literal["student_identity", "academic_record", "admission_or_fee_receipt", "income_evidence", "residence_evidence", "bank_details_if_officially_required", "other"]


class IncomeScholarshipPreparationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    applicant_name: str = Field(min_length=2, max_length=120)
    student_name: str = Field(min_length=2, max_length=120)
    institution_name: str = Field(min_length=2, max_length=180)
    institution_location: str = Field(min_length=2, max_length=160)
    course_or_grade: str = Field(min_length=1, max_length=80)
    academic_year: str = Field(min_length=4, max_length=20)
    scholarship_or_scheme_name: str = Field(min_length=2, max_length=160)
    state_or_union_territory: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)
    income_sources: list[IncomeSource] = Field(min_length=1, max_length=5)
    annual_household_income_band: IncomeBand
    document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=7)
    applicant_notes: str | None = Field(default=None, max_length=400)
    language: Literal["en"] = "en"

    @field_validator(
        "applicant_name", "student_name", "institution_name", "institution_location",
        "course_or_grade", "academic_year", "scholarship_or_scheme_name",
        "state_or_union_territory", "district", "applicant_notes",
    )
    @classmethod
    def clean_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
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

    @field_validator("academic_year")
    @classmethod
    def validate_academic_year(cls, value: str) -> str:
        if not re.fullmatch(r"(?:19|20|21)\d{2}-(?:\d{2}|(?:19|20|21)\d{2})", value):
            raise ValueError("Use an academic year such as 2026-27 or 2026-2027.")
        return value

    @field_validator("income_sources", "document_categories")
    @classmethod
    def reject_duplicates(cls, values):
        if len(values) != len(set(values)):
            raise ValueError("Selections must not be repeated.")
        return values

    @model_validator(mode="after")
    def validate_prefer_not_to_say(self):
        if self.annual_household_income_band == "prefer_not_to_say" and "income_evidence" in self.document_categories:
            raise ValueError("Remove income evidence when the income band is not disclosed.")
        return self


@router.post("/prepare")
def prepare_income_scholarship_request(payload: IncomeScholarshipPreparationRequest) -> dict:
    """Prepare a user-reviewed checklist; do not certify income or assess scholarship eligibility."""
    income_source_labels = {
        "salary": "salary or wages (self-reported)",
        "self_employment": "self-employment or business (self-reported)",
        "agriculture": "agriculture (self-reported)",
        "pension": "pension (self-reported)",
        "other": "other income source (self-reported)",
    }
    document_labels = {
        "student_identity": "Student identity evidence, only as required by the official scheme",
        "academic_record": "Academic record or marksheet",
        "admission_or_fee_receipt": "Admission proof or fee receipt",
        "income_evidence": "Income evidence in the exact format required by the issuing authority",
        "residence_evidence": "Residence evidence, if required",
        "bank_details_if_officially_required": "Bank details only through the official scheme channel, if required",
        "other": "Other scheme-specific supporting document",
    }
    source_text = ", ".join(income_source_labels[item] for item in payload.income_sources)
    income_band_labels = {
        "below_50000": "Below INR 50,000 per year (self-reported band)",
        "50000_to_100000": "INR 50,000–1,00,000 per year (self-reported band)",
        "100000_to_200000": "INR 1,00,000–2,00,000 per year (self-reported band)",
        "200000_to_500000": "INR 2,00,000–5,00,000 per year (self-reported band)",
        "above_500000": "Above INR 5,00,000 per year (self-reported band)",
        "prefer_not_to_say": "Not disclosed by applicant",
    }
    checklist = [
        {"id": "confirm_scheme", "label": "Confirm the exact scheme name, current year, state and applicant category on its official source", "status": "not_verified"},
        {"id": "check_deadline", "label": "Check the current application window, deadline and renewal rules on the official source", "status": "not_verified"},
        {"id": "confirm_income_rule", "label": "Confirm the applicable income definition, certificate format, issuing authority and validity period", "status": "not_verified"},
        {"id": "confirm_student_criteria", "label": "Check course, institution, academic progress and other scheme-specific criteria", "status": "not_verified"},
        {"id": "review_documents", "label": "Review each required document and submit it only through the official channel", "status": "review"},
        {"id": "review_guardian_authority", "label": "Where the student is a minor, have a parent or legally authorised guardian review and control disclosure", "status": "review"},
    ]
    draft = (
        "DRAFT — USER-REPORTED INFORMATION ONLY; NOT AN INCOME CERTIFICATE OR SCHOLARSHIP APPROVAL\n\n"
        f"Applicant: {payload.applicant_name}\nStudent: {payload.student_name}\n"
        f"Institution: {payload.institution_name}, {payload.institution_location}\n"
        f"Course/grade: {payload.course_or_grade}\nAcademic year: {payload.academic_year}\n"
        f"Scheme selected by applicant: {payload.scholarship_or_scheme_name}\n"
        f"Jurisdiction: {payload.district}, {payload.state_or_union_territory}\n"
        f"Income sources stated by applicant: {source_text}\n"
        f"Annual household income band stated by applicant: {income_band_labels[payload.annual_household_income_band]}\n\n"
        "Please confirm the current official eligibility conditions, income-certificate format and issuing authority, "
        "required evidence, application dates and submission channel. All details above are supplied by the applicant "
        "and have not been independently verified. The competent authority alone determines income certification "
        "and scholarship eligibility. Please review and correct this draft before use."
    )
    return {
        "module_code": "mod_36",
        "module_name": "Income & Scholarship Certificate Draft",
        "generated_on": date.today().isoformat(),
        "draft": draft,
        "checklist": checklist,
        "supporting_document_checklist": [document_labels[item] for item in payload.document_categories],
        "provenance": {
            "income_sources": "user_reported",
            "income_band": "user_reported_not_calculated",
            "scheme_status": "not_live_verified",
            "official_reference": "No scheme-specific source supplied or verified",
        },
        "persistence": "not_saved",
        "submission": "not_submitted",
        "income_certification": "not_available",
        "scholarship_eligibility": "not_assessed",
        "notice": (
            "Preparation-only assistance. This module does not calculate or certify income, verify documents, "
            "determine eligibility, guarantee an award, contact an institution or submit an application. "
            "Do not enter Aadhaar numbers, bank account numbers, passwords, PINs or OTPs. "
            "Share sensitive documents only through a verified official channel after reviewing its requirements."
        ),
    }
