from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_10", tags=["mod_10-loan-emi-calculator"])
_CENT = Decimal("0.01")


class LoanEmiRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    principal_amount: Decimal = Field(ge=Decimal("0.01"), le=Decimal("1000000000"), allow_inf_nan=False, max_digits=15, decimal_places=2)
    annual_interest_rate_percent: Decimal = Field(ge=Decimal("0"), le=Decimal("100"), allow_inf_nan=False, max_digits=7, decimal_places=4)
    tenure_months: int = Field(gt=0, le=600, strict=True)

    @field_validator("principal_amount", "annual_interest_rate_percent", mode="before")
    @classmethod
    def require_decimal_strings(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid numeric inputs.")
        return value


@router.post("/calculate")
def calculate_loan_emi(payload: LoanEmiRequest) -> dict[str, float | int | str]:
    with localcontext() as context:
        context.prec = 40
        monthly_rate = payload.annual_interest_rate_percent / Decimal("1200")
        if monthly_rate == 0:
            monthly_emi = payload.principal_amount / Decimal(payload.tenure_months)
        else:
            # Decimal inverse-power form avoids overflow at the permitted rate/tenure limits.
            discount_factor = (Decimal("1") + monthly_rate) ** (-payload.tenure_months)
            monthly_emi = payload.principal_amount * monthly_rate / (Decimal("1") - discount_factor)

        total_payment = monthly_emi * Decimal(payload.tenure_months)
        total_interest = total_payment - payload.principal_amount
        rounded_emi = monthly_emi.quantize(_CENT, rounding=ROUND_HALF_UP)
        rounded_total = total_payment.quantize(_CENT, rounding=ROUND_HALF_UP)
        rounded_interest = total_interest.quantize(_CENT, rounding=ROUND_HALF_UP)
        rounded_principal = payload.principal_amount.quantize(_CENT, rounding=ROUND_HALF_UP)

    return {
        "module_code": "mod_10",
        "module_name": "Loan EMI & Total Interest Calculator",
        "currency": "INR",
        "monthly_emi": float(rounded_emi),
        "monthly_emi_exact_inr": format(rounded_emi, ".2f"),
        "total_payment": float(rounded_total),
        "total_payment_exact_inr": format(rounded_total, ".2f"),
        "total_interest": float(rounded_interest),
        "total_interest_exact_inr": format(rounded_interest, ".2f"),
        "principal_amount": float(rounded_principal),
        "principal_amount_exact_inr": format(rounded_principal, ".2f"),
        "tenure_months": payload.tenure_months,
        "annual_interest_rate_percent": float(payload.annual_interest_rate_percent),
        "repayment_frequency": "monthly",
        "persistence": "not_saved",
        "notice": "Illustrative calculation only. Actual lender charges, taxes, fees and rounding may differ.",
    }
