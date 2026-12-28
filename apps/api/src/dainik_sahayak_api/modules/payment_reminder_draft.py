from datetime import date
from decimal import Decimal
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(
    prefix="/api/v1/modules/mod_28",
    tags=["mod_28-money-recovery-cheque-bounce-reminder"],
)


class PaymentReminderRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    sender_name: str = Field(min_length=2, max_length=120)
    recipient_name: str = Field(min_length=2, max_length=120)
    amount_inr: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    due_date: date
    payment_purpose: str = Field(min_length=2, max_length=180)
    reference_note: str | None = Field(default=None, max_length=100)
    additional_message: str | None = Field(default=None, max_length=300)

    @field_validator("amount_inr", mode="before")
    @classmethod
    def require_decimal_string(cls, value):
        if not isinstance(value, str):
            raise ValueError("Enter the payment amount as a decimal string.")
        return value

    @field_validator(
        "sender_name",
        "recipient_name",
        "payment_purpose",
        "reference_note",
        "additional_message",
    )
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(
            unicodedata.category(ch) in {"Cc", "Cf"}
            and ch not in {"\u200c", "\u200d"}
            for ch in value
        ):
            raise ValueError("Enter non-blank text without unsafe control or formatting characters.")
        return value


@router.post("/draft")
def create_payment_reminder_draft(payload: PaymentReminderRequest) -> dict[str, object]:
    amount = f"INR {payload.amount_inr:,.2f}"
    paragraphs = [
        "DRAFT PAYMENT REMINDER — REVIEW BEFORE SENDING",
        "",
        f"To: {payload.recipient_name}",
        "",
        "Subject: Polite reminder regarding pending payment",
        "",
        f"Hello {payload.recipient_name},",
        "",
        f"This is a courteous reminder about the payment of {amount} for "
        f"{payload.payment_purpose}. The due date entered in my records is "
        f"{payload.due_date.isoformat()}.",
    ]
    if payload.reference_note:
        paragraphs.append(f"Reference supplied by me: {payload.reference_note}")
    paragraphs.extend([
        "",
        "If you have already made the payment, please disregard this reminder and "
        "share the payment confirmation through a suitable private channel. If the "
        "payment is delayed or a cheque/payment could not be processed, please contact "
        "me so we can clarify the details and discuss a reasonable next step.",
    ])
    if payload.additional_message:
        paragraphs.extend(["", payload.additional_message])
    paragraphs.extend([
        "",
        "Thank you for your attention.",
        "",
        "Regards,",
        payload.sender_name,
    ])
    return {
        "module_code": "mod_28",
        "module_name": "Money Recovery / Cheque Bounce Reminder",
        "generated_on": date.today().isoformat(),
        "amount_inr_user_reported": format(payload.amount_inr, ".2f"),
        "payment_purpose_user_reported": payload.payment_purpose,
        "reference_note_provided": "true" if payload.reference_note else "false",
        "due_date_user_reported": payload.due_date.isoformat(),
        "draft": "\n".join(paragraphs),
        "persistence": "not_saved",
        "submission": "not_sent",
        "payment_status": "not_verified",
        "legal_status": "not_assessed",
        "notice": (
            "Preparation-only, non-legal reminder. Amount, purpose and due date are "
            "user-provided and have not been verified. This is not a statutory demand, "
            "legal notice or finding that a cheque has bounced. No message is sent and "
            "no payment is collected. Do not include bank account numbers, card details, "
            "UPI PINs, passwords or OTPs. For a disputed or cheque-return matter, obtain "
            "qualified legal advice before taking formal action."
        ),
    }
