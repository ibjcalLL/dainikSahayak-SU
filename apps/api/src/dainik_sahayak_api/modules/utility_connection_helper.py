from enum import Enum
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictStr, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_35", tags=["mod_35-utility-connection-helper"])


class UtilityType(str, Enum):
    lpg = "lpg"
    water = "water"


class UtilityRequestCategory(str, Enum):
    new_connection_information = "new_connection_information"
    documentation_query = "documentation_query"
    service_issue = "service_issue"
    billing_query = "billing_query"
    disconnection_information = "disconnection_information"


class UtilityRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    utility_type: UtilityType
    locality: StrictStr = Field(min_length=2, max_length=120)
    provider_name_user_selected: StrictStr | None = Field(default=None, max_length=120)
    consumer_reference_masked: StrictStr | None = Field(
        default=None, pattern=r"^\*{2,}[0-9]{4}$", min_length=6, max_length=20
    )
    request_category: UtilityRequestCategory
    contact_preference: Literal["user_will_contact_provider", "needs_official_channel_guidance"]
    issue_summary: StrictStr = Field(min_length=5, max_length=500)
    language: Literal["en"] = "en"

    @field_validator("locality", "provider_name_user_selected", "issue_summary")
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = unicodedata.normalize("NFC", value).strip()
        if not normalized:
            raise ValueError("This field must contain non-whitespace text")
        if any(
            unicodedata.category(char) in {"Cc", "Cs"}
            or (unicodedata.category(char) == "Cf" and char not in {"\u200c", "\u200d"})
            for char in normalized
        ):
            raise ValueError("Control characters are not allowed")
        return normalized


@router.post("/prepare")
def prepare_utility_request(payload: UtilityRequest) -> dict:
    """Create an offline-friendly checklist and editable non-emergency request draft."""
    utility_label = "LPG" if payload.utility_type == UtilityType.lpg else "water"
    provider_line = (
        f"Selected provider (user-reported): {payload.provider_name_user_selected}\n"
        if payload.provider_name_user_selected else ""
    )
    reference_line = (
        f"Masked consumer reference (user-reported): {payload.consumer_reference_masked}\n"
        if payload.consumer_reference_masked else ""
    )
    draft = (
        f"{utility_label} service request — draft only\n"
        f"Locality: {payload.locality}\n"
        f"{provider_line}{reference_line}"
        f"Request category: {payload.request_category.value.replace('_', ' ')}\n"
        f"Request details: {payload.issue_summary}\n"
        "Please confirm the current procedure and required documents through the official provider channel."
    )
    checklist = [
        "Confirm the responsible utility provider for the entered locality using an official source.",
        "Check current application forms, documents, charges and service area directly with the provider.",
        "Review and correct this draft; remove any personal information not required by the provider.",
        "Contact the provider yourself through its verified official channel and retain its acknowledgement.",
    ]
    if payload.utility_type == UtilityType.lpg:
        checklist.insert(
            0,
            "For a suspected gas leak or immediate danger, do not use this form; move to safety and contact the official LPG emergency service.",
        )
    else:
        checklist.insert(
            0,
            "For flooding, contamination or immediate danger, do not use this form; contact the relevant local emergency or public-health authority.",
        )
    return {
        "module_code": "mod_35",
        "module_name": "LPG Gas & Water Connection Helper",
        "utility_type": payload.utility_type.value,
        "request_category": payload.request_category.value,
        "contact_preference": payload.contact_preference,
        "draft": draft,
        "checklist": checklist,
        "provider_status": "not_verified",
        "official_channel": "not_resolved",
        "persistence": "not_saved",
        "external_submission": "not_available",
        "notice": (
            "Preparation guidance only. Provider, availability, charges, eligibility and "
            "deadlines are not verified. No booking, refill, payment, account change or "
            "connection request is made. Never share an OTP, PIN, password or payment credential. "
            "Do not use this workflow for emergencies or repair instructions."
        ),
    }
