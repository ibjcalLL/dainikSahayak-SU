import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_18", tags=["mod_18-ration-card-member-change"])

ChangeType = Literal["add_member", "name_correction"]


class RationCardMemberChangeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    change_type: ChangeType
    applicant_name: str = Field(min_length=2, max_length=120)
    state: str = Field(min_length=2, max_length=100)
    district: str = Field(min_length=2, max_length=120)
    household_member_name: str = Field(min_length=2, max_length=120)
    corrected_member_name: str | None = Field(default=None, min_length=2, max_length=120)
    relationship_as_declared: str = Field(min_length=2, max_length=80)
    reason_or_context: str = Field(min_length=10, max_length=1000)
    card_reference_last_four: str | None = Field(default=None, pattern=r"^[0-9]{4}$")
    representative_authority_confirmed: bool = False

    @field_validator(
        "applicant_name", "state", "district", "household_member_name", "corrected_member_name",
        "relationship_as_declared", "reason_or_context",
    )
    @classmethod
    def reject_blank_values(cls, value: str | None) -> str | None:
        if value is None:
            return None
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

    @model_validator(mode="after")
    def validate_name_correction_pair(self):
        if self.change_type == "name_correction" and not self.corrected_member_name:
            raise ValueError("Provide the corrected member name for a name-correction request.")
        if self.change_type == "add_member" and self.corrected_member_name is not None:
            raise ValueError("A corrected member name is only valid for a name-correction request.")
        if self.corrected_member_name == self.household_member_name:
            raise ValueError("The current and corrected member names must differ.")
        return self


@router.post("/draft")
def create_ration_card_member_change_draft(
    payload: RationCardMemberChangeRequest,
) -> dict[str, str]:
    if payload.change_type == "add_member":
        subject = "Request for guidance on adding a household member to a ration card"
        action = "consider the request to add the household member named below"
        context_label = "Addition context"
    else:
        subject = "Request for guidance on correcting a ration-card member name"
        action = "review the request to correct the member name as per valid supporting records"
        context_label = "Correction context"

    reference_line = (
        f"Ration-card reference ending: {payload.card_reference_last_four}\n"
        if payload.card_reference_last_four
        else "Ration-card reference: [provide only through the official secure channel if required]\n"
    )
    authority_line = (
        "I confirm that I am acting for this household with the necessary authority as I understand it. "
        "This declaration is self-reported and has not been independently verified.\n"
        if payload.representative_authority_confirmed
        else "I will confirm the required applicant/representative authority with the competent authority before proceeding.\n"
    )
    name_line = (
        f"Requested corrected name (as provided): {payload.corrected_member_name}\\n"
        if payload.change_type == "name_correction" else ""
    )
    draft = (
        "To,\nThe Designated Ration Card / Public Distribution Office\n"
        f"{payload.district}, {payload.state}\n\n"
        f"Subject: {subject}\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, request that you guide me and {action}.\n"
        f"{reference_line}"
        f"Household member name (as provided): {payload.household_member_name}\n"
        + (f"Requested corrected name (as provided): {payload.corrected_member_name}\n" if payload.change_type == "name_correction" else "")
        f"Relationship (as declared by applicant): {payload.relationship_as_declared}\n"
        f"{context_label}: {payload.reason_or_context}\n\n"
        f"{authority_line}"
        "Please advise the current applicable process, required documents and the official channel "
        "for submitting a request. I understand that the competent authority will verify the facts, "
        "documents, household details and eligibility under applicable rules.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_18",
        "module_name": "Ration Card Member Add / Name Correction",
        "change_type": payload.change_type,
        "representative_authority_status": (
            "self_reported_confirmed" if payload.representative_authority_confirmed else "not_confirmed"
        ),
        "card_reference_provided": 'true' if payload.card_reference_last_four is not None else 'false',
        "draft": draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "notice": (
            "Editable preparation draft only. Add-member and name-correction requests are separate "
            "user-selected workflows. Names, relationships and authority are self-declared, not verified. "
            "No eligibility decision, official record change or submission occurs. This draft does not "
            "contain jurisdiction-verified document rules; confirm current requirements with the competent "
            "Food and Supplies authority. Never share OTPs, passwords, Aadhaar numbers or a full ration-card "
            "number in an unsecured channel."
        ),
    }
