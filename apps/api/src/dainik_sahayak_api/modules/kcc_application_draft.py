import unicodedata
from decimal import Decimal
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_16", tags=["mod_16-kcc-application-draft"])

KccPurpose = Literal["crop_cultivation", "post_harvest", "farm_assets", "allied_activities"]


class KccApplicationDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    applicant_name: str = Field(min_length=2, max_length=120)
    parent_or_spouse_name: str = Field(min_length=2, max_length=120)
    mobile_number: str = Field(pattern=r"^[6-9][0-9]{9}$")
    village: str = Field(min_length=2, max_length=120)
    district: str = Field(min_length=2, max_length=120)
    state: str = Field(min_length=2, max_length=100)
    landholding_acres: Decimal = Field(gt=Decimal("0"), le=Decimal("100000"), max_digits=9, decimal_places=3)
    crop_and_season: str = Field(min_length=2, max_length=240)
    requested_credit_limit_inr: Decimal = Field(gt=Decimal("0"), le=Decimal("100000000"), max_digits=11, decimal_places=2)
    purpose: KccPurpose
    bank_branch: str | None = Field(default=None, max_length=180)
    include_mobile_in_draft: bool = False

    @field_validator("landholding_acres", "requested_credit_limit_inr", mode="before")
    @classmethod
    def reject_boolean_financial_inputs(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid KCC financial inputs.")
        return value

    @field_validator(
        "applicant_name", "parent_or_spouse_name", "village", "district",
        "state", "crop_and_season", "bank_branch",
    )
    @classmethod
    def require_safe_meaningful_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("This field must contain meaningful text.")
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


@router.post("/draft")
def create_kcc_application_draft(payload: KccApplicationDraftRequest) -> dict[str, object]:
    purpose_labels = {
        "crop_cultivation": "Crop cultivation",
        "post_harvest": "Post-harvest expenses",
        "farm_assets": "Farm assets and maintenance",
        "allied_activities": "Allied agricultural activities",
    }
    branch_line = f"Bank / branch: {payload.bank_branch}\n" if payload.bank_branch else ""
    mobile_line = f"Mobile: {payload.mobile_number}" if payload.include_mobile_in_draft else "Mobile: [add only if required by the bank]"
    draft = (
        "To,\nThe Branch Manager\n"
        f"{payload.bank_branch or '[Bank and branch name]'}\n\n"
        "Subject: Request for consideration of a Kisan Credit Card (KCC) facility\n\n"
        "Respected Sir/Madam,\n\n"
        f"I, {payload.applicant_name}, child/spouse of {payload.parent_or_spouse_name}, "
        f"residing at {payload.village}, {payload.district}, {payload.state}, "
        "request your guidance and consideration for a KCC facility.\n\n"
        f"Landholding (as declared): {payload.landholding_acres:g} acres\n"
        f"Crop / season: {payload.crop_and_season}\n"
        f"Proposed purpose: {purpose_labels[payload.purpose]}\n"
        f"Requested credit limit (indicative): INR {payload.requested_credit_limit_inr:,.2f}\n"
        f"{branch_line}"
        "I understand that eligibility, scale of finance, permitted activities, limit, "
        "security, documentation and final sanction are subject to the bank's current "
        "rules, verification and assessment. I will provide supporting records as required.\n\n"
        "Yours faithfully,\n"
        f"{payload.applicant_name}\n"
        f"{mobile_line}"
    )
    return {
        "module_code": "mod_16",
        "module_name": "Kisan Credit Card (KCC) Application Draft",
        "purpose": payload.purpose,
        "landholding_acres_as_declared": format(payload.landholding_acres, 'f'),
        "requested_credit_limit_inr_as_declared": format(payload.requested_credit_limit_inr, 'f'),
        "crop_and_season_as_declared": payload.crop_and_season,
        "draft": draft,
        "mobile_number_included": payload.include_mobile_in_draft,
        "persistence": "not_saved",
        "submission": "not_submitted",
        "notice": (
            "Editable request draft only. This is not a KCC application, eligibility decision "
            "or credit approval. Verify current bank and government requirements, declared "
            "land/crop details and supporting documents with the chosen bank. No data is saved "
            "by this endpoint and nothing is sent to a bank."
        ),
    }
