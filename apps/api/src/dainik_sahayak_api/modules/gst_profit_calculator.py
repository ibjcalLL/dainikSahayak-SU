from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_12", tags=["mod_12-gst-profit-calculator"])


class GstProfitRequest(BaseModel):
    purchase_cost: float = Field(gt=0, le=1_000_000_000)
    selling_price_before_tax: float = Field(gt=0, le=1_000_000_000)
    additional_expenses: float = Field(default=0, ge=0, le=1_000_000_000)
    gst_rate_percent: float = Field(ge=0, le=100)

    @field_validator("purchase_cost", "selling_price_before_tax", "additional_expenses", "gst_rate_percent")
    @classmethod
    def require_finite_values(cls, value: float) -> float:
        if not isfinite(value):
            raise ValueError("Values must be finite numbers.")
        return value


@router.post("/calculate")
def calculate_gst_and_profit(payload: GstProfitRequest) -> dict[str, float | str]:
    taxable_sale = payload.selling_price_before_tax
    gst_amount = taxable_sale * payload.gst_rate_percent / 100
    customer_total = taxable_sale + gst_amount
    total_cost = payload.purchase_cost + payload.additional_expenses
    gross_profit = taxable_sale - total_cost
    margin_percent = gross_profit / taxable_sale * 100
    markup_percent = gross_profit / total_cost * 100
    values = (gst_amount, customer_total, total_cost, gross_profit, margin_percent, markup_percent)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied values cannot be calculated safely.")

    return {
        "module_code": "mod_12",
        "module_name": "GST Tax & Shop Profit Margin Calculator",
        "currency": "INR",
        "taxable_selling_price": round(taxable_sale, 2),
        "gst_rate_percent": payload.gst_rate_percent,
        "illustrative_gst_amount": round(gst_amount, 2),
        "customer_total_including_gst": round(customer_total, 2),
        "purchase_cost": round(payload.purchase_cost, 2),
        "additional_expenses": round(payload.additional_expenses, 2),
        "total_cost": round(total_cost, 2),
        "profit_before_tax_adjustments": round(gross_profit, 2),
        "sales_margin_percent": round(margin_percent, 2),
        "cost_markup_percent": round(markup_percent, 2),
        "persistence": "not_saved",
        "notice": "Illustrative shop calculation only, not GST filing or tax advice. Confirm the applicable GST rate, input-tax-credit eligibility, valuation, invoicing and tax treatment with an authorised professional. GST collected is shown separately and is not counted as shop profit.",
    }
