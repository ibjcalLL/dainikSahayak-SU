from __future__ import annotations

import json
import re
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/shared", tags=["sr03-29-33-shared-engines"])

# These engines are deterministic, bounded helpers. They do not record audio,
# persist feedback/tickets, make consequential decisions, or upload user files.
WORKFLOW_TARGETS = {
    "leave": ("mod_01", "Leave Application"),
    "bank_kyc": ("mod_02", "Bank KYC Update"),
    "resume": ("mod_06", "Resume Builder"),
    "loan_emi": ("mod_10", "Loan EMI Calculator"),
    "school_transfer": ("mod_22", "School Transfer Request"),
    "fee_concession": ("mod_23", "Fee Concession Application"),
    "medical_leave": ("mod_24", "Medical Leave Application"),
    "employer_noc": ("mod_25", "Employer NOC"),
    "resignation": ("mod_26", "Resignation Letter"),
    "marriage_biodata": ("mod_27", "Marriage Biodata Formatter"),
    "payment_reminder": ("mod_28", "Payment Reminder"),
    "identity_helper": ("mod_29", "Identity Document Helper"),
}

def clean_text(value: str) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if not value or len(value) > 500 or any(
        unicodedata.category(ch) in {"Cc", "Cs"} or
        (unicodedata.category(ch) == "Cf" and ch not in {"\u200c", "\u200d"})
        for ch in value
    ):
        raise ValueError("Enter up to 500 characters without unsafe control characters.")
    return value

class VoiceCommandRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    command: str = Field(min_length=2, max_length=240)
    language: Literal["en", "bn", "bn-Latn", "hi", "hi-Latn"] = "en"

    @field_validator("command")
    @classmethod
    def validate_command(cls, value: str) -> str:
        return clean_text(value)

@router.post("/sr03/29/voice-command/resolve")
def resolve_voice_command(payload: VoiceCommandRequest) -> dict[str, object]:
    """Resolve text supplied by the user; microphone/audio capture is out of scope."""
    text = payload.command.casefold()
    aliases = {
        "leave": ("leave", "ছুটি", "chhuti", "chutti", "अवकाश"),
        "bank_kyc": ("bank", "kyc", "ব্যাংক", "बैंक"),
        "resume": ("resume", "বায়োডাটা", "biodata", "रिज्यूमे"),
        "loan_emi": ("emi", "loan", "ঋণ", "लोन"),
        "school_transfer": ("transfer certificate", "school transfer", "tc", "স্থানান্তর"),
        "fee_concession": ("fee concession", "ফি ছাড়", "शुल्क छूट"),
        "medical_leave": ("medical leave", "অসুস্থতার ছুটি", "बीमारी की छुट्टी"),
        "employer_noc": ("noc", "no objection", "অনাপত্তি"),
        "resignation": ("resign", "resignation", "পদত্যাগ", "इस्तीफा"),
        "marriage_biodata": ("marriage biodata", "বিবাহের বায়োডাটা", "विवाह बायोडाटा"),
        "payment_reminder": ("payment reminder", "পাওনা", "भुगतान याद"),
        "identity_helper": ("aadhaar", "aadhar", "pan card", "voter id", "ভোটার"),
    }
    matches = [key for key, terms in aliases.items() if any(term in text for term in terms)]
    if len(matches) != 1:
        return {"resolved": False, "reason": "ambiguous_or_unsupported", "candidates": [], "audio_recorded": False}
    key = matches[0]
    module_id, label = WORKFLOW_TARGETS[key]
    return {"resolved": True, "intent": key, "module_id": module_id, "label": label,
            "navigation_target": f"/services/{module_id}", "requires_user_confirmation": True,
            "audio_recorded": False, "workflow_executed": False}

class RecommendationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    goal: str = Field(min_length=2, max_length=240)
    available_modules: list[str] = Field(min_length=1, max_length=102)

    @field_validator("goal")
    @classmethod
    def validate_goal(cls, value: str) -> str:
        return clean_text(value)

    @field_validator("available_modules")
    @classmethod
    def validate_modules(cls, value: list[str]) -> list[str]:
        if len(set(value)) != len(value) or any(item not in WORKFLOW_TARGETS for item in value):
            raise ValueError("Use unique supported module keys only.")
        return value

@router.post("/sr03/30/recommendations")
def recommend_workflow(payload: RecommendationRequest) -> dict[str, object]:
    """Return transparent keyword matches, never eligibility or consequential advice."""
    goal = payload.goal.casefold()
    keywords = {
        "leave": ("leave", "छुट्टी", "ছুটি"),
        "bank_kyc": ("bank", "kyc", "বैंक"),
        "resume": ("resume", "job", "নিয়োগ"),
        "loan_emi": ("loan", "emi", "ঋণ"),
        "school_transfer": ("school", "transfer", "tc", "স্কুল"),
        "fee_concession": ("fee", "concession", "ফি"),
        "medical_leave": ("medical", "sick", "অসুস্থ"),
        "employer_noc": ("noc", "employer", "अनापत्ति"),
        "resignation": ("resign", "job exit", "পদত্যাগ"),
        "marriage_biodata": ("marriage", "biodata", "বিবাহ"),
        "payment_reminder": ("payment", "due", "পাওনা"),
        "identity_helper": ("aadhaar", "pan", "voter", "identity"),
    }
    scored = []
    for key in payload.available_modules:
        hits = [term for term in keywords[key] if term in goal]
        if hits:
            module_id, label = WORKFLOW_TARGETS[key]
            scored.append({"module_key": key, "module_id": module_id, "label": label,
                           "matched_terms": hits, "score": len(hits)})
    scored.sort(key=lambda item: (-item["score"], item["module_id"]))
    return {"recommendations": scored[:5], "method": "transparent_keyword_match",
            "decision_notice": "Suggestions are navigational only; no eligibility, legal, financial, health or approval decision is made."}

class FeedbackRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    module_id: str = Field(pattern=r"^mod_[0-9]{2,3}$")
    rating: int = Field(ge=1, le=5)
    category: Literal["usability", "accuracy", "accessibility", "language", "other"]
    comment: str | None = Field(default=None, max_length=500)

    @field_validator("comment")
    @classmethod
    def validate_comment(cls, value: str | None) -> str | None:
        return clean_text(value) if value is not None else None

@router.post("/sr03/31/feedback/validate")
def validate_feedback(payload: FeedbackRequest) -> dict[str, object]:
    return {"accepted_for_review": False, "validated": True, "module_id": payload.module_id,
            "rating": payload.rating, "category": payload.category,
            "comment_present": bool(payload.comment), "persistence": "not_saved",
            "delivery": "not_sent", "notice": "Feedback is validated in this request only; it is not stored or delivered."}

class SupportRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    topic: Literal["account", "service", "accessibility", "privacy", "security", "other"]
    description: str = Field(min_length=8, max_length=500)
    preferred_language: Literal["en", "bn", "bn-Latn", "hi", "hi-Latn"] = "en"
    contact_details: None = None

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str) -> str:
        return clean_text(value)

@router.post("/sr03/32/helpdesk/prepare")
def prepare_support_request(payload: SupportRequest) -> dict[str, object]:
    # Never collect contact details or imply that a ticket was created.
    safe_description = re.sub(r"(?i)\b(?:\d{12}|\d{10})\b", "[REDACTED_NUMBER]", payload.description)
    # Token scanning is linear and avoids a backtracking regex over user input.
    tokens = safe_description.split()
    redacted_tokens: list[str] = []
    redact_next = False
    for token in tokens:
        if redact_next:
            redacted_tokens.append("[REDACTED_SECRET]")
            redact_next = False
            continue
        marker, separator, inline_value = token.partition(":")
        if not separator:
            marker, separator, inline_value = token.partition("=")
        if marker.casefold() in {"otp", "pin", "password"}:
            redacted_tokens.append("[REDACTED_SECRET]")
            redact_next = not bool(separator and inline_value)
        else:
            redacted_tokens.append(token)
    if redact_next:
        redacted_tokens.append("[REDACTED_SECRET]")
    safe_description = " ".join(redacted_tokens)
    return {"request_prepared": True, "ticket_created": False, "contact_collected": False,
            "topic": payload.topic, "language": payload.preferred_language,
            "description_preview": safe_description, "persistence": "not_saved",
            "delivery": "not_sent", "notice": "Review locally. No support agent has received this request."}

class ImportExportRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    format: Literal["json"]
    records: list[dict[str, object]] = Field(max_length=100)
    include_sensitive: Literal[False] = False

    @field_validator("records")
    @classmethod
    def validate_records(cls, records: list[dict[str, object]]) -> list[dict[str, object]]:
        encoded = json.dumps(records, ensure_ascii=False, separators=(",", ":"))
        if len(encoded.encode("utf-8")) > 65536:
            raise ValueError("Import/export payload must not exceed 64 KiB.")
        forbidden = {"password", "otp", "pin", "aadhaar_number", "pan_number", "voter_id_number", "biometric"}
        for record in records:
            if any(str(key).casefold() in forbidden for key in record):
                raise ValueError("Sensitive identifiers and authentication secrets are not accepted.")
        return records

@router.post("/sr03/33/data/preview")
def preview_data_export(payload: ImportExportRequest) -> dict[str, object]:
    envelope = {"schema": "dainik-sahayak.user-data.v1", "format": "json", "records": payload.records}
    return {"validated": True, "record_count": len(payload.records), "export_preview": envelope,
            "persistence": "not_saved", "file_created": False, "import_applied": False,
            "notice": "Preview only. Nothing is saved, imported, uploaded or written to a file."}
