from datetime import date
from urllib.parse import urlsplit
import unicodedata
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_42", tags=["mod_42-scheme-discovery"])


def _clean(value: str, limit: int) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if not value or len(value) > limit or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
        raise ValueError("Enter valid bounded text without control characters.")
    return value


class SchemeListingInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    scheme_name: str = Field(min_length=3, max_length=180)
    jurisdiction: str = Field(min_length=2, max_length=100)
    category: str = Field(min_length=2, max_length=80)
    official_source_url: str = Field(min_length=12, max_length=500)
    published_or_updated: date
    effective_until: date | None = None

    @field_validator("scheme_name", "jurisdiction", "category")
    @classmethod
    def clean_fields(cls, value):
        return _clean(value, 180)

    @field_validator("official_source_url")
    @classmethod
    def require_https_source(cls, value):
        parsed = urlsplit(value)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError("Scheme source must be a valid HTTPS URL without embedded credentials.")
        return value

    @field_validator("effective_until")
    @classmethod
    def date_not_before_epoch(cls, value):
        return value


class SchemeDiscoveryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str = Field(min_length=2, max_length=100)
    jurisdiction: str = Field(min_length=2, max_length=100)
    category: str | None = Field(default=None, max_length=80)
    listings: list[SchemeListingInput] = Field(min_length=1, max_length=100)

    @field_validator("query", "jurisdiction", "category")
    @classmethod
    def clean_filter(cls, value):
        return _clean(value, 100) if value is not None else None


@router.post("/search")
def search_scheme_listings(payload: SchemeDiscoveryRequest) -> dict:
    if any(item.effective_until and item.effective_until < item.published_or_updated for item in payload.listings):
        return {"error": "A listing expiry date cannot precede its publication/update date."}
    q = payload.query.casefold()
    jurisdiction = payload.jurisdiction.casefold()
    category = payload.category.casefold() if payload.category else None
    matches = []
    for item in payload.listings:
        if item.jurisdiction.casefold() != jurisdiction:
            continue
        if category and item.category.casefold() != category:
            continue
        if q not in item.scheme_name.casefold() and q not in item.category.casefold():
            continue
        matches.append({
            "scheme_name": item.scheme_name,
            "jurisdiction": item.jurisdiction,
            "category": item.category,
            "official_source_url": item.official_source_url,
            "published_or_updated": item.published_or_updated.isoformat(),
            "effective_until": item.effective_until.isoformat() if item.effective_until else None,
            "source_status": "user_supplied_unverified",
            "freshness_status": "not_independently_checked",
        })
    return {
        "module_code": "mod_42",
        "matches": matches,
        "match_count": len(matches),
        "eligibility_decision": "not_provided",
        "government_endorsement": False,
        "application_submitted": False,
        "notice": "Discovery filter only. Listings and URLs are user-supplied and unverified; check current criteria and deadlines on the official source. No eligibility or benefit decision is made.",
    }
