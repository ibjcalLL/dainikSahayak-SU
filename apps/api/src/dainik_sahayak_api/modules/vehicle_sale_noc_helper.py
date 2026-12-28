from datetime import date
from decimal import Decimal
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(
    prefix="/api/v1/modules/mod_31",
    tags=["mod_31-vehicle-sale-noc-rc-helper"],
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
        raise ValueError("Text must not contain unsafe control or formatting characters.")
    return normalized


class VehicleSaleDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False)

    seller_name: str = Field(min_length=2, max_length=100)
    buyer_name: str = Field(min_length=2, max_length=100)
    vehicle_description: str = Field(min_length=2, max_length=120)
    sale_date: date
    consideration_amount: Decimal | None = Field(
        default=None, gt=0, le=Decimal("1000000000"),
        max_digits=13, decimal_places=2,
    )
    finance_status: Literal["unknown", "financed", "no_known_finance"] = "unknown"

    @field_validator("sale_date", mode="before")
    @classmethod
    def require_iso_sale_date(cls, value):
        if not isinstance(value, str):
            raise ValueError("Enter sale_date as an ISO date string.")
        return value

    @field_validator("consideration_amount", mode="before")
    @classmethod
    def require_decimal_string(cls, value):
        if value is not None and not isinstance(value, str):
            raise ValueError("Enter consideration as a decimal string.")
        return value

    @field_validator("seller_name", "buyer_name", "vehicle_description")
    @classmethod
    def validate_text(cls, value: str) -> str:
        return validate_display_text(value)


class VehicleTransferChecklistRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    finance_status: Literal["unknown", "financed", "no_known_finance"]
    jurisdiction: str = Field(min_length=2, max_length=120)

    @field_validator("jurisdiction")
    @classmethod
    def validate_jurisdiction(cls, value: str) -> str:
        return validate_display_text(value)


def _transfer_checklist(finance_status: str) -> list[str]:
    items = [
        "Check the current ownership-transfer procedure and required forms with the relevant RTO.",
        "Confirm the buyer and seller identity and address evidence requirements directly with the RTO.",
        "Check insurance, pollution certificate, tax and other vehicle-document requirements.",
        "Complete the applicable official transfer process and retain the authority acknowledgement.",
        "Confirm the RC record update directly through an official channel; a private sale note is not proof of transfer.",
    ]
    if finance_status == "financed":
        items.insert(
            1,
            "Contact the lender for its current hypothecation-closure and NOC process; this helper cannot clear finance.",
        )
    elif finance_status == "unknown":
        items.insert(
            1,
            "Confirm directly with the lender/RTO whether any loan or hypothecation remains recorded.",
        )
    else:
        items.insert(
            1,
            "Verify directly with the lender/RTO whether any hypothecation is recorded; user selection is not verification.",
        )
    return items


@router.post("/draft")
def create_vehicle_sale_draft(payload: VehicleSaleDraftRequest) -> dict[str, object]:
    amount = (
        format(payload.consideration_amount.quantize(Decimal("0.01")), "f")
        if payload.consideration_amount is not None else None
    )
    return {
        "module_code": "mod_31",
        "task": "private_vehicle_sale_note_draft",
        "seller_name_user_entered": payload.seller_name,
        "buyer_name_user_entered": payload.buyer_name,
        "vehicle_description_user_entered": payload.vehicle_description,
        "sale_date_user_entered": payload.sale_date.isoformat(),
        "consideration_amount_user_entered": amount,
        "finance_status_user_reported": payload.finance_status,
        "finance_status_verified": False,
        "finance_status_confirmation_required": payload.finance_status != "no_known_finance",
        "draft": (
            f"PRIVATE VEHICLE SALE NOTE — DRAFT ONLY\n"
            f"Seller: {payload.seller_name}\nBuyer: {payload.buyer_name}\n"
            f"Vehicle description: {payload.vehicle_description}\n"
            f"Sale date: {payload.sale_date.isoformat()}\n"
            f"Consideration (if entered): {amount if amount is not None else 'Not provided'}\n\n"
            "Both parties should independently verify the vehicle details, payment, "
            "documents and applicable legal requirements before signing any agreement."
        ),
        "document_type": "private_draft_not_statutory_noc",
        "signature_applied": False,
        "ownership_verified": False,
        "loan_cleared": False,
        "rc_transferred": False,
        "application_submitted": False,
        "persistence": "not_saved",
        "notice": (
            "This is an editable private preparation draft, not an RTO-issued NOC, "
            "sale certificate, title verification, lender clearance or proof of RC transfer. "
            "No registration, chassis or engine number, identity number, OTP, document scan "
            "or bank detail is collected. Review all content and obtain appropriate advice "
            "before signing or relying on any agreement."
        ),
    }


@router.post("/transfer-checklist")
def create_vehicle_transfer_checklist(
    payload: VehicleTransferChecklistRequest,
) -> dict[str, object]:
    return {
        "module_code": "mod_31",
        "task": "vehicle_ownership_transfer_preparation",
        "jurisdiction_user_entered": payload.jurisdiction,
        "finance_status_user_reported": payload.finance_status,
        "finance_status_verified": False,
        "finance_status_confirmation_required": payload.finance_status != "no_known_finance",
        "checklist": _transfer_checklist(payload.finance_status),
        "rto_noc_issued": False,
        "ownership_verified": False,
        "loan_cleared": False,
        "rc_transferred": False,
        "application_submitted": False,
        "persistence": "not_saved",
        "notice": (
            "General preparation guidance only. Forms, fees, deadlines and requirements "
            "vary by jurisdiction and vehicle. Confirm current requirements with the "
            "relevant RTO and lender. No VAHAN/RTO or lender integration is connected."
        ),
    }
