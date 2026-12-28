from decimal import Decimal, ROUND_HALF_UP, localcontext

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_15", tags=["mod_15-mandi-harvest-profit-calculator"])
_CENT = Decimal("0.01")


class MandiHarvestProfitRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    land_area_acres: Decimal = Field(gt=0, le=10_000, max_digits=10, decimal_places=4)
    yield_quintals_per_acre: Decimal = Field(gt=0, le=100_000, max_digits=12, decimal_places=4)
    sale_price_per_quintal: Decimal = Field(gt=0, le=10_000_000, max_digits=14, decimal_places=2)
    cultivation_cost_per_acre: Decimal = Field(ge=0, le=100_000_000, max_digits=14, decimal_places=2)
    harvesting_cost_per_quintal: Decimal = Field(ge=0, le=1_000_000, max_digits=12, decimal_places=2)
    transport_cost_per_quintal: Decimal = Field(ge=0, le=1_000_000, max_digits=12, decimal_places=2)
    market_fees_total: Decimal = Field(ge=0, le=100_000_000, max_digits=14, decimal_places=2)
    other_cost_total: Decimal = Field(default=Decimal("0"), ge=0, le=100_000_000, max_digits=14, decimal_places=2)

    @field_validator("land_area_acres", "yield_quintals_per_acre", "sale_price_per_quintal", "cultivation_cost_per_acre", "harvesting_cost_per_quintal", "transport_cost_per_quintal", "market_fees_total", "other_cost_total", mode="before")
    @classmethod
    def reject_boolean_decimal_inputs(cls, value):
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid mandi estimate assumptions.")
        return value


def _rounded(value: Decimal) -> float:
    return float(value.quantize(_CENT, rounding=ROUND_HALF_UP))


@router.post("/estimate")
def estimate_mandi_harvest_profit(payload: MandiHarvestProfitRequest) -> dict[str, float | str]:
    with localcontext() as context:
        context.prec = 40
        quantity = payload.land_area_acres * payload.yield_quintals_per_acre
        gross_revenue = quantity * payload.sale_price_per_quintal
        cultivation_cost = payload.land_area_acres * payload.cultivation_cost_per_acre
        harvesting_cost = quantity * payload.harvesting_cost_per_quintal
        transport_cost = quantity * payload.transport_cost_per_quintal
        total_cost = cultivation_cost + harvesting_cost + transport_cost + payload.market_fees_total + payload.other_cost_total
        net_profit = gross_revenue - total_cost
        profit_per_acre = net_profit / payload.land_area_acres

    return {
        "module_code": "mod_15",
        "module_name": "Mandi Harvest Profit & Transport Calculator",
        "currency": "INR",
        "land_area_acres": _rounded(payload.land_area_acres),
        "estimated_harvest_quantity_quintals": _rounded(quantity),
        "estimated_gross_revenue": _rounded(gross_revenue),
        "estimated_cultivation_cost": _rounded(cultivation_cost),
        "estimated_harvesting_cost": _rounded(harvesting_cost),
        "estimated_transport_cost": _rounded(transport_cost),
        "market_fees_total": _rounded(payload.market_fees_total),
        "other_cost_total": _rounded(payload.other_cost_total),
        "estimated_total_cost": _rounded(total_cost),
        "estimated_net_profit": _rounded(net_profit),
        "estimated_profit_per_acre": _rounded(profit_per_acre),
        "profit_status": "profit" if net_profit > 0 else "break_even" if net_profit == 0 else "loss",
        "persistence": "not_saved",
        "notice": (
            "Illustrative planning estimate only. Actual yield, quality deductions, "
            "market price, commission, taxes, weighing, loading and transport charges vary. "
            "Confirm local mandi rules and buyer terms; this is not a price forecast or guarantee."
        ),
    }
