import unicodedata
from datetime import date, datetime
from zoneinfo import ZoneInfo
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_19", tags=["mod_19-civil-registration-late-request"])
_INDIA_TIMEZONE = ZoneInfo("Asia/Kolkata")


def india_today() -> date:
    return datetime.now(_INDIA_TIMEZONE).date()

EventType = Literal["birth", "death"]
RegistrationSearch = Literal["not_checked", "no_record_found_user_reported", "record_found_user_reported", "unsure"]
DocumentCategory = Literal[
    "hospital_or_health_facility_record",
    "school_or_education_record",
    "identity_or_residence_record",
    "religious_or_community_record",
    "previous_correspondence",
    "other",
]


class CivilRegistrationLateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    event_type: EventType
    event_date: date
    event_locality: str = Field(min_length=2, max_length=120)
    district: str = Field(min_length=2, max_length=120)
    state_or_union_territory: str = Field(min_length=2, max_length=100)
    applicant_name: str = Field(min_length=2, max_length=120)
    applicant_relationship: str = Field(min_length=2, max_length=80)
    reason_for_late_request: str = Field(min_length=10, max_length=1200)
    registration_search_status: RegistrationSearch = "not_checked"
    supporting_document_categories: list[DocumentCategory] = Field(default_factory=list, max_length=6)

    @field_validator(
        "event_locality", "district", "state_or_union_territory",
        "applicant_name", "applicant_relationship", "reason_for_late_request",
    )
    @classmethod
    def reject_unsafe_text(cls, value: str) -> str:
        if any(
            unicodedata.category(character) in {"Cc", "Cs"}
            or (
                unicodedata.category(character) == "Cf"
                and character not in {"\u200c", "\u200d"}
            )
            for character in value
        ):
            raise ValueError("Control and directional-format characters are not allowed.")
        if not value.strip():
            raise ValueError("This field cannot be blank.")
        return unicodedata.normalize("NFC", value).strip()

    @field_validator("supporting_document_categories")
    @classmethod
    def reject_duplicate_document_categories(cls, value: list[DocumentCategory]) -> list[DocumentCategory]:
        if len(value) != len(set(value)):
            raise ValueError("Supporting document categories must not be repeated.")
        return value

    @model_validator(mode="after")
    def validate_event_date(self):
        if self.event_date > india_today():
            raise ValueError("Event date cannot be in the future.")
        return self


@router.post("/draft")
def create_civil_registration_late_request(payload: CivilRegistrationLateRequest) -> dict[str, str]:
    event_label = "birth" if payload.event_type == "birth" else "death"
    title = "birth" if payload.event_type == "birth" else "death"
    status_labels = {
        "not_checked": "I have not yet checked whether an entry exists.",
        "no_record_found_user_reported": "I report that my search did not locate an entry; this has not been independently verified.",
        "record_found_user_reported": "I report that a record may exist and request guidance on the appropriate correction/next step.",
        "unsure": "I am unsure about the registration search result and request guidance.",
    }
    document_labels = {
        "hospital_or_health_facility_record": "Hospital / health-facility record",
        "school_or_education_record": "School / education record",
        "identity_or_residence_record": "Identity / residence record",
        "religious_or_community_record": "Religious / community record",
        "previous_correspondence": "Previous correspondence",
        "other": "Other supporting document category",
    }
    docs = (
        "\n".join(f"- {document_labels[item]}" for item in payload.supporting_document_categories)
        if payload.supporting_document_categories
        else "- No supporting document categories listed"
    )
    draft = (
        "To,\nThe Registrar of Births and Deaths / Competent Civil Registration Authority\n"
        f"{payload.event_locality}, {payload.district}, {payload.state_or_union_territory}\n\n"
        f"Subject: Request for guidance on late {title} registration\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, state that I am the applicant in the capacity of "
        f"{payload.applicant_relationship} in relation to the reported {event_label} event.\n"
        f"Reported event date: {payload.event_date.isoformat()}\n"
        f"Event location: {payload.event_locality}, {payload.district}, {payload.state_or_union_territory}\n"
        f"Registration search status (as reported by me): {status_labels[payload.registration_search_status]}\n"
        f"Reason/context for this late request: {payload.reason_for_late_request}\n"
        f"Supporting document categories I may be able to discuss: \n{docs}\n\n"
        "I request guidance on the current procedure applicable to this event, the competent office, "
        "the documents and declarations that may be required, and any lawful next steps. I understand "
        "that the authority must independently verify the facts and determine the applicable process. "
        "I have not represented that registration has been approved or completed.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_19",
        "generated_on": india_today().isoformat(),
        "module_name": "Birth / Death Certificate Late Registration Request",
        "event_type": payload.event_type,
        "event_date": payload.event_date.isoformat(),
        "registration_search_status": payload.registration_search_status,
        "supporting_document_category_count": str(len(payload.supporting_document_categories)),
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "source_status": "jurisdictional requirements not verified; no statutory checklist supplied",
        "notice": (
            "Sensitive civil-registration preparation draft only. No registration search, event verification, "
            "legal determination, statutory deadline calculation, checklist validation, affidavit, payment, "
            "certificate issuance or official submission is performed. Requirements vary by jurisdiction, "
            "event date and circumstances; confirm current rules directly with the competent Registrar. "
            "Do not enter Aadhaar numbers, full identity numbers, medical details, OTPs or credentials. "
            "The draft is not saved by this endpoint."
        ),
    }
