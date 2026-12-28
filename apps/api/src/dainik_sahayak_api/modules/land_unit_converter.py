from decimal import Decimal, localcontext
from typing import Literal
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(
    prefix="/api/v1/modules/mod_30",
    tags=["mod_30-land-unit-converter-mutation-draft"],
)

AreaUnit = Literal["square_metre", "square_foot", "acre", "hectare", "square_yard", "square_kilometre", "square_mile"]

# Exact definitions for the listed units. Region-dependent units such as bigha,
# katha, and kanal are intentionally excluded because their values vary.
_SQUARE_METRES_PER_UNIT: dict[str, Decimal] = {
    "square_metre": Decimal("1"),
    "square_foot": Decimal("0.09290304"),
    "acre": Decimal("4046.8564224"),
    "hectare": Decimal("10000"),
    "square_yard": Decimal("0.83612736"),
    "square_kilometre": Decimal("1000000"),
    "square_mile": Decimal("2589988.110336"),
}


class LandAreaConversionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False)

    area: Decimal = Field(gt=0, le=Decimal("1000000000000"), max_digits=19, decimal_places=6)
    source_unit: AreaUnit
    target_unit: AreaUnit

    @field_validator("area", mode="before")
    @classmethod
    def require_decimal_string(cls, value):
        if not isinstance(value, str):
            raise ValueError("Enter area as a decimal string.")
        return value

    @field_validator("area")
    @classmethod
    def require_finite_area(cls, value: Decimal) -> Decimal:
        if not value.is_finite():
            raise ValueError("Area must be a finite positive number.")
        return value


class MutationChecklistRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    event_type: Literal["inheritance", "sale", "gift", "partition", "record_correction", "other"]
    jurisdiction: str = Field(min_length=2, max_length=120)

    @field_validator("jurisdiction")
    @classmethod
    def validate_jurisdiction(cls, value: str) -> str:
        normalized = unicodedata.normalize("NFC", value).strip()
        if any(
            unicodedata.category(character) in {"Cc", "Cs"}
            or (
                unicodedata.category(character) == "Cf"
                and character not in {"\u200c", "\u200d"}
            )
            for character in normalized
        ):
            raise ValueError("Jurisdiction must not contain unsafe control characters.")
        return normalized


_CHECKLISTS = {
    "inheritance": (
        "Check the local revenue authority's current inheritance mutation procedure.",
        "Ask the authority which death, succession, and relationship records are required for this case.",
        "Confirm whether all relevant legal heirs must provide declarations or notices.",
        "Keep the authority's acknowledgement and follow-up reference for your records.",
    ),
    "sale": (
        "Check the local revenue authority's current sale-based mutation procedure.",
        "Confirm the accepted registered-transfer document and any required application form.",
        "Ask whether notices, fees, tax receipts, or additional records are required.",
        "Review the application and supporting documents before submitting through the official channel.",
    ),
    "gift": (
        "Check the local revenue authority's current gift-based mutation procedure.",
        "Confirm the accepted registered gift instrument and supporting records.",
        "Ask whether consent, notices, fees, or tax receipts are required.",
        "Keep the authority's acknowledgement and follow-up reference for your records.",
    ),
    "partition": (
        "Check whether the proposed partition requires a registered instrument or revenue-authority order.",
        "Confirm which co-owner consents, notices, maps, or survey records are required.",
        "Do not treat this checklist as a boundary or ownership determination.",
        "Ask the authority how objections and corrections are handled.",
    ),
    "record_correction": (
        "Identify the exact entry to be corrected and check the authority's correction procedure.",
        "Ask which primary records are accepted as evidence for the requested correction.",
        "Keep copies of the submitted request and the authority's acknowledgement.",
        "Do not alter official records yourself or assume a correction has been approved.",
    ),
    "other": (
        "Describe the requested change to the relevant local revenue authority.",
        "Ask for the current application form and jurisdiction-specific supporting-document list.",
        "Confirm applicable fees, notices, deadlines, and submission channels directly with the authority.",
        "Keep the acknowledgement and follow-up reference for your records.",
    ),
}


@router.post("/convert")
def convert_land_area(payload: LandAreaConversionRequest) -> dict[str, object]:
    with localcontext() as context:
        context.prec = 40
        square_metres = payload.area * _SQUARE_METRES_PER_UNIT[payload.source_unit]
        converted = square_metres / _SQUARE_METRES_PER_UNIT[payload.target_unit]
        if not converted.is_finite():
            raise ValueError("The supplied area cannot be converted safely.")

    return {
        "module_code": "mod_30",
        "task": "area_conversion",
        "input_area": format(payload.area, "f"),
        "source_unit": payload.source_unit,
        "converted_area": format(converted.quantize(Decimal("0.000001")), "f"),
        "conversion_factor": format(
            (_SQUARE_METRES_PER_UNIT[payload.source_unit] / _SQUARE_METRES_PER_UNIT[payload.target_unit]).quantize(Decimal("0.000000000001")),
            "f",
        ),
        "target_unit": payload.target_unit,
        "conversion_basis": "Exact square-metre definitions for the listed units.",
        "regional_units_supported": False,
        "persistence": "not_saved",
        "notice": (
            "This is a mathematical area conversion, not a land survey, title search, "
            "ownership check, cadastral boundary determination, or legal measurement. "
            "Bigha, katha, kanal and other region-dependent units are excluded because "
            "their definitions vary by jurisdiction. Confirm the applicable local unit "
            "and official measurement with the relevant authority or qualified surveyor."
        ),
    }


@router.post("/mutation-checklist")
def create_mutation_checklist(payload: MutationChecklistRequest) -> dict[str, object]:
    return {
        "module_code": "mod_30",
        "task": "mutation_preparation_checklist",
        "event_type": payload.event_type,
        "jurisdiction_user_entered": payload.jurisdiction,
        "checklist": list(_CHECKLISTS[payload.event_type]),
        "application_submitted": False,
        "ownership_verified": False,
        "mutation_approved": False,
        "persistence": "not_saved",
        "notice": (
            "General preparation guidance only. Requirements vary by jurisdiction and "
            "case. Confirm current forms, evidence, fees and procedure directly with the "
            "relevant revenue authority. This helper does not determine ownership, provide "
            "legal advice, survey boundaries, alter records, or submit an application."
        ),
    }
