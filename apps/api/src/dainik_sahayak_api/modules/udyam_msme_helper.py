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
    language: Literal["en", "hi", "bn"] = "en"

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
    labels = {
        "en": [
            "Review the enterprise name, legal form, activity and business address",
            "Check the current official identity and PAN requirements for the applicant",
            "Confirm the correct activity and applicable NIC classification using the official portal",
            "Check whether GST registration applies to this enterprise",
            "Read and personally review every declaration before any official submission",
        ],
        "hi": [
            "उद्यम का नाम, कानूनी स्वरूप, गतिविधि और व्यावसायिक पता जाँचें",
            "आवेदक के लिए वर्तमान आधिकारिक पहचान और PAN आवश्यकताएँ जाँचें",
            "आधिकारिक पोर्टल पर सही गतिविधि और लागू NIC वर्गीकरण की पुष्टि करें",
            "जाँचें कि इस उद्यम पर GST पंजीकरण लागू है या नहीं",
            "किसी भी आधिकारिक जमा से पहले प्रत्येक घोषणा स्वयं पढ़ें और जाँचें",
        ],
        "bn": [
            "উদ্যোগের নাম, আইনি ধরন, কার্যকলাপ এবং ব্যবসার ঠিকানা যাচাই করুন",
            "আবেদনকারীর বর্তমান সরকারি পরিচয় ও PAN-এর প্রয়োজনীয়তা যাচাই করুন",
            "সরকারি পোর্টালে সঠিক কার্যকলাপ ও প্রযোজ্য NIC শ্রেণিবিভাগ নিশ্চিত করুন",
            "এই উদ্যোগের ক্ষেত্রে GST নিবন্ধন প্রযোজ্য কি না যাচাই করুন",
            "সরকারি জমা দেওয়ার আগে প্রতিটি ঘোষণা নিজে পড়ে যাচাই করুন",
        ],
    }
    checklist = [
        {"id": item_id, "label": labels[payload.language][index], "status": status}
        for index, (item_id, status) in enumerate([
            ("confirm_enterprise_details", "review"),
            ("verify_official_identity_requirements", "not_verified"),
            ("verify_activity_classification", "not_verified"),
            ("verify_gst_requirements", "not_verified"),
            ("review_official_declaration", "not_started"),
        ])
    ]
    if payload.proprietor_or_authorised_person_has_pan is False:
        pan_labels = {
            "en": "Resolve the PAN requirement with the official Udyam portal before proceeding",
            "hi": "आगे बढ़ने से पहले आधिकारिक उद्यम पोर्टल पर PAN की आवश्यकता स्पष्ट करें",
            "bn": "এগোনোর আগে সরকারি Udyam পোর্টালে PAN-এর প্রয়োজনীয়তা নিশ্চিত করুন",
        }
        checklist.insert(1, {
            "id": "resolve_pan_requirement",
            "label": pan_labels[payload.language],
            "status": "attention_required",
        })
    return {
        "module_code": "mod_33",
        "module_name": "Small Shop / Udyam MSME Helper",
        "reported_declarations": {
            "proprietor_or_authorised_person_has_pan": payload.proprietor_or_authorised_person_has_pan,
            "gst_registration_applicable_or_obtained": payload.gst_registration_applicable_or_obtained,
        },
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
