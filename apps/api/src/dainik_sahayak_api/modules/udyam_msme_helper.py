from datetime import date
from enum import Enum
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_33", tags=["mod_33-udyam-msme-helper"])


class EnterpriseType(str, Enum):
    proprietorship = "proprietorship"
    partnership = "partnership"
    llp = "llp"
    private_limited = "private_limited"
    cooperative = "cooperative"
    other = "other"


class BusinessActivity(str, Enum):
    manufacturing = "manufacturing"
    services = "services"
    trading = "trading"
    mixed = "mixed"


class UdyamPreparationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False)

    enterprise_name: str = Field(min_length=2, max_length=120)
    enterprise_type: EnterpriseType
    activity: BusinessActivity
    state: str = Field(min_length=2, max_length=80)
    district: str = Field(min_length=2, max_length=80)
    commencement_date: date | None = None
    employee_count: StrictInt | None = Field(default=None, ge=0, le=1000000)
    proprietor_or_authorised_person_has_pan: StrictBool | None = None
    gst_registration_applicable_or_obtained: StrictBool | None = None
    language: Literal["en"] = "en"

    @field_validator("enterprise_name", "state", "district")
    @classmethod
    def clean_text(cls, value: str) -> str:
        cleaned = unicodedata.normalize("NFC", value).strip()
        if not cleaned:
            raise ValueError("This field must contain non-whitespace text")
        if any(
            unicodedata.category(char) in {"Cc", "Cs"}
            or (unicodedata.category(char) == "Cf" and char not in {"\u200c", "\u200d"})
            for char in cleaned
        ):
            raise ValueError("Control characters are not allowed")
        return cleaned

    @field_validator("commencement_date")
    @classmethod
    def reject_future_commencement(cls, value: date | None) -> date | None:
        if value is not None and value > date.today():
            raise ValueError("commencement_date cannot be in the future")
        return value


@router.post("/prepare")
def prepare_udyam_checklist(payload: UdyamPreparationRequest) -> dict:
    """Prepare a user-reported checklist; never determine eligibility or submit registration."""
    checklist = [
        {
            "id": "confirm_enterprise_details",
            "label": "Review the enterprise name, legal form, activity and business address",
            "status": "review",
        },
        {
            "id": "verify_official_identity_requirements",
            "label": "Check the current official identity and PAN requirements for the applicant",
            "status": "not_verified",
        },
        {
            "id": "verify_activity_classification",
            "label": "Confirm the correct activity and applicable NIC classification using the official portal",
            "status": "not_verified",
        },
        {
            "id": "verify_gst_requirements",
            "label": "Check whether GST registration applies to this enterprise",
            "status": "not_verified",
        },
        {
            "id": "review_official_declaration",
            "label": "Read and personally review every declaration before any official submission",
            "status": "not_started",
        },
    ]
    if payload.proprietor_or_authorised_person_has_pan is False:
        checklist.insert(1, {
            "id": "resolve_pan_requirement",
            "label": "Resolve the PAN requirement with the official Udyam portal before proceeding",
            "status": "attention_required",
        })
    return {
        "module_code": "mod_33",
        "module_name": "Small Shop / Udyam MSME Helper",
        "enterprise_summary": {
            "enterprise_name": payload.enterprise_name,
            "enterprise_type": payload.enterprise_type.value,
            "activity": payload.activity.value,
            "state": payload.state,
            "district": payload.district,
            "commencement_date": payload.commencement_date.isoformat() if payload.commencement_date else None,
            "employee_count": payload.employee_count,
        },
        "checklist": checklist,
        "provenance": {
            "user_reported_fields": [
                "enterprise_name", "enterprise_type", "activity", "state", "district",
                "commencement_date", "employee_count",
                "proprietor_or_authorised_person_has_pan",
                "gst_registration_applicable_or_obtained",
            ],
            "official_reference": "https://udyamregistration.gov.in/",
            "reference_status": "link_only_not_live_verified",
        },
        "persistence": "not_saved",
        "external_submission": "not_available",
        "notice": (
            "Preparation guidance only. This tool does not determine MSME eligibility, "
            "verify identity or documents, calculate statutory classification, register an "
            "enterprise, or submit data. Confirm current requirements on the official portal."
        ),
    }
