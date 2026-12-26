from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/v1/modules/mod_11", tags=["mod_11-savings-estimator"])


class SipScenarioRequest(BaseModel):
    monthly_contribution: float = Field(gt=0, le=10_000_000)
    annual_assumed_return_percent: float = Field(ge=-100, le=100)
    tenure_months: int = Field(gt=0, le=600)


def _future_value(monthly_contribution: float, annual_return_percent: float, months: int) -> float:
    monthly_rate = annual_return_percent / 1200
    if monthly_rate == 0:
        return monthly_contribution * months
    factor = (1 + monthly_rate) ** months
    return monthly_contribution * ((factor - 1) / monthly_rate)


@router.post("/sip-scenario")
def calculate_sip_scenario(payload: SipScenarioRequest) -> dict[str, float | int | str | dict[str, float]]:
    invested = payload.monthly_contribution * payload.tenure_months
    projected = _future_value(
        payload.monthly_contribution,
        payload.annual_assumed_return_percent,
        payload.tenure_months,
    )
    zero_return = _future_value(payload.monthly_contribution, 0, payload.tenure_months)
    values = (invested, projected, zero_return, projected - invested)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied savings assumptions cannot be calculated safely.")

    return {
        "module_code": "mod_11",
        "module_name": "Post Office RD / SIP Savings Estimator",
        "scenario_type": "user_assumed_sip_illustration",
        "currency": "INR",
        "monthly_contribution": round(payload.monthly_contribution, 2),
        "annual_assumed_return_percent": payload.annual_assumed_return_percent,
        "tenure_months": payload.tenure_months,
        "total_contributions": round(invested, 2),
        "illustrative_scenarios": {
            "assumed_return": round(projected, 2),
            "zero_return": round(zero_return, 2),
        },
        "illustrative_gain_or_loss": round(projected - invested, 2),
        "calculation": "Monthly contributions assumed at month-end; monthly rate is annual assumption divided by 12.",
        "persistence": "not_saved",
        "notice": "Illustration only, not investment advice or a guaranteed return. Actual market returns, fees, taxes and timing may differ. No official Post Office RD rate is applied.",
    }
