from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictBool

router = APIRouter(
    prefix="/api/v1/modules/mod_29",
    tags=["mod_29-aadhaar-pan-voter-id-helper"],
)

DocumentType = Literal["aadhaar", "pan", "voter_id"]
TaskType = Literal[
    "update_contact",
    "correct_details",
    "download_or_reprint",
    "check_application",
]


class IdentityDocumentGuideRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    document_type: DocumentType
    task: TaskType
    language: Literal["en", "hi", "bn"] = "en"
    applicant_is_adult: StrictBool = Field(
        description="Confirm that the person using this guide is an adult."
    )


_GUIDANCE = {
    "aadhaar": {
        "issuer": "UIDAI",
        "authority_note": "Use only UIDAI-authorised channels and centres for Aadhaar services.",
    },
    "pan": {
        "issuer": "Income Tax Department / its authorised PAN service providers",
        "authority_note": "Use only the official Income Tax Department or its currently authorised PAN service channels.",
    },
    "voter_id": {
        "issuer": "Election Commission of India",
        "authority_note": "Use only Election Commission of India or the relevant State Chief Electoral Officer's official channels.",
    },
}

_TASKS = {
    "update_contact": (
        "Check the issuing authority's current rules for contact-detail updates.",
        "Confirm whether online update is supported or an authorised in-person visit is required.",
        "Keep the issuer's acknowledgement or reference safely for your own records.",
    ),
    "correct_details": (
        "Compare the requested correction with the issuer's current accepted-document list.",
        "Prepare only the supporting evidence the issuer requires.",
        "Review every field before submitting through the issuer's official channel.",
    ),
    "download_or_reprint": (
        "Open the issuer's official service channel and choose its download or reprint option.",
        "Check the issuer's current identity-verification and delivery requirements.",
        "Use a private device and network, and sign out when finished.",
    ),
    "check_application": (
        "Use the acknowledgement or application reference on the issuer's official status page.",
        "Check whether the issuer requests additional evidence or an in-person step.",
        "Treat status shown by the issuer as authoritative; this guide cannot verify it.",
    ),
}


@router.post("/guide")
def create_identity_document_guide(
    payload: IdentityDocumentGuideRequest,
) -> dict[str, object]:
    if not payload.applicant_is_adult:
        return {
            "module_code": "mod_29",
            "guide_available": False,
            "reason": "An adult applicant or authorised guardian must supervise this process.",
            "personal_data_collected": False,
        }

    issuer = _GUIDANCE[payload.document_type]
    return {
        "module_code": "mod_29",
        "module_name": "Aadhaar / PAN / Voter ID Helper",
        "document_type": payload.document_type,
        "task": payload.task,
        "language": payload.language,
        "adult_confirmation": "confirmed",
        "guidance_scope": "general_preparation_checklist",
        "issuer_status_checked": False,
        "issuing_authority": issuer["issuer"],
        "checklist": list(_TASKS[payload.task]),
        "authority_note": issuer["authority_note"],
        "personal_data_collected": False,
        "application_submitted": False,
        "document_verified": False,
        "eligibility_assessed": False,
        "notice": (
            "This is a general preparation checklist, not an official service or "
            "confirmation of current issuer rules. Verify current requirements directly "
            "with the issuing authority. Never enter Aadhaar, PAN or voter ID numbers, "
            "OTP, passwords, biometrics, bank details or document scans into this helper. "
            "No application is submitted and no document or identity is verified."
        ),
    }
