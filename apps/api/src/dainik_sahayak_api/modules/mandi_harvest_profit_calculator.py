from math import isfinite

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_15", tags=["mod_15-mandi-harvest-profit-calculator"])


class MandiHarvestProfitRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    land_area_acres: float = Field(gt=0, le=10_000)
    yield_quintals_per_acre: float = Field(gt=0, le=100_000)
    sale_price_per_quintal: float = Field(gt=0, le=10_000_000)
    cultivation_cost_per_acre: float = Field(ge=0, le=100_000_000)
    harvesting_cost_per_quintal: float = Field(ge=0, le=1_000_000)
    transport_cost_per_quintal: float = Field(ge=0, le=1_000_000)
    market_fees_total: float = Field(ge=0, le=100_000_000)
    other_cost_total: float = Field(default=0, ge=0, le=100_000_000)

    @field_validator(
        "land_area_acres", "yield_quintals_per_acre", "sale_price_per_quintal",
        "cultivation_cost_per_acre", "harvesting_cost_per_quintal",
        "transport_cost_per_quintal", "market_fees_total", "other_cost_total",
    )
    @classmethod
    def require_finite_values(cls, value: float) -> float:
        if not isfinite(value):
            raise ValueError("Values must be finite numbers.")
        return value


@router.post("/estimate")
def estimate_mandi_harvest_profit(payload: MandiHarvestProfitRequest) -> dict[str, float | str]:
    quantity = payload.land_area_acres * payload.yield_quintals_per_acre
    gross_revenue = quantity * payload.sale_price_per_quintal
    cultivation_cost = payload.land_area_acres * payload.cultivation_cost_per_acre
    harvesting_cost = quantity * payload.harvesting_cost_per_quintal
    transport_cost = quantity * payload.transport_cost_per_quintal
    total_cost = cultivation_cost + harvesting_cost + transport_cost + payload.market_fees_total + payload.other_cost_total
    net_profit = gross_revenue - total_cost
    values = (quantity, gross_revenue, cultivation_cost, harvesting_cost, transport_cost, total_cost, net_profit)
    if not all(isfinite(value) for value in values):
        raise ValueError("The supplied harvest and market values cannot be calculated safely.")

    return {
        "module_code": "mod_15",
        "module_name": "Mandi Harvest Profit & Transport Calculator",
        "currency": "INR",
        "land_area_acres": round(payload.land_area_acres, 2),
        "estimated_harvest_quantity_quintals": round(quantity, 2),
        "estimated_gross_revenue": round(gross_revenue, 2),
        "estimated_cultivation_cost": round(cultivation_cost, 2),
        "estimated_harvesting_cost": round(harvesting_cost, 2),
        "estimated_transport_cost": round(transport_cost, 2),
        "market_fees_total": round(payload.market_fees_total, 2),
        "other_cost_total": round(payload.other_cost_total, 2),
        "estimated_total_cost": round(total_cost, 2),
        "estimated_net_profit": round(net_profit, 2),
        "estimated_profit_per_acre": round(net_profit / payload.land_area_acres, 2),
        "persistence": "not_saved",
        "notice": (
            "Illustrative planning estimate only. Actual yield, quality deductions, "
            "market price, commission, taxes, weighing, loading and transport charges vary. "
            "Confirm local mandi rules and buyer terms; this is not a price forecast or guarantee."
        ),
    }
