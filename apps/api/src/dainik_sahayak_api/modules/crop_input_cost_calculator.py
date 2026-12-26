from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_14", tags=["mod_14-crop-input-cost-calculator"])


class CropInputCostRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    land_area_acres: float = Field(gt=0, le=10_000)
    seed_rate_kg_per_acre: float = Field(gt=0, le=10_000)
    seed_price_per_kg: float = Field(gt=0, le=1_000_000)
    fertilizer_rate_kg_per_acre: float = Field(ge=0, le=100_000)
    fertilizer_price_per_kg: float = Field(ge=0, le=1_000_000)
    other_cost_per_acre: float = Field(default=0, ge=0, le=10_000_000)

    @field_validator(
        "land_area_acres",
        "seed_rate_kg_per_acre",
        "seed_price_per_kg",
        "fertilizer_rate_kg_per_acre",
        "fertilizer_price_per_kg",
        "other_cost_per_acre",
    )
    @classmethod
    def require_finite_values(cls, value: float) -> float:
        if not isfinite(value):
            raise ValueError("Values must be finite numbers.")
        return value


@router.post("/estimate")
def estimate_crop_input_cost(payload: CropInputCostRequest) -> dict[str, float | str]:
    seed_quantity = payload.land_area_acres * payload.seed_rate_kg_per_acre
    fertilizer_quantity = payload.land_area_acres * payload.fertilizer_rate_kg_per_acre
    seed_cost = seed_quantity * payload.seed_price_per_kg
    fertilizer_cost = fertilizer_quantity * payload.fertilizer_price_per_kg
    other_cost = payload.land_area_acres * payload.other_cost_per_acre
    total_cost = seed_cost + fertilizer_cost + other_cost
    cost_per_acre = total_cost / payload.land_area_acres
    values = (seed_quantity, fertilizer_quantity, seed_cost, fertilizer_cost, other_cost, total_cost, cost_per_acre)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied crop input values cannot be calculated safely.")

    return {
        "module_code": "mod_14",
        "module_name": "Crop Fertilizer & Seed Cost Calculator",
        "currency": "INR",
        "land_area_acres": round(payload.land_area_acres, 2),
        "estimated_seed_quantity_kg": round(seed_quantity, 2),
        "estimated_fertilizer_quantity_kg": round(fertilizer_quantity, 2),
        "estimated_seed_cost": round(seed_cost, 2),
        "estimated_fertilizer_cost": round(fertilizer_cost, 2),
        "other_cost": round(other_cost, 2),
        "estimated_total_input_cost": round(total_cost, 2),
        "estimated_cost_per_acre": round(cost_per_acre, 2),
        "persistence": "not_saved",
        "notice": (
            "Illustrative input-cost estimate only. Confirm crop-specific seed and fertilizer "
            "rates with local agricultural guidance, soil testing and product labels. "
            "This estimate does not recommend an application rate or guarantee yield."
        ),
    }
