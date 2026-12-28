from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_11", tags=["mod_11-savings-estimator"])
_CENT = Decimal("0.01")


class SipScenarioRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    monthly_contribution: Decimal = Field(gt=Decimal("0"), le=Decimal("10000000"), allow_inf_nan=False, max_digits=12, decimal_places=2)
    annual_assumed_return_percent: Decimal = Field(ge=Decimal("-100"), le=Decimal("100"), allow_inf_nan=False, max_digits=7, decimal_places=4)
    tenure_months: int = Field(gt=0, le=600, strict=True)

    @field_validator("monthly_contribution", "annual_assumed_return_percent", mode="before")
    @classmethod
    def require_decimal_strings(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid numeric inputs.")
        return value


def _future_value(monthly_contribution: Decimal, annual_return_percent: Decimal, months: int) -> Decimal:
    monthly_rate = annual_return_percent / Decimal("1200")
    if monthly_rate == 0:
        return monthly_contribution * months
    factor = (Decimal("1") + monthly_rate) ** months
    return monthly_contribution * ((factor - Decimal("1")) / monthly_rate)


def _money(value: Decimal) -> Decimal:
    return value.quantize(_CENT, rounding=ROUND_HALF_UP)


@router.post("/sip-scenario")
def calculate_sip_scenario(payload: SipScenarioRequest) -> dict[str, object]:
    with localcontext() as context:
        context.prec = 40
        invested = payload.monthly_contribution * payload.tenure_months
        projected = _future_value(payload.monthly_contribution, payload.annual_assumed_return_percent, payload.tenure_months)
        zero_return = _future_value(payload.monthly_contribution, Decimal("0"), payload.tenure_months)
        gain_or_loss = projected - invested
        rounded_invested = _money(invested)
        rounded_projected = _money(projected)
        rounded_zero_return = _money(zero_return)
        rounded_gain_or_loss = _money(gain_or_loss)

    return {
        "module_code": "mod_11",
        "module_name": "Post Office RD / SIP Savings Estimator",
        "scenario_type": "user_assumed_sip_illustration",
        "currency": "INR",
        "monthly_contribution": float(_money(payload.monthly_contribution)),
        "annual_assumed_return_percent": float(payload.annual_assumed_return_percent),
        "tenure_months": payload.tenure_months,
        "contribution_timing": "month_end",
        "compounding_frequency": "monthly",
        "total_contributions": float(rounded_invested),
        "total_contributions_exact_inr": format(rounded_invested, ".2f"),
        "illustrative_scenarios": {
            "assumed_return": float(rounded_projected),
            "assumed_return_exact_inr": format(rounded_projected, ".2f"),
            "zero_return": float(rounded_zero_return),
            "zero_return_exact_inr": format(rounded_zero_return, ".2f"),
        },
        "illustrative_gain_or_loss": float(rounded_gain_or_loss),
        "illustrative_gain_or_loss_exact_inr": format(rounded_gain_or_loss, ".2f"),
        "calculation": "Monthly contributions assumed at month-end; monthly rate is annual assumption divided by 12. Decimal arithmetic and half-up paise rounding are used.",
        "persistence": "not_saved",
        "notice": "Illustration only, not investment advice or a guaranteed return. Actual market returns, fees, taxes and timing may differ. No official Post Office RD rate is applied.",
    }
