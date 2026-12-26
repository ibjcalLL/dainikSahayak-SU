from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_34", tags=["mod_34-shop-offer-banner"])

class OfferDraftRequest(BaseModel):
    shop_name: str = Field(min_length=1, max_length=120)
    offer_title: str = Field(min_length=3, max_length=120)
    offer_description: str = Field(min_length=3, max_length=500)
    price_text: str = Field(min_length=1, max_length=80)
    valid_from: date
    valid_until: date
    terms: str | None = Field(default=None, max_length=500)
    language: Literal["en"] = "en"

    @model_validator(mode="after")
    def validate_dates(self):
        if self.valid_until < self.valid_from:
            raise ValueError("valid_until must be on or after valid_from")
        return self

@router.post("/draft")
def create_offer_draft(payload: OfferDraftRequest) -> dict[str, str]:
    terms = payload.terms.strip() if payload.terms else ""
    draft = (
        f"{payload.shop_name.strip()}\\n"
        f"{payload.offer_title.strip()}\\n\\n"
        f"{payload.offer_description.strip()}\\n"
        f"Price: {payload.price_text.strip()}\\n"
        f"Valid: {payload.valid_from.isoformat()} to {payload.valid_until.isoformat()}"
    )
    if terms:
        draft += f"\\nTerms: {terms}"
    return {
        "module_code": "mod_34",
        "module_name": "Shop Offer & Festival WhatsApp Banner",
        "language": payload.language,
        "editable_copy": draft,
        "persistence": "not_saved",
        "notice": "Editable promotional copy only. Verify all prices, dates, stock and terms. No banner image is generated or message sent.",
    }
