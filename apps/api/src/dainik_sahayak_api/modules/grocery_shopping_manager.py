from decimal import Decimal, ROUND_HALF_UP
import unicodedata
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictBool, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_39", tags=["mod_39-shopping-manager"])


def _clean(value: str) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if not value or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
        raise ValueError("Enter valid non-blank text without control characters.")
    return value


class ShoppingItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    item: str = Field(min_length=1, max_length=100)
    quantity: Decimal = Field(gt=0, max_digits=10, decimal_places=3)
    unit: str = Field(min_length=1, max_length=24)
    category: str = Field(default="other", min_length=1, max_length=40)
    estimated_unit_price_inr: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    purchased: StrictBool = False

    @field_validator("quantity", "estimated_unit_price_inr", mode="before")
    @classmethod
    def decimal_strings_only(cls, value):
        if value is not None and not isinstance(value, str):
            raise ValueError("Quantities and prices must be decimal strings.")
        return value

    @field_validator("item", "unit", "category")
    @classmethod
    def clean_text(cls, value):
        return _clean(value)


class ShoppingListPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    items: list[ShoppingItem] = Field(min_length=1, max_length=200)
    budget_inr: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)

    @field_validator("budget_inr", mode="before")
    @classmethod
    def budget_decimal_string(cls, value):
        if value is not None and not isinstance(value, str):
            raise ValueError("Budget must be a decimal string.")
        return value


@router.post("/preview")
def preview_shopping_list(payload: ShoppingListPreviewRequest) -> dict:
    known = [item for item in payload.items if item.estimated_unit_price_inr is not None]
    estimate = sum((item.quantity * item.estimated_unit_price_inr for item in known), Decimal("0.00"))
    estimate = estimate.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    money = lambda value: format(value.quantize(Decimal("0.01")), ".2f")
    return {
        "module_code": "mod_39",
        "items": [{
            "item": item.item, "quantity": str(item.quantity), "unit": item.unit,
            "category": item.category, "purchased": item.purchased,
            "price_source": "user_estimate" if item.estimated_unit_price_inr is not None else "not_provided",
        } for item in payload.items],
        "item_count": len(payload.items),
        "estimated_subtotal_inr": money(estimate),
        "items_without_price": len(payload.items) - len(known),
        "budget_inr": money(payload.budget_inr) if payload.budget_inr is not None else None,
        "budget_comparison": "incomplete_price_data" if len(known) != len(payload.items) else (
            "within_budget" if payload.budget_inr is not None and estimate <= payload.budget_inr else
            "over_budget" if payload.budget_inr is not None else "not_set"),
        "price_status": "user_estimates_only",
        "persisted": False,
        "purchase_order_created": False,
        "notice": "Prices and availability are not verified. No purchase, payment or retailer order is created.",
    }
