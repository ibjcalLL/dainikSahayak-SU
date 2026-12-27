from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/v1/modules/mod_10", tags=["mod_10-loan-emi-calculator"])


class LoanEmiRequest(BaseModel):
    principal_amount: float = Field(ge=0.01, le=1_000_000_000, allow_inf_nan=False)
    annual_interest_rate_percent: float = Field(ge=0, le=100, allow_inf_nan=False)
    tenure_months: int = Field(gt=0, le=600)


@router.post("/calculate")
def calculate_loan_emi(payload: LoanEmiRequest) -> dict[str, float | int | str]:
    monthly_rate = payload.annual_interest_rate_percent / 1200
    if monthly_rate == 0:
        monthly_emi = payload.principal_amount / payload.tenure_months
    else:
        # Inverse-power form avoids overflow at the permitted rate/tenure limits.
        discount_factor = (1 + monthly_rate) ** (-payload.tenure_months)
        monthly_emi = payload.principal_amount * monthly_rate / (1 - discount_factor)

    total_payment = monthly_emi * payload.tenure_months
    total_interest = total_payment - payload.principal_amount
    values = (monthly_emi, total_payment, total_interest)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied loan values cannot be calculated safely.")

    return {
        "module_code": "mod_10",
        "module_name": "Loan EMI & Total Interest Calculator",
        "currency": "INR",
        "monthly_emi": round(monthly_emi, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2),
        "principal_amount": round(payload.principal_amount, 2),
        "tenure_months": payload.tenure_months,
        "persistence": "not_saved",
        "notice": "Illustrative calculation only. Actual lender charges, taxes, fees and rounding may differ.",
    }
