from datetime import date
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictBool, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_27", tags=["mod_27-marriage-biodata"])


class MarriageBiodataRequest(BaseModel):
    """Minimal, adult-confirmed, user-reported biodata fields; no sensitive-trait scoring."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    adult_confirmed: StrictBool
    full_name: str = Field(min_length=2, max_length=120)
    preferred_language: str = Field(default="English", min_length=2, max_length=40)
    education_summary: str | None = Field(default=None, max_length=500)
    work_summary: str | None = Field(default=None, max_length=500)
    interests: str | None = Field(default=None, max_length=400)
    family_details: str | None = Field(default=None, max_length=400)
    contact_details: str | None = Field(default=None, max_length=160)

    @field_validator(
        "full_name", "preferred_language", "education_summary", "work_summary",
        "interests", "family_details", "contact_details"
    )
    @classmethod
    def validate_text(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = unicodedata.normalize("NFC", value).strip()
        if not value or any(
            unicodedata.category(ch) in {"Cc", "Cs"}
            or (
                unicodedata.category(ch) == "Cf"
                and ch not in {"\u200c", "\u200d"}
            )
            for ch in value
        ):
            raise ValueError("Enter non-blank text without unsafe control characters.")
        return value

    @model_validator(mode="after")
    def require_adult_confirmation(self):
        if self.adult_confirmed is not True:
            raise ValueError("This profile formatter is available only for adults aged 18 or older.")
        return self


@router.post("/draft")
def create_marriage_biodata_draft(payload: MarriageBiodataRequest) -> dict[str, object]:
    """Format only user-supplied statements; omit optional fields the user leaves blank."""
    paragraphs = [
        "PERSONAL BIODATA — PRIVATE DRAFT",
        "",
        f"Name: {payload.full_name}",
        f"Preferred language: {payload.preferred_language}",
    ]
    for label, value in (
        ("Education", payload.education_summary),
        ("Work", payload.work_summary),
        ("Interests", payload.interests),
        ("Family details (optional)", payload.family_details),
        ("Contact (optional)", payload.contact_details),
    ):
        if value:
            paragraphs.extend(["", f"{label}: {value}"])
    paragraphs.extend([
        "",
        "All details above are statements supplied by the profile owner; none have been independently verified.",
        "Review and remove any information you do not wish to include before exporting or sharing.",
        "This formatter does not assess compatibility, rank people, perform sensitive-trait inference, "
        "infer caste, religion, health or other sensitive traits, or contact/share with anyone.",
    ])
    return {
        "module_code": "mod_27",
        "module_name": "Traditional Marriage Biodata Formatter",
        "generated_on": date.today().isoformat(),
        "draft": "\n".join(paragraphs),
        "data_provenance": "user_reported_unverified",
        "included_sections": [label for label, value in (("education", payload.education_summary), ("work", payload.work_summary), ("interests", payload.interests), ("family_details", payload.family_details), ("contact_details", payload.contact_details)) if value],
        "optional_section_count": str(sum(bool(value) for value in (payload.education_summary, payload.work_summary, payload.interests, payload.family_details, payload.contact_details))),
        "persistence": "not_saved",
        "export": "not_available",
        "sharing": "not_performed",
        "notice": (
            "Private preparation-only draft for an adult who confirmed being at least 18. "
            "No data is saved by this endpoint. Photo upload, public sharing, matchmaking, "
            "compatibility scoring and sensitive-trait inference are not supported."
        ),
    }
