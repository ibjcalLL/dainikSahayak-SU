import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictStr, field_validator

router = APIRouter(
    prefix="/api/v1/modules/mod_32",
    tags=["mod_32-pension-application-preparation"],
)


def validate_display_text(value: str) -> str:
    normalized = unicodedata.normalize("NFC", value)
    if any(
        unicodedata.category(character) in {"Cc", "Cs"}
        or (
            unicodedata.category(character) == "Cf"
            and character not in {"\u200c", "\u200d"}
        )
        for character in normalized
    ):
        raise ValueError("Text contains unsupported control or formatting characters.")
    return normalized


class PensionPreparationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    jurisdiction: str = Field(min_length=2, max_length=120)
    scheme_label: str = Field(min_length=2, max_length=120)
    applicant_display_name: str | None = Field(default=None, min_length=2, max_length=100)
    document_labels: list[StrictStr] = Field(default_factory=list, max_length=20)
    user_notes: str | None = Field(default=None, max_length=500)
    workflow_stage: Literal["planning", "documents_gathered", "ready_for_official_review"] = "planning"

    @field_validator("jurisdiction", "scheme_label", "applicant_display_name", "user_notes")
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        return validate_display_text(value) if value is not None else None

    @field_validator("document_labels")
    @classmethod
    def validate_document_labels(cls, values: list[str]) -> list[str]:
        normalized = [validate_display_text(value.strip()) for value in values]
        if any(not item or len(item) > 80 for item in normalized):
            raise ValueError("Each document label must contain 1 to 80 characters.")
        if len({item.casefold() for item in normalized}) != len(normalized):
            raise ValueError("Document labels must be unique.")
        return normalized


@router.post("/prepare")
def prepare_pension_application(payload: PensionPreparationRequest) -> dict[str, object]:
    checklist = [
        "Confirm the exact scheme name and current rules on the relevant official government source.",
        "Check the scheme's current jurisdiction, age and other published conditions directly; this helper does not assess eligibility.",
        "Confirm the official document list, acceptable formats and whether originals or copies are required.",
        "Ask the responsible authority about application channel, deadlines, fees (if any) and acknowledgement process.",
        "Review every entry for accuracy before any official submission; keep the authority receipt separately.",
    ]
    if payload.document_labels:
        checklist.append(
            "User-reported documents prepared for review: " + ", ".join(payload.document_labels)
        )
    return {
        "module_code": "mod_32",
        "task": "pension_application_preparation",
        "jurisdiction_user_entered": payload.jurisdiction,
        "scheme_label_user_selected": payload.scheme_label,
        "applicant_display_name_user_entered": payload.applicant_display_name,
        "document_labels_user_reported": payload.document_labels,
        "document_label_count": str(len(payload.document_labels)),
        "user_notes": payload.user_notes,
        "user_notes_provided": payload.user_notes is not None and bool(payload.user_notes.strip()),
        "workflow_stage_user_reported": payload.workflow_stage,
        "checklist": checklist,
        "eligibility_assessed": False,
        "pension_approved": False,
        "benefit_amount_estimated": False,
        "identity_verified": False,
        "application_submitted": False,
        "provider_status": "not_connected",
        "persistence": "not_saved",
        "notice": (
            "Preparation guidance only. No age, income, household, disability, marital-status, "
            "bereavement or identity evidence is requested or inferred. This helper does not "
            "determine eligibility, guarantee benefits, verify documents, contact an authority "
            "or submit an application. Scheme rules and document requirements can change; "
            "confirm current details with the responsible official authority."
        ),
    }
