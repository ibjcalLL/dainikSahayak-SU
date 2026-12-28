"""Read-only, fail-closed inventory of external integration readiness.

Unknown providers remain unavailable. This registry does not probe external
services, claim eligibility, or enable provider calls.
"""
from copy import deepcopy

_INTEGRATIONS: tuple[dict[str, object], ...] = (
    {"integration_id": "INT-01", "family": "UPI payments and merchant collection", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "No in-app payment; use clearly labelled external/manual instructions."},
    {"integration_id": "INT-02", "family": "Government service portals and status APIs", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "User-guided draft and official portal link; user completes submission."},
    {"integration_id": "INT-03", "family": "DigiLocker and authorised document access", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "User-provided upload with provenance; never label it independently verified."},
    {"integration_id": "INT-04", "family": "eSign and digital signature", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Download or print draft for independent signing; do not simulate a signature."},
    {"integration_id": "INT-05", "family": "Document authenticity and issuer verification", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Label documents uploaded or OCR-extracted, not independently verified."},
    {"integration_id": "INT-06", "family": "Weather and rainfall data", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Show timestamped last-known data or state live data is unavailable."},
    {"integration_id": "INT-07", "family": "Agricultural market and mandi prices", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "User-entered price with source note; never fabricate current prices."},
    {"integration_id": "INT-08", "family": "Maps, geocoding and routing", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Manual location entry and approved text directions."},
    {"integration_id": "INT-09", "family": "Push, SMS and email delivery", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Local notifications and in-app inbox; disclose delivery unavailability."},
    {"integration_id": "INT-10", "family": "Email account connection and sending", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Generate a copyable draft without connecting an account."},
    {"integration_id": "INT-11", "family": "Healthcare, appointments and insurance", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "User-managed records and notes; no diagnosis or claim-approval promise."},
    {"integration_id": "INT-12", "family": "Logistics, shipping and cross-border fulfilment", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Seller-arranged fulfilment with transparent status; no unsupported delivery promise."},
    {"integration_id": "INT-13", "family": "Identity, KYC and financial data aggregation", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "User-entered information; no credential collection or unrestricted account access."},
    {"integration_id": "INT-14", "family": "AI, speech and translation providers", "provider": None, "status": "unidentified", "external_calls_enabled": False, "safe_fallback": "Deterministic navigation and typed interaction when provider features are unavailable."},
)


def list_integration_readiness() -> dict[str, object]:
    """Return a defensive copy so callers cannot mutate the process registry."""
    integrations = deepcopy(_INTEGRATIONS)
    provider_selected_count = sum(bool(item.get("provider")) for item in integrations)
    externally_enabled_count = sum(item.get("external_calls_enabled") is True for item in integrations)
    return {
        "integration_count": len(integrations),
        "provider_selected_count": provider_selected_count,
        "externally_enabled_count": externally_enabled_count,
        "overall_status": "ready" if integrations and externally_enabled_count == len(integrations) else "not_ready",
        "external_calls_enabled": externally_enabled_count == len(integrations) and bool(integrations),
        "integrations": integrations,
        "notice": (
            "Provider identities, eligibility and authorisations have not been verified. "
            "No external provider calls are enabled by this registry."
        ),
    }


def get_integration_readiness(integration_id: str) -> dict[str, object] | None:
    """Return one exact integration record as a defensive copy, or None."""
    if not isinstance(integration_id, str) or len(integration_id) != 6:
        return None
    if not integration_id.startswith("INT-") or not integration_id[4:].isdigit():
        return None
    for item in _INTEGRATIONS:
        if item["integration_id"] == integration_id:
            return deepcopy(item)
    return None
