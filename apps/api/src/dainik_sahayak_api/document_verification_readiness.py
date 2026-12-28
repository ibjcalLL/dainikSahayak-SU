"""Fail-closed document authenticity readiness boundary."""
from fastapi import APIRouter, HTTPException

from .integration_registry import get_integration_readiness

router = APIRouter(prefix="/api/v1/platform/document-verification", tags=["sr03-22-document-verification"])

@router.get("/readiness")
def document_verification_readiness() -> dict[str, object]:
    integration = get_integration_readiness("INT-05")
    if integration is None:
        raise HTTPException(status_code=503, detail="Document verification readiness is unavailable.")
    return {
        "capability_id": "SR03-22",
        "provider": integration["provider"],
        "provider_status": integration["status"],
        "external_calls_enabled": integration["external_calls_enabled"],
        "verification_available": False,
        "safe_fallback": integration["safe_fallback"],
        "notice": (
            "No issuer-authorised verification provider is configured. Uploaded, scanned or "
            "OCR-extracted documents must not be described as authentic or independently verified."
        ),
    }
