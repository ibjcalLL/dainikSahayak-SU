import logging
import unicodedata
from typing import Annotated, Literal
from contextlib import asynccontextmanager

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from fastapi import FastAPI, HTTPException, Path, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .config import settings
from .database import check_database_connection, engine
from .integration_registry import get_integration_readiness, list_integration_readiness
from .pagination import paginate
from .catalogue_search import rank_catalogue_items, suggest_catalogue_items
from .request_context import RequestIdLogFilter, reset_current_request_id, resolve_request_id, set_current_request_id
from .dashboard_personalization import router as dashboard_personalization_router
from .task_automation import router as task_automation_router
from .document_verification_readiness import router as document_verification_readiness_router
from .esign_readiness import router as esign_readiness_router
from .form_autofill_preview import router as form_autofill_preview_router
from .shared_integration_adapters import router as shared_integration_adapters_router
from .modules.gold_loan_estimator import router as gold_loan_estimator_router
from .modules.crop_input_cost_calculator import router as crop_input_cost_calculator_router
from .modules.mandi_harvest_profit_calculator import router as mandi_harvest_profit_calculator_router
from .modules.kcc_application_draft import router as kcc_application_draft_router
from .modules.electricity_bill_complaint_draft import router as electricity_bill_complaint_draft_router
from .modules.ration_card_member_change_draft import router as ration_card_member_change_draft_router
from .modules.civil_registration_late_request import router as civil_registration_late_request_router
from .modules.character_domicile_application_draft import router as character_domicile_application_draft_router
from .modules.name_spelling_correction_draft import router as name_spelling_correction_draft_router
from .modules.fee_concession_application import router as fee_concession_application_router
from .modules.medical_leave_application import router as medical_leave_application_router
from .modules.employer_noc_draft import router as employer_noc_draft_router
from .modules.resignation_letter import router as resignation_letter_router
from .modules.marriage_biodata_formatter import router as marriage_biodata_formatter_router
from .modules.payment_reminder_draft import router as payment_reminder_draft_router
from .modules.identity_document_helper import router as identity_document_helper_router
from .shared_capabilities_29_33 import router as shared_capabilities_29_33_router
from .shared_capabilities_34_38 import router as shared_capabilities_34_38_router
from .modules.land_unit_converter import router as land_unit_converter_router
from .modules.vehicle_sale_noc_helper import router as vehicle_sale_noc_helper_router
from .modules.pension_application_preparation import router as pension_application_preparation_router
from .modules.school_transfer_request import router as school_transfer_request_router
from .modules.gst_profit_calculator import router as gst_profit_calculator_router
from .modules.leave_application import router as leave_application_router
from .modules.bank_kyc_update import router as bank_kyc_update_router
from .modules.loan_emi_calculator import router as loan_emi_calculator_router
from .modules.resume_builder import router as resume_builder_router
from .modules.savings_estimator import router as savings_estimator_router
from .modules.shop_offer_banner import router as shop_offer_banner_router
from .modules.udyam_msme_helper import router as udyam_msme_helper_router
from .modules.utility_connection_helper import router as utility_connection_helper_router
from .modules.income_scholarship_certificate import router as income_scholarship_certificate_router
from .modules.family_budget_expense_manager import router as family_budget_expense_manager_router
from .modules.medicine_health_reminder import router as medicine_health_reminder_router
from .modules.lost_cheque_atm_incident import router as lost_cheque_atm_incident_router
from .modules.rent_agreement_draft import router as rent_agreement_draft_router
from .modules.lost_property_complaint_draft import router as lost_property_complaint_draft_router
from .modules.cash_memo_draft import router as cash_memo_draft_router
from .modules.customer_credit_ledger_preview import router as customer_credit_ledger_preview_router
from .modules.salary_slip_preview import router as salary_slip_preview_router
from .modules.grocery_shopping_manager import router as grocery_shopping_manager_router
from .modules.family_calendar import router as family_calendar_router
from .modules.bill_reminder import router as bill_reminder_router
from .modules.scheme_discovery import router as scheme_discovery_router
from .modules.sr04_modules_43_56 import router as sr04_modules_43_56_router
from .modules.sr04_modules_57_71 import router as sr04_modules_57_71_router
from .modules.sr04_modules_72_86 import router as sr04_modules_72_86_router
from .modules.sr04_modules_87_102 import router as sr04_modules_87_102_router

def normalize_catalogue_term(value: str) -> str:
    """Normalise Unicode canonically and collapse whitespace for multilingual catalogue search."""
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())


CapabilityLifecycle = Literal["planned", "in_development", "implemented", "deprecated"]


class SharedCapability(BaseModel):
    """Stable public representation of one registered shared capability."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    capability_id: str = Field(pattern=r"^(0[1-9]|[12][0-9]|3[0-8])$")
    display_name: str = Field(min_length=1, max_length=160)
    lifecycle_status: CapabilityLifecycle

    @field_validator("display_name")
    @classmethod
    def display_name_must_not_be_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("display_name must not be blank")
        return cleaned


class SharedCapabilityList(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    capabilities: list[SharedCapability] = Field(max_length=38)

    @field_validator("capabilities")
    @classmethod
    def capability_ids_must_be_unique(cls, value: list[SharedCapability]) -> list[SharedCapability]:
        identifiers = [item.capability_id for item in value]
        if len(identifiers) != len(set(identifiers)):
            raise ValueError("capability IDs must be unique")
        return value


class SharedCapabilitySearchResults(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    results: list[SharedCapability] = Field(max_length=38)

    @field_validator("results")
    @classmethod
    def capability_ids_must_be_unique(cls, value: list[SharedCapability]) -> list[SharedCapability]:
        identifiers = [item.capability_id for item in value]
        if len(identifiers) != len(set(identifiers)):
            raise ValueError("capability IDs must be unique")
        return value


class SharedCapabilitySummary(BaseModel):
    """Lifecycle counts only; it deliberately does not certify implementation."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    total: int = Field(ge=0, le=38)
    planned: int = Field(ge=0, le=38)
    in_development: int = Field(ge=0, le=38)
    implemented: int = Field(ge=0, le=38)
    deprecated: int = Field(ge=0, le=38)
    implementation_percent: float = Field(ge=0, le=100)
    measurement: Literal["catalogue_lifecycle_only"]
    verification_claim: Literal["not_assessed"]

    @model_validator(mode="after")
    def counts_and_percentage_must_reconcile(self):
        counts = self.planned + self.in_development + self.implemented + self.deprecated
        if counts != self.total:
            raise ValueError("lifecycle counts must add up to total")
        expected = round(self.implemented / self.total * 100, 2) if self.total else 0.0
        if self.implementation_percent != expected:
            raise ValueError("implementation_percent must match the lifecycle counts")
        return self


logger = logging.getLogger("dainik_sahayak.api")
logger.addFilter(RequestIdLogFilter())

def reject_unicode_control_characters(value: str) -> None:
    if any(
        unicodedata.category(character) == "Cc"
        or unicodedata.category(character) == "Cs"
        or (
            unicodedata.category(character) == "Cf"
            and character not in {"\u200c", "\u200d"}
        )
        for character in value
    ):
        raise HTTPException(status_code=422, detail="Control characters are not allowed.")

def validation_error_response(request: Request, error: RequestValidationError) -> JSONResponse:
    """Return stable validation details without echoing unsafe or sensitive input values."""
    def safe_label(value: object, limit: int = 200) -> str:
        cleaned = "".join(
            character for character in str(value)
            if unicodedata.category(character) not in {"Cc", "Cs"}
            and (unicodedata.category(character) != "Cf" or character in {"\u200c", "\u200d"})
        )
        return cleaned[:limit]

    safe_errors = []
    for item in error.errors()[:50]:
        raw_location = item.get("loc", ())
        location = [
            part if isinstance(part, int) else safe_label(part, 80)
            for part in raw_location[:12]
            if isinstance(part, (str, int))
        ]
        safe_errors.append({
            "loc": location,
            "msg": safe_label(item.get("msg", "Invalid request value")),
            "type": safe_label(item.get("type", "value_error"), 80),
        })
    return JSONResponse(status_code=422, content={"detail": safe_errors})




@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    engine.dispose()


app = FastAPI(
    title="Dainik Sahayak API",
    version="0.1.0",
    description="Stable Release platform API; module business routes are delivered through reviewed domain contracts.",
    docs_url=None if settings.app_env == "production" else "/docs",
    redoc_url=None if settings.app_env == "production" else "/redoc",
    openapi_url=None if settings.app_env == "production" else "/openapi.json",
    lifespan=lifespan,
)
app.add_exception_handler(RequestValidationError, validation_error_response)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.allowed_hosts)


@app.middleware("http")
async def add_security_headers(request, call_next):
    request_id, _generated = resolve_request_id(request.headers.get("X-Request-ID"))
    request.state.request_id = request_id
    context_token = set_current_request_id(request_id)
    try:
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        response.headers.setdefault("Cache-Control", "no-store")
        response.headers.setdefault("Pragma", "no-cache")
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "camera=(self), microphone=(self), geolocation=(self)")
        response.headers.setdefault("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        response.headers.setdefault("Cross-Origin-Resource-Policy", "same-site")
        response.headers.setdefault("X-Permitted-Cross-Domain-Policies", "none")
        return response
    finally:
        reset_current_request_id(context_token)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-Request-ID"],
    expose_headers=["X-Request-ID"],
)


@app.get("/health/live", tags=["health"])
def get_liveness() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/health/ready", tags=["health"])
def get_readiness():
    try:
        check_database_connection()
    except SQLAlchemyError as error:
        logger.warning("Database readiness check failed: %s", type(error).__name__)
        return JSONResponse(status_code=503, content={"status": "not_ready"})
    return {"status": "ready", "database": "reachable"}


@app.get("/api/v1/integrations/status", tags=["integrations"])
def get_integration_status() -> dict[str, object]:
    """Expose verified integration readiness without implying provider availability."""
    return list_integration_readiness()


@app.get("/api/v1/integrations/status/{integration_id}", tags=["integrations"])
def get_single_integration_status(integration_id: str = Path(pattern=r"^INT-[0-9]{2}$")) -> dict[str, object]:
    """Return one exact integration readiness record without exposing other entries."""
    record = get_integration_readiness(integration_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Integration readiness record not found.")
    return record


@app.get("/api/v1/meta", tags=["metadata"])
def get_api_metadata() -> dict[str, str]:
    return {
        "service": "dainik-sahayak-api",
        "apiVersion": "v1",
        "environment": settings.app_env,
    }

@app.get("/api/v1/modules", tags=["modules"])
def list_service_modules() -> dict[str, list[dict[str, str | None]]]:
    with engine.connect() as connection:
        rows = connection.execute(
            text(
                "SELECT module_code, display_name, lifecycle_status "
                "FROM service_module_catalog ORDER BY module_code"
            )
        )
        modules = [dict(row._mapping) for row in rows]
    return {"modules": modules}
@app.get("/api/v1/modules/page", tags=["modules"])
def page_service_modules(
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0, le=100000)] = 0,
) -> dict[str, object]:
    """Return a stable, bounded page of the approved module catalogue with continuation metadata."""
    modules = list_service_modules()["modules"]
    page = paginate(modules, limit=limit, offset=offset, max_limit=100, max_offset=100000)
    return {
        "items": list(page.items),
        "pagination": {
            "limit": page.limit,
            "offset": page.offset,
            "total": page.total,
            "has_more": page.has_more,
            "next_offset": page.next_offset,
        },
    }


@app.get("/api/v1/search", tags=["platform"])
def search_service_catalog(
    q: str = Query(min_length=2, max_length=100, pattern=r"^[^\x00-\x1f\x7f]+$"),
    limit: Annotated[int, Query(ge=1, le=102)] = 102,
    offset: Annotated[int, Query(ge=0, le=1000)] = 0,
) -> dict[str, list[dict[str, str | None]]]:
    """Search the approved service catalogue with bounded, backwards-compatible pagination."""
    reject_unicode_control_characters(q)
    needle = normalize_catalogue_term(q)
    if len(needle) < 2:
        return {"results": []}
    modules = list_service_modules()["modules"]
    matches = rank_catalogue_items(
        modules, needle, code_key="module_code", name_key="display_name"
    )[:102]
    return {"results": [
        {"module_code": item["module_code"], "display_name": item["display_name"],
         "lifecycle_status": item["lifecycle_status"]}
        for item in matches[offset:offset + limit]
    ]}


@app.get("/api/v1/search/capabilities", tags=["platform"], response_model=SharedCapabilitySearchResults)
def search_shared_capabilities(
    q: str = Query(min_length=2, max_length=100, pattern=r"^[^\x00-\x1f\x7f]+$"),
    limit: Annotated[int, Query(ge=1, le=38)] = 38,
    offset: Annotated[int, Query(ge=0, le=1000)] = 0,
) -> dict[str, list[dict[str, str]]]:
    """Search approved shared capability IDs and display names with bounded pagination."""
    reject_unicode_control_characters(q)
    needle = normalize_catalogue_term(q)
    if len(needle) < 2:
        return {"results": []}
    capabilities = list_shared_capabilities()["capabilities"]
    matches = rank_catalogue_items(
        capabilities, needle, code_key="capability_id", name_key="display_name"
    )[:38]
    return {"results": list(matches[offset:offset + limit])}


@app.get("/api/v1/capabilities", tags=["platform"], response_model=SharedCapabilityList)
def list_shared_capabilities(
    lifecycle_status: Annotated[
        str | None,
        Query(pattern=r"^(planned|in_development|implemented|deprecated)$"),
    ] = None,
    limit: Annotated[int, Query(ge=1, le=38)] = 38,
    offset: Annotated[int, Query(ge=0, le=1000)] = 0,
) -> dict[str, list[dict[str, str]]]:
    """List shared capabilities with bounded pagination and optional lifecycle filtering."""
    query = (
        "SELECT capability_id, display_name, lifecycle_status "
        "FROM shared_capability_catalog "
        "WHERE (CAST(:lifecycle_status AS text) IS NULL OR lifecycle_status = CAST(:lifecycle_status AS text)) "
        "ORDER BY capability_id "
        "LIMIT :page_limit OFFSET :page_offset"
    )
    with engine.connect() as connection:
        rows = connection.execute(
            text(query),
            {
                "lifecycle_status": lifecycle_status,
                "page_limit": limit,
                "page_offset": offset,
            },
        )
        capabilities = [
            {
                "capability_id": str(row.capability_id).zfill(2),
                "display_name": row.display_name,
                "lifecycle_status": row.lifecycle_status,
            }
            for row in rows
        ]
    return {"capabilities": capabilities}




@app.get("/api/v1/catalog/search", tags=["platform"])
def search_unified_catalogue(
    q: str = Query(min_length=2, max_length=100, pattern=r"^[^\\x00-\\x1f\\x7f]+$"),
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0, le=1000)] = 0,
    lifecycle_status: str | None = Query(
        default=None, pattern=r"^(planned|in_development|implemented|deprecated)$"
    ),
    kind: str | None = Query(default=None, pattern=r"^(module|capability)$"),
) -> dict[str, object]:
    """Search service modules and shared capabilities in one bounded result set."""
    reject_unicode_control_characters(q)
    needle = normalize_catalogue_term(q)
    modules = list_service_modules()["modules"]
    capabilities = list_shared_capabilities()["capabilities"]
    if lifecycle_status is not None:
        modules = [item for item in modules if item["lifecycle_status"] == lifecycle_status]
        capabilities = [item for item in capabilities if item["lifecycle_status"] == lifecycle_status]
    if kind == "module":
        capabilities = []
    elif kind == "capability":
        modules = []
    module_matches = rank_catalogue_items(
        modules, needle, code_key="module_code", name_key="display_name"
    ) if len(needle) >= 2 else []
    capability_matches = rank_catalogue_items(
        capabilities, needle, code_key="capability_id", name_key="display_name"
    ) if len(needle) >= 2 else []
    matches: list[dict[str, str]] = [
        {"kind": "module", "id": str(item["module_code"]),
         "display_name": str(item["display_name"] or ""),
         "lifecycle_status": str(item["lifecycle_status"])}
        for item in module_matches
    ] + [
        {"kind": "capability", "id": str(item["capability_id"]),
         "display_name": str(item["display_name"]),
         "lifecycle_status": str(item["lifecycle_status"])}
        for item in capability_matches
    ]
    matches.sort(key=lambda item: (0 if item["kind"] == "module" else 1, item["id"]))
    page = paginate(matches, limit=limit, offset=offset, max_limit=100, max_offset=1000)
    return {"results": list(page.items), "pagination": {
        "limit": page.limit, "offset": page.offset, "total": page.total,
        "has_more": page.has_more, "next_offset": page.next_offset,
    }}




@app.get("/api/v1/catalog/suggestions", tags=["platform"])
def suggest_catalogue(
    q: str = Query(min_length=2, max_length=100, pattern=r"^[^\\x00-\\x1f\\x7f]+$"),
    limit: Annotated[int, Query(ge=1, le=20)] = 8,
    kind: str | None = Query(default=None, pattern=r"^(module|capability)$"),
) -> dict[str, list[dict[str, str]]]:
    """Return a small prefix-only suggestion set for interactive catalogue search."""
    reject_unicode_control_characters(q)
    modules = list_service_modules()["modules"] if kind != "capability" else []
    capabilities = list_shared_capabilities()["capabilities"] if kind != "module" else []
    module_matches = suggest_catalogue_items(
        modules, q, code_key="module_code", name_key="display_name"
    )
    capability_matches = suggest_catalogue_items(
        capabilities, q, code_key="capability_id", name_key="display_name"
    )
    results = [
        {"kind": "module", "id": str(item["module_code"]),
         "display_name": str(item["display_name"] or ""),
         "lifecycle_status": str(item["lifecycle_status"])}
        for item in module_matches
    ] + [
        {"kind": "capability", "id": str(item["capability_id"]),
         "display_name": str(item["display_name"]),
         "lifecycle_status": str(item["lifecycle_status"])}
        for item in capability_matches
    ]
    results.sort(key=lambda item: (0 if item["kind"] == "module" else 1, item["id"]))
    return {"results": results[:limit]}


@app.get("/api/v1/capabilities/summary", tags=["platform"], response_model=SharedCapabilitySummary)
def get_shared_capability_summary() -> dict[str, int | float | str]:
    """Summarise catalogue lifecycle only; this is not test or release verification."""
    with engine.connect() as connection:
        row = connection.execute(
            text(
                "SELECT COUNT(*) AS total, "
                "COUNT(*) FILTER (WHERE lifecycle_status = 'planned') AS planned, "
                "COUNT(*) FILTER (WHERE lifecycle_status = 'in_development') AS in_development, "
                "COUNT(*) FILTER (WHERE lifecycle_status = 'implemented') AS implemented, "
                "COUNT(*) FILTER (WHERE lifecycle_status = 'deprecated') AS deprecated "
                "FROM shared_capability_catalog"
            )
        ).first()
    total = int(row.total)
    implemented = int(row.implemented)
    return {
        "total": total,
        "planned": int(row.planned),
        "in_development": int(row.in_development),
        "implemented": implemented,
        "deprecated": int(row.deprecated),
        "implementation_percent": round(implemented / total * 100, 2) if total else 0.0,
        "measurement": "catalogue_lifecycle_only",
        "verification_claim": "not_assessed",
    }


@app.get("/api/v1/capabilities/{capability_id}", tags=["platform"], response_model=SharedCapability)
def get_shared_capability(capability_id: int = Path(ge=1, le=38)) -> dict[str, str]:
    """Return one registered shared capability without implying it is implemented."""
    with engine.connect() as connection:
        row = connection.execute(
            text(
                "SELECT capability_id, display_name, lifecycle_status "
                "FROM shared_capability_catalog WHERE capability_id = :capability_id"
            ),
            {"capability_id": capability_id},
        ).first()
    if row is None:
        raise HTTPException(status_code=404, detail="Shared capability not found.")
    return {
        "capability_id": str(row.capability_id).zfill(2),
        "display_name": row.display_name,
        "lifecycle_status": row.lifecycle_status,
    }


app.include_router(dashboard_personalization_router)
app.include_router(task_automation_router)
app.include_router(form_autofill_preview_router)
app.include_router(document_verification_readiness_router)
app.include_router(esign_readiness_router)
app.include_router(shared_integration_adapters_router)
app.include_router(gold_loan_estimator_router)
app.include_router(crop_input_cost_calculator_router)
app.include_router(mandi_harvest_profit_calculator_router)
app.include_router(kcc_application_draft_router)
app.include_router(electricity_bill_complaint_draft_router)
app.include_router(ration_card_member_change_draft_router)
app.include_router(civil_registration_late_request_router)
app.include_router(character_domicile_application_draft_router)
app.include_router(name_spelling_correction_draft_router)
app.include_router(school_transfer_request_router)
app.include_router(fee_concession_application_router)
app.include_router(medical_leave_application_router)
app.include_router(employer_noc_draft_router)
app.include_router(resignation_letter_router)
app.include_router(marriage_biodata_formatter_router)
app.include_router(payment_reminder_draft_router)
app.include_router(identity_document_helper_router)
app.include_router(shared_capabilities_29_33_router)
app.include_router(shared_capabilities_34_38_router)
app.include_router(land_unit_converter_router)
app.include_router(vehicle_sale_noc_helper_router)
app.include_router(pension_application_preparation_router)
app.include_router(gst_profit_calculator_router)
app.include_router(leave_application_router)
app.include_router(bank_kyc_update_router)
app.include_router(loan_emi_calculator_router)
app.include_router(resume_builder_router)
app.include_router(savings_estimator_router)
app.include_router(shop_offer_banner_router)
app.include_router(udyam_msme_helper_router)
app.include_router(utility_connection_helper_router)
app.include_router(income_scholarship_certificate_router)
app.include_router(family_budget_expense_manager_router)
app.include_router(medicine_health_reminder_router)
app.include_router(lost_cheque_atm_incident_router)
app.include_router(rent_agreement_draft_router)
app.include_router(lost_property_complaint_draft_router)
app.include_router(cash_memo_draft_router)
app.include_router(customer_credit_ledger_preview_router)
app.include_router(salary_slip_preview_router)
app.include_router(grocery_shopping_manager_router)
app.include_router(family_calendar_router)
app.include_router(bill_reminder_router)
app.include_router(scheme_discovery_router)
app.include_router(sr04_modules_43_56_router)
app.include_router(sr04_modules_57_71_router)
app.include_router(sr04_modules_72_86_router)
app.include_router(sr04_modules_87_102_router)
