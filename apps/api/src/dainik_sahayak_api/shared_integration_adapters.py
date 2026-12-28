"""Consent-gated, fail-closed shared integration adapter boundaries.

These endpoints validate and preview user intent only. Provider calls remain disabled
until identity, eligibility, legal basis, security review and sandbox evidence exist.
"""
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator

from .integration_registry import get_integration_readiness

router = APIRouter(prefix="/api/v1/platform/integrations", tags=["sr03-24-28-integration-adapters"])


def _readiness(capability_id: str, integration_id: str, boundary: str) -> dict[str, object]:
    integration = get_integration_readiness(integration_id)
    if integration is None:
        raise HTTPException(status_code=503, detail="Integration readiness is unavailable.")
    return {
        "capability_id": capability_id,
        "integration_id": integration_id,
        "provider": integration["provider"],
        "provider_status": integration["status"],
        "external_calls_enabled": integration["external_calls_enabled"],
        "available": False,
        "safe_fallback": integration["safe_fallback"],
        "boundary": boundary,
        "notice": "Readiness only. No provider request, transaction, message, document access or emergency alert is performed.",
    }


@router.get("/government-gateway/readiness")
def government_gateway_readiness() -> dict[str, object]:
    return _readiness("SR03-24", "INT-02", "official_portal_submission_not_available")


@router.get("/digilocker/readiness")
def digilocker_readiness() -> dict[str, object]:
    return _readiness("SR03-25", "INT-03", "document_fetch_and_issuer_verification_not_available")


@router.get("/upi/readiness")
def upi_readiness() -> dict[str, object]:
    return _readiness("SR03-26", "INT-01", "payment_creation_and_collection_not_available")


@router.get("/notifications/readiness")
def notification_readiness() -> dict[str, object]:
    return _readiness("SR03-27", "INT-09", "push_sms_email_delivery_not_available")


@router.get("/family-emergency/readiness")
def family_emergency_readiness() -> dict[str, object]:
    result = _readiness("SR03-28", "INT-09", "emergency_contact_dispatch_not_available")
    result["emergency_dispatch_available"] = False
    return result


class GovernmentRequestPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    service_code: str = Field(min_length=2, max_length=64, pattern=r"^[A-Za-z0-9._-]+$")
    request_summary: str = Field(min_length=3, max_length=500)

    @field_validator("request_summary")
    @classmethod
    def clean_summary(cls, value: str) -> str:
        value = value.strip()
        if not value or any(ord(ch) < 32 for ch in value):
            raise ValueError("Request summary must be non-blank and contain no control characters.")
        return value


@router.post("/government-gateway/request/preview")
def preview_government_request(payload: GovernmentRequestPreview) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit user consent is required.")
    return {
        "capability_id": "SR03-24",
        "service_code": payload.service_code,
        "request_summary": payload.request_summary,
        "status": "user_review_required",
        "submission": "not_submitted",
        "external_calls_enabled": False,
        "notice": "Review the official portal and current requirements yourself. This preview is not an application or government acknowledgement.",
    }


class DigiLockerImportPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    document_types: list[Literal["identity", "education", "vehicle", "other"]] = Field(min_length=1, max_length=8)

    @field_validator("document_types")
    @classmethod
    def unique_document_types(cls, value: list[str]) -> list[str]:
        if len(value) != len(set(value)):
            raise ValueError("Document types must be unique.")
        return value


@router.post("/digilocker/import/preview")
def preview_digilocker_import(payload: DigiLockerImportPreview) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit consent is required before requesting document access.")
    return {
        "capability_id": "SR03-25",
        "requested_document_types": payload.document_types,
        "consent_recorded_for_preview": True,
        "document_access": "not_requested",
        "issuer_verification": "not_performed",
        "external_calls_enabled": False,
        "notice": "No DigiLocker account is connected and no document is fetched. Use only an authorised provider flow after independent approval.",
    }


class UpiPaymentPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    amount_paise: int = Field(gt=0, le=100_000_000)
    purpose: str = Field(min_length=3, max_length=160)

    @field_validator("purpose")
    @classmethod
    def clean_purpose(cls, value: str) -> str:
        value = value.strip()
        if not value or any(ord(ch) < 32 for ch in value):
            raise ValueError("Payment purpose must be non-blank and contain no control characters.")
        return value


@router.post("/upi/payment/preview")
def preview_upi_payment(payload: UpiPaymentPreview) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit user confirmation is required.")
    return {
        "capability_id": "SR03-26",
        "amount_paise": payload.amount_paise,
        "currency": "INR",
        "purpose": payload.purpose,
        "payment_intent": "preview_only",
        "transaction_created": False,
        "money_moved": False,
        "external_calls_enabled": False,
        "notice": "No UPI collect request, QR, deep link or payment transaction is created. Never treat this preview as a payment instruction or receipt.",
    }


class NotificationPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    channels: list[Literal["push", "sms", "email"]] = Field(min_length=1, max_length=3)
    title: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=500)

    @field_validator("channels")
    @classmethod
    def unique_channels(cls, value: list[str]) -> list[str]:
        if len(value) != len(set(value)):
            raise ValueError("Notification channels must be unique.")
        return value

    @field_validator("title", "message")
    @classmethod
    def clean_text(cls, value: str) -> str:
        value = value.strip()
        if not value or any(ord(ch) < 32 for ch in value):
            raise ValueError("Notification text must be non-blank and contain no control characters.")
        return value


@router.post("/notifications/preview")
def preview_notification(payload: NotificationPreview) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit consent is required before notification delivery.")
    return {
        "capability_id": "SR03-27",
        "channels": payload.channels,
        "title": payload.title,
        "message": payload.message,
        "schedule": "not_scheduled",
        "delivery": "not_sent",
        "external_calls_enabled": False,
        "notice": "This is an editable preview only. No recipient address or phone number is collected and no notification is sent.",
    }


class FamilyEmergencyAlertPreview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    event: Literal["medical_emergency", "safety_concern", "urgent_assistance", "other"]
    message: str = Field(min_length=3, max_length=500)
    intended_contact_count: int = Field(ge=1, le=20)

    @field_validator("message")
    @classmethod
    def clean_message(cls, value: str) -> str:
        value = value.strip()
        if not value or any(ord(ch) < 32 for ch in value):
            raise ValueError("Alert message must be non-blank and contain no control characters.")
        return value


@router.post("/family-emergency/alert/preview")
def preview_family_emergency_alert(payload: FamilyEmergencyAlertPreview) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit consent is required.")
    return {
        "capability_id": "SR03-28",
        "event": payload.event,
        "message": payload.message,
        "intended_contact_count": payload.intended_contact_count,
        "dispatch": "not_started",
        "delivery": "not_confirmed",
        "external_calls_enabled": False,
        "notice": "Preview only. No contacts or location are collected, no emergency service is contacted and no alert is dispatched. In an immediate emergency, contact local emergency services directly.",
    }
