from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_12", tags=["mod_12-gst-profit-calculator"])
_CENT = Decimal("0.01")


class GstProfitRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    purchase_cost: Decimal = Field(gt=0, le=Decimal("1000000000"), max_digits=14, decimal_places=2)
    selling_price_before_tax: Decimal = Field(gt=0, le=Decimal("1000000000"), max_digits=14, decimal_places=2)
    additional_expenses: Decimal = Field(default=Decimal("0"), ge=0, le=Decimal("1000000000"), max_digits=14, decimal_places=2)
    gst_rate_percent: Decimal = Field(ge=0, le=100, max_digits=7, decimal_places=4)

    @field_validator("purchase_cost", "selling_price_before_tax", "additional_expenses", "gst_rate_percent", mode="before")
    @classmethod
    def reject_boolean_amounts(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid monetary or rate inputs.")
        return value


def _rounded(value: Decimal) -> float:
    return float(value.quantize(_CENT, rounding=ROUND_HALF_UP))


@router.post("/calculate")
def calculate_gst_and_profit(payload: GstProfitRequest) -> dict[str, float | str]:
    with localcontext() as context:
        context.prec = 40
        taxable_sale = payload.selling_price_before_tax
        gst_amount = taxable_sale * payload.gst_rate_percent / Decimal("100")
        customer_total = taxable_sale + gst_amount
        total_cost = payload.purchase_cost + payload.additional_expenses
        gross_profit = taxable_sale - total_cost
        margin_percent = gross_profit / taxable_sale * Decimal("100")
        markup_percent = gross_profit / total_cost * Decimal("100")

    return {
        "module_code": "mod_12",
        "module_name": "GST Tax & Shop Profit Margin Calculator",
        "currency": "INR",
        "taxable_selling_price": _rounded(taxable_sale),
        "gst_rate_percent": float(payload.gst_rate_percent),
        "illustrative_gst_amount": _rounded(gst_amount),
        "illustrative_gst_amount_exact_inr": format(gst_amount.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "customer_total_including_gst": _rounded(customer_total),
        "customer_total_exact_inr": format(customer_total.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "purchase_cost": _rounded(payload.purchase_cost),
        "additional_expenses": _rounded(payload.additional_expenses),
        "total_cost": _rounded(total_cost),
        "total_cost_exact_inr": format(total_cost.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "profit_before_tax_adjustments": _rounded(gross_profit),
        "profit_exact_inr": format(gross_profit.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "profit_status": "profit" if gross_profit > 0 else "break_even" if gross_profit == 0 else "loss",
        "sales_margin_percent": _rounded(margin_percent),
        "cost_markup_percent": _rounded(markup_percent),
        "persistence": "not_saved",
        "notice": "Illustrative shop calculation only, not GST filing or tax advice. Confirm the applicable GST rate, input-tax-credit eligibility, valuation, invoicing and tax treatment with an authorised professional. GST collected is shown separately and is not counted as shop profit.",
    }
