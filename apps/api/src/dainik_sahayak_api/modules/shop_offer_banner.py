from datetime import date
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_34", tags=["mod_34-shop-offer-banner"])


class OfferDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    shop_name: str = Field(min_length=1, max_length=120)
    offer_title: str = Field(min_length=3, max_length=120)
    offer_description: str = Field(min_length=3, max_length=500)
    price_text: str = Field(min_length=1, max_length=80)
    valid_from: date
    valid_until: date
    terms: str | None = Field(default=None, max_length=500)
    language: Literal["en"] = "en"

    @field_validator("shop_name", "offer_title", "offer_description", "price_text")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        cleaned = unicodedata.normalize("NFC", value).strip()
        if not cleaned:
            raise ValueError("This field must contain non-whitespace text")
        if any(unicodedata.category(character) in {"Cc", "Cf", "Cs"} for character in value):
            raise ValueError("Control or invisible formatting characters are not allowed.")
        return cleaned

    @field_validator("terms")
    @classmethod
    def strip_optional_terms(cls, value: str | None) -> str | None:
        if value is not None and any(unicodedata.category(character) in {"Cc", "Cf", "Cs"} for character in value):
            raise ValueError("Control or invisible formatting characters are not allowed.")
        return unicodedata.normalize("NFC", value).strip() if value is not None else None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.valid_until < self.valid_from:
            raise ValueError("valid_until must be on or after valid_from")
        return self


@router.post("/draft")
def create_offer_draft(payload: OfferDraftRequest) -> dict[str, str]:
    draft = (
        f"{payload.shop_name}\n"
        f"{payload.offer_title}\n\n"
        f"{payload.offer_description}\n"
        f"Price: {payload.price_text}\n"
        f"Valid: {payload.valid_from.isoformat()} to {payload.valid_until.isoformat()}"
    )
    if payload.terms:
        draft += f"\nTerms: {payload.terms}"
    return {
        "module_code": "mod_34",
        "module_name": "Shop Offer & Festival WhatsApp Banner",
        "language": payload.language,
        "editable_copy": draft,
        "persistence": "not_saved",
        "notice": "Editable promotional copy only. Verify all prices, dates, stock and terms. No banner image is generated or message sent.",
    }
