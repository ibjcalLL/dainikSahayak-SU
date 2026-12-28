from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_14", tags=["mod_14-crop-input-cost-calculator"])
_CENT = Decimal("0.01")


class CropInputCostRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    land_area_acres: Decimal = Field(gt=0, le=10_000, max_digits=10, decimal_places=4)
    seed_rate_kg_per_acre: Decimal = Field(gt=0, le=10_000, max_digits=10, decimal_places=4)
    seed_price_per_kg: Decimal = Field(gt=0, le=1_000_000, max_digits=12, decimal_places=2)
    fertilizer_rate_kg_per_acre: Decimal = Field(ge=0, le=100_000, max_digits=12, decimal_places=4)
    fertilizer_price_per_kg: Decimal = Field(ge=0, le=1_000_000, max_digits=12, decimal_places=2)
    other_cost_per_acre: Decimal = Field(default=Decimal("0"), ge=0, le=10_000_000, max_digits=12, decimal_places=2)

    @field_validator("land_area_acres", "seed_rate_kg_per_acre", "seed_price_per_kg", "fertilizer_rate_kg_per_acre", "fertilizer_price_per_kg", "other_cost_per_acre", mode="before")
    @classmethod
    def reject_boolean_decimal_inputs(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid crop input assumptions.")
        return value


def _rounded(value: Decimal) -> float:
    return float(value.quantize(_CENT, rounding=ROUND_HALF_UP))


@router.post("/estimate")
def estimate_crop_input_cost(payload: CropInputCostRequest) -> dict[str, float | str]:
    with localcontext() as context:
        context.prec = 40
        seed_quantity = payload.land_area_acres * payload.seed_rate_kg_per_acre
        fertilizer_quantity = payload.land_area_acres * payload.fertilizer_rate_kg_per_acre
        seed_cost = seed_quantity * payload.seed_price_per_kg
        fertilizer_cost = fertilizer_quantity * payload.fertilizer_price_per_kg
        other_cost = payload.land_area_acres * payload.other_cost_per_acre
        total_cost = seed_cost + fertilizer_cost + other_cost
        cost_per_acre = total_cost / payload.land_area_acres

    return {
        "module_code": "mod_14",
        "module_name": "Crop Fertilizer & Seed Cost Calculator",
        "currency": "INR",
        "land_area_acres": _rounded(payload.land_area_acres),
        "seed_rate_kg_per_acre": _rounded(payload.seed_rate_kg_per_acre),
        "seed_price_per_kg": _rounded(payload.seed_price_per_kg),
        "fertilizer_rate_kg_per_acre": _rounded(payload.fertilizer_rate_kg_per_acre),
        "fertilizer_price_per_kg": _rounded(payload.fertilizer_price_per_kg),
        "estimated_seed_quantity_kg": _rounded(seed_quantity),
        "estimated_fertilizer_quantity_kg": _rounded(fertilizer_quantity),
        "estimated_seed_cost": _rounded(seed_cost),
        "estimated_seed_cost_exact_inr": format(seed_cost.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "estimated_fertilizer_cost": _rounded(fertilizer_cost),
        "estimated_fertilizer_cost_exact_inr": format(fertilizer_cost.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "other_cost": _rounded(other_cost),
        "estimated_total_input_cost": _rounded(total_cost),
        "estimated_total_input_cost_exact_inr": format(total_cost.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "estimated_cost_per_acre": _rounded(cost_per_acre),
        "estimated_cost_per_acre_exact_inr": format(cost_per_acre.quantize(_CENT, rounding=ROUND_HALF_UP), ".2f"),
        "persistence": "not_saved",
        "notice": (
            "Illustrative input-cost estimate only. Confirm crop-specific seed and fertilizer "
            "rates with local agricultural guidance, soil testing and product labels. "
            "This estimate does not recommend an application rate or guarantee yield."
        ),
    }
