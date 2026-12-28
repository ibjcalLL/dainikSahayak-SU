from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_13", tags=["mod_13-gold-loan-estimator"])
_CENT = Decimal("0.01")


class GoldLoanEstimateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)
    gold_weight_grams: Decimal = Field(gt=0, le=100_000, max_digits=12, decimal_places=4)
    purity_karat: Decimal = Field(ge=14, le=24, max_digits=5, decimal_places=2)
    market_price_per_gram: Decimal = Field(gt=0, le=1_000_000, max_digits=12, decimal_places=2)
    loan_to_value_percent: Decimal = Field(gt=0, le=100, max_digits=6, decimal_places=3)
    annual_interest_rate_percent: Decimal = Field(ge=0, le=100, max_digits=6, decimal_places=3)
    tenure_months: int = Field(strict=True, gt=0, le=600)

    @field_validator("gold_weight_grams", "purity_karat", "market_price_per_gram",
                     "loan_to_value_percent", "annual_interest_rate_percent", mode="before")
    @classmethod
    def reject_boolean_numeric_inputs(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid numeric inputs.")
        return value


def _money(value: Decimal) -> Decimal:
    return value.quantize(_CENT, rounding=ROUND_HALF_UP)


@router.post("/estimate")
def estimate_gold_loan(payload: GoldLoanEstimateRequest) -> dict[str, float | int | str]:
    with localcontext() as context:
        context.prec = 40
        purity_adjusted_value = payload.gold_weight_grams * payload.market_price_per_gram * payload.purity_karat / Decimal("24")
        estimated_loan_amount = purity_adjusted_value * payload.loan_to_value_percent / Decimal("100")
        estimated_simple_interest = estimated_loan_amount * payload.annual_interest_rate_percent * payload.tenure_months / Decimal("1200")
        total_repayment = estimated_loan_amount + estimated_simple_interest
        rounded_value, rounded_loan = _money(purity_adjusted_value), _money(estimated_loan_amount)
        rounded_interest, rounded_repayment = _money(estimated_simple_interest), _money(total_repayment)
    return {
        "module_code": "mod_13", "module_name": "Gold Loan Value & Interest Estimator", "currency": "INR",
        "purity_adjusted_gold_value": float(rounded_value), "purity_adjusted_gold_value_exact_inr": format(rounded_value, ".2f"),
        "estimated_loan_amount": float(rounded_loan), "estimated_loan_amount_exact_inr": format(rounded_loan, ".2f"),
        "estimated_simple_interest": float(rounded_interest), "estimated_simple_interest_exact_inr": format(rounded_interest, ".2f"),
        "estimated_total_repayment": float(rounded_repayment), "estimated_total_repayment_exact_inr": format(rounded_repayment, ".2f"),
        "tenure_months": payload.tenure_months, "loan_to_value_percent": float(payload.loan_to_value_percent),
        "annual_interest_rate_percent": float(payload.annual_interest_rate_percent),
        "calculation_basis": "purity_adjusted_value_with_simple_interest", "interest_method": "simple_interest_estimate",
        "persistence": "not_saved",
        "notice": "Illustrative estimate only. Actual lender valuation, purity testing, eligible LTV, fees, compounding, repayment schedule and auction rules may differ.",
    }
