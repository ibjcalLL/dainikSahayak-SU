import unicodedata
from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_21", tags=["mod_21-name-spelling-correction"])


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


DocumentCategory = Literal[
    "identity_document", "education_record", "bank_record",
    "employment_record", "birth_record", "other",
]
CorrectionType = Literal["spelling", "name_order", "expanded_name", "other"]
Purpose = Literal["education", "employment", "banking", "government_record", "other"]


class NameSpellingCorrectionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    applicant_name: str = Field(min_length=2, max_length=120)
    current_name_as_recorded: str = Field(min_length=2, max_length=120)
    desired_name_spelling: str = Field(min_length=2, max_length=120)
    correction_type: CorrectionType
    purpose: Purpose
    issuing_institution: str | None = Field(default=None, min_length=2, max_length=160)
    document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=6)
    correction_date: date | None = None

    @field_validator("applicant_name", "current_name_as_recorded", "desired_name_spelling")
    @classmethod
    def required_text(cls, value: str) -> str:
        cleaned = _normalise_safe_text(value)
        if not cleaned:
            raise ValueError("This field cannot be blank.")
        return cleaned

    @field_validator("issuing_institution", mode="before")
    @classmethod
    def optional_institution(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = _normalise_safe_text(value)
        return cleaned or None

    @field_validator("document_categories")
    @classmethod
    def unique_categories(cls, value: list[DocumentCategory]) -> list[DocumentCategory]:
        if len(value) != len(set(value)):
            raise ValueError("Document categories must not be repeated.")
        return value

    @model_validator(mode="after")
    def validate_correction(self):
        if self.current_name_as_recorded == self.desired_name_spelling:
            raise ValueError("The current and requested spellings must differ.")
        if self.correction_date and self.correction_date > date.today():
            raise ValueError("Correction date cannot be in the future.")
        return self


@router.post("/draft")
def create_name_spelling_correction_draft(payload: NameSpellingCorrectionRequest) -> dict[str, str]:
    correction_labels = {
        "spelling": "spelling correction",
        "name_order": "name-order correction",
        "expanded_name": "expanded-name correction",
        "other": "other name-record correction",
    }
    purpose_labels = {
        "education": "education",
        "employment": "employment",
        "banking": "banking",
        "government_record": "government record",
        "other": "other stated purpose",
    }
    document_labels = {
        "identity_document": "Identity document",
        "education_record": "Education record",
        "bank_record": "Bank record",
        "employment_record": "Employment record",
        "birth_record": "Birth record",
        "other": "Other supporting document category",
    }
    categories = (
        "\n".join(f"- {document_labels[item]}" for item in payload.document_categories)
        if payload.document_categories else "- No supporting document categories listed"
    )
    institution = payload.issuing_institution or "Competent record-holding institution (to be confirmed)"
    correction_date = payload.correction_date.isoformat() if payload.correction_date else "Not provided"
    draft = (
        "DRAFT REQUEST — NOT A SWORN AFFIDAVIT OR OFFICIAL RECORD\n\n"
        f"To,\nThe Competent Authority\n{institution}\n\n"
        f"Subject: Request for guidance on {correction_labels[payload.correction_type]}\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, request guidance on the process to correct a name entry "
        f"for the stated purpose of {purpose_labels[payload.purpose]}.\n"
        f"Name currently shown in the relevant record (as reported by me): {payload.current_name_as_recorded}.\n"
        f"Name spelling requested by me: {payload.desired_name_spelling}.\n"
        f"Correction date/reference date, if known: {correction_date}.\n"
        "The above spellings are user-provided and have not been independently verified. "
        "Please advise the applicable procedure, accepted evidence, format, fees and whether "
        "a separately prepared and properly executed affidavit or other legal instrument is required.\n\n"
        f"Supporting document categories I may be able to provide:\n{categories}\n\n"
        "I understand that the record-holding authority must independently verify the evidence "
        "and decide whether any correction can be made. This request does not change any official "
        "record or establish legal identity.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_21",
        "module_name": "Name / Spelling Correction Affidavit Draft",
        "generated_on": date.today().isoformat(),
        "correction_type": payload.correction_type,
        "purpose": payload.purpose,
        "current_name_as_recorded": payload.current_name_as_recorded,
        "desired_name_spelling": payload.desired_name_spelling,
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "source_status": "legal format, institution rules and jurisdictional requirements not verified",
        "notice": (
            "Preparation-only request draft, not a sworn affidavit, legal advice or official identity proof. "
            "No notarisation, stamp duty assessment, gazette publication, identity verification, record change, "
            "persistence or submission is performed. Confirm the current process with the record-holding "
            "authority and a qualified legal professional where an affidavit is required. Do not enter "
            "Aadhaar or other full identity numbers, document scans, OTPs or credentials. Review every name "
            "character before using this text."
        ),
    }
