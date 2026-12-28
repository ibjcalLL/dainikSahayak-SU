"""Fail-closed eSign readiness boundary; never simulates a signature."""
from fastapi import APIRouter, HTTPException

from .integration_registry import get_integration_readiness

router = APIRouter(prefix="/api/v1/platform/esign", tags=["sr03-23-esign"])

@router.get("/readiness")
def esign_readiness() -> dict[str, object]:
    integration = get_integration_readiness("INT-04")
    if integration is None:
        raise HTTPException(status_code=503, detail="eSign readiness is unavailable.")
    return {
        "capability_id": "SR03-23",
        "provider": integration["provider"],
        "provider_status": integration["status"],
        "external_calls_enabled": integration["external_calls_enabled"],
        "signing_available": False,
        "safe_fallback": integration["safe_fallback"],
        "notice": (
            "No authorised eSign provider is configured. This service does not sign, "
            "stamp, certify, timestamp or submit documents."
        ),
    }
