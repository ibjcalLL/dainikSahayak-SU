"""Consent-gated, preview-only mapping for non-sensitive form fields."""
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/platform/form-autofill", tags=["sr03-21-form-autofill"])

ProfileKey = Literal["full_name", "preferred_name", "email", "phone", "address_line", "city", "district", "state", "postal_code"]

class AutofillFieldMapping(BaseModel):
    model_config = ConfigDict(extra="forbid")
    target_field: str = Field(min_length=1, max_length=80, pattern=r"^[a-zA-Z][a-zA-Z0-9_.-]*$")
    profile_key: ProfileKey

class FormAutofillPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    consent_confirmed: bool
    profile: dict[str, str] = Field(max_length=9)
    mappings: list[AutofillFieldMapping] = Field(min_length=1, max_length=40)

    @field_validator("profile")
    @classmethod
    def restrict_profile_keys(cls, value: dict[str, str]) -> dict[str, str]:
        allowed = set(ProfileKey.__args__)
        if set(value) - allowed:
            raise ValueError("Profile contains unsupported or sensitive fields.")
        for key, item in value.items():
            if not item.strip() or len(item) > 240 or any(ord(ch) < 32 for ch in item):
                raise ValueError(f"Invalid profile value for {key}.")
        return value

    @field_validator("mappings")
    @classmethod
    def require_unique_target_fields(cls, value: list[AutofillFieldMapping]) -> list[AutofillFieldMapping]:
        targets = [item.target_field.casefold() for item in value]
        if len(targets) != len(set(targets)):
            raise ValueError("Target form fields must be unique.")
        return value

@router.post("/preview")
def preview_form_autofill(payload: FormAutofillPreviewRequest) -> dict[str, object]:
    if not payload.consent_confirmed:
        raise HTTPException(status_code=403, detail="Explicit user consent is required for autofill preview.")
    preview = []
    for mapping in payload.mappings:
        if mapping.profile_key in payload.profile:
            preview.append({
                "target_field": mapping.target_field,
                "value": payload.profile[mapping.profile_key],
                "source": "user_provided_profile",
                "requires_user_confirmation": True,
            })
    return {
        "capability_id": "SR03-21",
        "preview": preview,
        "matched_fields": len(preview),
        "persistence": "not_saved",
        "submission": "not_submitted",
        "sensitive_fields": "excluded",
        "notice": "Review and edit every value before use. No form is submitted or saved.",
    }
