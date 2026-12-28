from datetime import date
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_20", tags=["mod_20-character-domicile-draft"])

CertificateType = Literal["character", "domicile"]
DocumentCategory = Literal[
    "identity_document", "residence_proof", "education_record",
    "employment_record", "community_reference", "other",
]
Purpose = Literal["education", "employment", "housing", "government_service", "other"]


class CharacterDomicileDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    certificate_type: CertificateType
    applicant_name: str = Field(min_length=2, max_length=120)
    locality: str = Field(min_length=2, max_length=120)
    district: str = Field(min_length=2, max_length=120)
    state_or_union_territory: str = Field(min_length=2, max_length=100)
    purpose: Purpose
    residence_since: date | None = None
    supporting_document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=6)

    @field_validator("applicant_name", "locality", "district", "state_or_union_territory")
    @classmethod
    def validate_required_text(cls, value: str) -> str:
        cleaned = unicodedata.normalize("NFC", value).strip()
        if not cleaned:
            raise ValueError("This field cannot be blank.")
        if any(
            unicodedata.category(character) in {"Cc", "Cs"}
            or (
                unicodedata.category(character) == "Cf"
                and character not in {"\u200c", "\u200d"}
            )
            for character in cleaned
        ):
            raise ValueError("Control and directional formatting characters are not allowed.")
        return cleaned

    @field_validator("supporting_document_categories")
    @classmethod
    def unique_categories(cls, value: list[DocumentCategory]) -> list[DocumentCategory]:
        if len(value) != len(set(value)):
            raise ValueError("Supporting document categories must not be repeated.")
        return value

    @model_validator(mode="after")
    def validate_dates(self):
        if self.residence_since and self.residence_since > date.today():
            raise ValueError("Residence start date cannot be in the future.")
        return self


@router.post("/draft")
def create_character_domicile_draft(payload: CharacterDomicileDraftRequest) -> dict[str, str]:
    certificate_label = "character" if payload.certificate_type == "character" else "domicile"
    purpose_labels = {
        "education": "Education",
        "employment": "Employment",
        "housing": "Housing",
        "government_service": "Government service",
        "other": "Other",
    }
    document_labels = {
        "identity_document": "Identity document",
        "residence_proof": "Residence proof",
        "education_record": "Education record",
        "employment_record": "Employment record",
        "community_reference": "Community reference",
        "other": "Other supporting document category",
    }
    docs = (
        "\n".join(f"- {document_labels[item]}" for item in payload.supporting_document_categories)
        if payload.supporting_document_categories
        else "- No supporting document categories listed"
    )
    residence_date = (
        payload.residence_since.isoformat() if payload.residence_since else "Not provided"
    )
    draft = (
        "To,\nThe Competent Issuing Authority\n"
        f"{payload.locality}, {payload.district}, {payload.state_or_union_territory}\n\n"
        f"Subject: Request for guidance regarding {certificate_label} certificate application\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, request guidance on the current process for applying for a "
        f"{certificate_label} certificate for the stated purpose of {purpose_labels[payload.purpose]}.\n"
        f"Applicant-reported locality: {payload.locality}, {payload.district}, {payload.state_or_union_territory}.\n"
        f"Residence since (if supplied): {residence_date}.\n\n"
        f"Supporting document categories I may be able to provide:\n{docs}\n\n"
        "Please advise the competent office, current applicable requirements, accepted evidence, "
        "appointment process and any official fee, if applicable. I understand that the authority "
        "must independently verify all facts and determine eligibility and issuance. This request "
        "does not assert that I have passed any character/background check or meet any domicile test.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_20",
        "module_name": "Character / Domicile Certificate Application",
        "generated_on": date.today().isoformat(),
        "certificate_type": payload.certificate_type,
        "purpose": payload.purpose,
        "residence_since": payload.residence_since.isoformat() if payload.residence_since else "not_provided",
        "supporting_document_category_count": str(len(payload.supporting_document_categories)),
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "source_status": "jurisdictional rules, eligibility and document checklist not verified",
        "notice": (
            "Preparation draft only. No police/background check, residence verification, eligibility "
            "decision, legal determination, official checklist validation, appointment, fee payment, "
            "certificate issuance or submission is performed. Requirements vary by jurisdiction and "
            "purpose; confirm current rules with the competent authority. Do not enter Aadhaar numbers, "
            "full identity numbers, criminal-history details, OTPs or credentials. The draft is not saved."
        ),
    }
