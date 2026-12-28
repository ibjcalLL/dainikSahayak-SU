from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_13", tags=["mod_13-gold-loan-estimator"])


class GoldLoanEstimateRequest(BaseModel):
    gold_weight_grams: float = Field(gt=0, le=100_000, allow_inf_nan=False)
    purity_karat: float = Field(ge=14, le=24, allow_inf_nan=False)
    market_price_per_gram: float = Field(gt=0, le=1_000_000, allow_inf_nan=False)
    loan_to_value_percent: float = Field(gt=0, le=100, allow_inf_nan=False)
    annual_interest_rate_percent: float = Field(ge=0, le=100, allow_inf_nan=False)
    tenure_months: int = Field(strict=True, gt=0, le=600)

    @field_validator("gold_weight_grams", "purity_karat", "market_price_per_gram", "loan_to_value_percent", "annual_interest_rate_percent", mode="before")
    @classmethod
    def reject_boolean_numeric_inputs(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid numeric inputs.")
        return value


@router.post("/estimate")
def estimate_gold_loan(payload: GoldLoanEstimateRequest) -> dict[str, float | int | str]:
    purity_adjusted_value = (
        payload.gold_weight_grams
        * payload.market_price_per_gram
        * payload.purity_karat
        / 24
    )
    estimated_loan_amount = purity_adjusted_value * payload.loan_to_value_percent / 100
    estimated_simple_interest = (
        estimated_loan_amount
        * payload.annual_interest_rate_percent
        / 100
        * payload.tenure_months
        / 12
    )
    total_repayment = estimated_loan_amount + estimated_simple_interest
    values = (purity_adjusted_value, estimated_loan_amount, estimated_simple_interest, total_repayment)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied gold-loan values cannot be calculated safely.")

    return {
        "module_code": "mod_13",
        "module_name": "Gold Loan Value & Interest Estimator",
        "currency": "INR",
        "purity_adjusted_gold_value": round(purity_adjusted_value, 2),
        "estimated_loan_amount": round(estimated_loan_amount, 2),
        "estimated_simple_interest": round(estimated_simple_interest, 2),
        "estimated_total_repayment": round(total_repayment, 2),
        "tenure_months": payload.tenure_months,
        "loan_to_value_percent": payload.loan_to_value_percent,
        "annual_interest_rate_percent": payload.annual_interest_rate_percent,
        "calculation_basis": "purity_adjusted_value_with_simple_interest",
        "interest_method": "simple_interest_estimate",
        "persistence": "not_saved",
        "notice": (
            "Illustrative estimate only. Actual lender valuation, purity testing, "
            "eligible LTV, fees, compounding, repayment schedule and auction rules may differ."
        ),
    }
