"""First operational API slices for SR-04 modules 43–56.

These endpoints validate and prepare user-controlled workflows. They deliberately do
not claim durable persistence, notification delivery, official submission, OCR,
speech recognition, crop diagnosis, or live weather data.
"""
from datetime import date
from typing import Literal
from urllib.parse import urlsplit
import re
import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, StrictInt, field_validator, model_validator

router = APIRouter(tags=["sr04-modules-43-56"])


def _clean(value: str, limit: int = 500) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if not value or len(value) > limit or any(
        unicodedata.category(c) in {"Cc", "Cs"}
        or (unicodedata.category(c) == "Cf" and ord(c) not in {0x200C, 0x200D})
        for c in value
    ):
        raise ValueError("Enter bounded text without control characters.")
    return value


def _https_url(value: str) -> str:
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Use a valid HTTPS source URL without embedded credentials.")
    return value


class DocumentExpiryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    document_type: str = Field(min_length=2, max_length=100)
    issuer: str | None = Field(default=None, max_length=120)
    owner_label: str = Field(min_length=1, max_length=100)
    masked_reference: str | None = Field(default=None, max_length=32)
    issue_date: date | None = None
    expiry_date: date
    reminder_offsets_days: list[StrictInt] = Field(default_factory=lambda: [30, 7, 1], max_length=6)

    @field_validator("document_type", "owner_label")
    @classmethod
    def clean_required(cls, value): return _clean(value, 120)

    @field_validator("issuer")
    @classmethod
    def clean_issuer(cls, value): return _clean(value, 120) if value else value

    @field_validator("masked_reference")
    @classmethod
    def masked_only(cls, value):
        if value and not re.fullmatch(r"(?:[*Xx•-]{2,}[0-9]{2,4}|[0-9]{2,4}[*Xx•-]{2,})", value.strip()):
            raise ValueError("Reference must be masked; do not submit a full identifier.")
        return value.strip() if value else value

    @model_validator(mode="after")
    def dates_and_offsets(self):
        if self.issue_date and self.expiry_date <= self.issue_date:
            raise ValueError("Expiry date must be after issue date.")
        if any(day < 0 or day > 365 for day in self.reminder_offsets_days):
            raise ValueError("Reminder offsets must be between 0 and 365 days.")
        if any(self.expiry_date.toordinal() - day < 1 for day in self.reminder_offsets_days):
            raise ValueError("Reminder date cannot precede the supported calendar range.")
        if len(set(self.reminder_offsets_days)) != len(self.reminder_offsets_days):
            raise ValueError("Reminder offsets must be unique.")
        return self


@router.post("/api/v1/modules/mod_43/prepare")
def prepare_document_expiry(payload: DocumentExpiryRequest) -> dict:
    return {
        "module_code": "mod_43", "document_type": payload.document_type,
        "issuer": payload.issuer, "owner_label": payload.owner_label,
        "masked_reference": payload.masked_reference,
        "issue_date": payload.issue_date.isoformat() if payload.issue_date else None,
        "expiry_date": payload.expiry_date.isoformat(),
        "reminder_dates": sorted((payload.expiry_date.fromordinal(payload.expiry_date.toordinal() - days)).isoformat()
                                 for days in payload.reminder_offsets_days),
        "reminder_status": "not_scheduled", "document_authenticity": "not_verified",
        "renewal_filed": False, "persisted": False,
        "notice": "Reminder plan prepared only. No document authentication, durable save, or notification delivery occurred."
    }


class GrievanceRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    department: str = Field(min_length=2, max_length=120)
    jurisdiction: str = Field(min_length=2, max_length=120)
    incident_date: date
    facts: str = Field(min_length=20, max_length=5000)
    desired_remedy: str = Field(min_length=5, max_length=1000)
    reference_masked: str | None = Field(default=None, max_length=40)
    evidence_checklist: list[str] = Field(default_factory=list, max_length=20)

    @field_validator("reference_masked")
    @classmethod
    def grievance_reference_must_be_masked(cls, value):
        if value and not re.fullmatch(r"(?:[*Xx•-]{2,}[0-9]{2,4}|[0-9]{2,4}[*Xx•-]{2,})", value.strip()):
            raise ValueError("Reference must be masked; do not submit a full identifier.")
        return value.strip() if value else value

    @field_validator("evidence_checklist")
    @classmethod
    def clean_evidence_checklist(cls, values):
        cleaned = [_clean(value, 200) for value in values]
        if len(set(cleaned)) != len(cleaned):
            raise ValueError("Evidence checklist entries must be unique.")
        return cleaned

    @field_validator("department", "jurisdiction", "facts", "desired_remedy")
    @classmethod
    def clean_text(cls, value): return _clean(value, 5000)


@router.post("/api/v1/modules/mod_44/prepare")
def prepare_grievance(payload: GrievanceRequest) -> dict:
    draft = (
        f"To: {payload.department} ({payload.jurisdiction})\n"
        f"Subject: Request for assistance regarding an incident dated {payload.incident_date.isoformat()}\n\n"
        f"Facts stated by the applicant:\n{payload.facts}\n\n"
        f"Requested remedy:\n{payload.desired_remedy}\n"
    )
    return {
        "module_code": "mod_44", "draft": draft,
        "reference_masked": payload.reference_masked,
        "evidence_checklist": payload.evidence_checklist,
        "facts_provenance": "user_supplied_unverified",
        "official_channel_verified": False, "complaint_submitted": False,
        "persisted": False,
        "notice": "Draft only. Review facts and identify the correct official channel independently; no complaint was submitted."
    }


class SeniorSupportRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    preferred_language: Literal["bn", "hi", "en", "other"] = "bn"
    accessibility_preferences: list[Literal["large_text", "high_contrast", "simple_steps", "screen_reader", "voice_guidance"]] = Field(default_factory=list, max_length=5)
    assistance_topics: list[Literal["digital_services", "transport", "community", "documents", "daily_tasks"]] = Field(min_length=1, max_length=5)
    trusted_contact_opt_in: bool = False
    trusted_contact_label: str | None = Field(default=None, max_length=100)
    trusted_contact_relationship: str | None = Field(default=None, max_length=60)

    @model_validator(mode="after")
    def contact_requires_consent(self):
        if len(set(self.accessibility_preferences)) != len(self.accessibility_preferences):
            raise ValueError("Accessibility preferences must be unique.")
        if len(set(self.assistance_topics)) != len(self.assistance_topics):
            raise ValueError("Assistance topics must be unique.")
        if self.trusted_contact_opt_in and (not self.trusted_contact_label or not self.trusted_contact_relationship):
            raise ValueError("A contact label and relationship are required after explicit opt-in.")
        if not self.trusted_contact_opt_in and (self.trusted_contact_label or self.trusted_contact_relationship):
            raise ValueError("Do not provide contact details without explicit opt-in.")
        return self


@router.post("/api/v1/modules/mod_45/plan")
def prepare_senior_support(payload: SeniorSupportRequest) -> dict:
    return {
        "module_code": "mod_45", "preferred_language": payload.preferred_language,
        "accessibility_preferences": payload.accessibility_preferences,
        "assistance_topics": payload.assistance_topics,
        "trusted_contact": ({"label": payload.trusted_contact_label,
                             "relationship": payload.trusted_contact_relationship,
                             "consent": "explicit_user_opt_in"} if payload.trusted_contact_opt_in else None),
        "autonomy": "user_controls_all_sharing_and_actions",
        "emergency_dispatch": False, "medical_or_financial_advice": False,
        "persisted": False,
        "notice": "Support plan only. No contact was notified, no service was booked, and no emergency dispatch occurred."
    }


class JobListing(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=2, max_length=160)
    employer: str = Field(min_length=2, max_length=160)
    location: str = Field(min_length=2, max_length=120)
    source_url: str = Field(min_length=12, max_length=500)
    published_date: date | None = None
    closing_date: date | None = None
    asks_for_fee: bool = Field(default=False, strict=True)

    @field_validator("title", "employer", "location")
    @classmethod
    def clean_fields(cls, value): return _clean(value, 160)

    @field_validator("source_url")
    @classmethod
    def secure_source(cls, value): return _https_url(value)

    @model_validator(mode="after")
    def valid_dates(self):
        if self.published_date and self.closing_date and self.closing_date < self.published_date:
            raise ValueError("Closing date cannot precede publication date.")
        return self


class JobSearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str = Field(min_length=2, max_length=100)
    location: str | None = Field(default=None, max_length=120)
    listings: list[JobListing] = Field(min_length=1, max_length=100)

    @field_validator("query", "location")
    @classmethod
    def clean_query(cls, value): return _clean(value, 120) if value else value


@router.post("/api/v1/modules/mod_46/filter")
def filter_job_listings(payload: JobSearchRequest) -> dict:
    q = payload.query.casefold()
    matches = [item for item in payload.listings
               if (q in item.title.casefold() or q in item.employer.casefold())
               and (not payload.location or payload.location.casefold() in item.location.casefold())]
    results = []
    for item in matches:
        results.append({
            **item.model_dump(mode="json"),
            "source_status": "user_supplied_unverified",
            "freshness_status": "not_independently_checked",
            "risk_flags": ["upfront_fee_requested"] if item.asks_for_fee else [],
            "recommendation": "avoid_and_report_fee_request" if item.asks_for_fee else "verify_employer_and_listing_before_contact"
        })
    return {"module_code": "mod_46", "results": results, "result_count": len(results),
            "application_submitted": False,
            "notice": "Filter of supplied listings only; no job feed is fetched and no employer is verified."}


class ExamMilestoneRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    exam_name: str = Field(min_length=2, max_length=160)
    board_or_institution: str = Field(min_length=2, max_length=160)
    application_deadline: date | None = None
    exam_date: date | None = None
    admit_card_expected: date | None = None
    source_url: str | None = Field(default=None, max_length=500)
    candidate_reference_masked: str | None = Field(default=None, max_length=40)

    @field_validator("exam_name", "board_or_institution")
    @classmethod
    def clean_exam(cls, value): return _clean(value, 160)

    @field_validator("source_url")
    @classmethod
    def secure_source(cls, value): return _https_url(value) if value else value

    @field_validator("candidate_reference_masked")
    @classmethod
    def candidate_reference_must_be_masked(cls, value):
        if value and not re.fullmatch(r"(?:[*Xx•-]{2,}[0-9]{2,4}|[0-9]{2,4}[*Xx•-]{2,})", value.strip()):
            raise ValueError("Candidate reference must be masked; do not submit a full identifier.")
        return value.strip() if value else value

    @model_validator(mode="after")
    def ordered_dates(self):
        dates = [d for d in (self.application_deadline, self.admit_card_expected, self.exam_date) if d]
        if dates != sorted(dates):
            raise ValueError("Provided milestones must be in chronological order.")
        return self


@router.post("/api/v1/modules/mod_47/prepare")
def prepare_exam_milestones(payload: ExamMilestoneRequest) -> dict:
    return {"module_code": "mod_47", **payload.model_dump(mode="json"),
            "source_status": "user_supplied_unverified" if payload.source_url else "not_provided",
            "reminder_status": "not_scheduled", "admit_card_issued": "not_verified",
            "exam_authority_contacted": False, "persisted": False,
            "notice": "Milestone plan only. Dates and admit-card status are not independently verified."}


class StudyTask(BaseModel):
    model_config = ConfigDict(extra="forbid")
    subject: str = Field(min_length=2, max_length=100)
    topic: str = Field(min_length=2, max_length=160)
    minutes: int = Field(ge=5, le=240)
    due_date: date | None = None

    @field_validator("subject", "topic")
    @classmethod
    def clean_task(cls, value): return _clean(value, 160)


class StudyPlanRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    grade_level: str = Field(min_length=1, max_length=40)
    syllabus_source: str | None = Field(default=None, max_length=500)
    daily_available_minutes: int = Field(ge=5, le=720)
    tasks: list[StudyTask] = Field(min_length=1, max_length=30)

    @field_validator("grade_level")
    @classmethod
    def clean_grade(cls, value): return _clean(value, 40)

    @field_validator("syllabus_source")
    @classmethod
    def secure_syllabus(cls, value): return _https_url(value) if value else value


@router.post("/api/v1/modules/mod_48/plan")
def create_study_plan(payload: StudyPlanRequest) -> dict:
    total = sum(task.minutes for task in payload.tasks)
    return {"module_code": "mod_48", "grade_level": payload.grade_level,
            "daily_available_minutes": payload.daily_available_minutes,
            "tasks": [task.model_dump(mode="json") for task in payload.tasks],
            "total_planned_minutes": total,
            "fits_daily_budget": total <= payload.daily_available_minutes,
            "syllabus_status": "user_supplied_unverified" if payload.syllabus_source else "not_provided",
            "assessment_or_marks_guaranteed": False, "persisted": False,
            "notice": "Study plan only. Content is not a verified syllabus and no academic outcome is guaranteed."}


class ApplicationChecklistRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    application_name: str = Field(min_length=2, max_length=160)
    issuing_authority: str = Field(min_length=2, max_length=160)
    jurisdiction: str = Field(min_length=2, max_length=120)
    requirements: list[str] = Field(min_length=1, max_length=40)
    source_url: str | None = Field(default=None, max_length=500)

    @field_validator("application_name", "issuing_authority", "jurisdiction")
    @classmethod
    def clean_app(cls, value): return _clean(value, 160)

    @field_validator("requirements")
    @classmethod
    def clean_requirements(cls, values): return [_clean(v, 200) for v in values]

    @field_validator("source_url")
    @classmethod
    def secure_source(cls, value): return _https_url(value) if value else value


@router.post("/api/v1/modules/mod_49/checklist")
def prepare_application_checklist(payload: ApplicationChecklistRequest) -> dict:
    return {"module_code": "mod_49", "application_name": payload.application_name,
            "issuing_authority": payload.issuing_authority, "jurisdiction": payload.jurisdiction,
            "checklist": [{"requirement": item, "user_marked_complete": False} for item in payload.requirements],
            "source_status": "user_supplied_unverified" if payload.source_url else "not_provided",
            "application_submitted": False, "eligibility_decision": "not_provided", "persisted": False,
            "notice": "Checklist only. Confirm current requirements with the issuing authority before applying."}


class LetterDraftRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    letter_type: str = Field(min_length=2, max_length=100)
    recipient: str = Field(min_length=2, max_length=160)
    language: Literal["bn", "hi", "en"] = "en"
    user_facts: str = Field(min_length=10, max_length=4000)
    requested_action: str = Field(min_length=5, max_length=800)

    @field_validator("letter_type", "recipient", "user_facts", "requested_action")
    @classmethod
    def clean_letter(cls, value): return _clean(value, 4000)


@router.post("/api/v1/modules/mod_50/draft")
def prepare_letter_draft(payload: LetterDraftRequest) -> dict:
    draft = (f"To,\n{payload.recipient}\n\nSubject: {payload.letter_type}\n\n"
             f"Respected Sir/Madam,\n\n{payload.user_facts}\n\n"
             f"I kindly request: {payload.requested_action}\n\nYours faithfully,\n[Your name]")
    return {"module_code": "mod_50", "language": payload.language, "draft": draft,
            "translation_performed": False, "facts_provenance": "user_supplied",
            "persisted": False,
            "notice": "Letter formatting only. No translation engine is invoked; verify language and facts before use."}


class OcrTextRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    extracted_text: str = Field(min_length=1, max_length=12000)
    source_label: str = Field(min_length=1, max_length=100)
    language_hint: str | None = Field(default=None, max_length=40)

    @field_validator("extracted_text", "source_label")
    @classmethod
    def clean_ocr(cls, value): return _clean(value, 12000)


@router.post("/api/v1/modules/mod_51/review-extraction")
def review_ocr_extraction(payload: OcrTextRequest) -> dict:
    return {"module_code": "mod_51", "text": payload.extracted_text,
            "source_label": payload.source_label, "language_hint": payload.language_hint,
            "extraction_provenance": "client_or_user_supplied_unverified",
            "ocr_engine_invoked": False, "confidence_score": None,
            "review_required": True, "persisted": False,
            "notice": "Text review only. This endpoint does not read image/PDF files or perform OCR."}


class DictationTextRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    transcript: str = Field(min_length=1, max_length=12000)
    language: Literal["bn", "hi", "en", "other"]
    source: Literal["device_speech_recognition", "user_typed"] = "device_speech_recognition"

    @field_validator("transcript")
    @classmethod
    def clean_transcript(cls, value): return _clean(value, 12000)


@router.post("/api/v1/modules/mod_52/review-transcript")
def review_dictation(payload: DictationTextRequest) -> dict:
    return {"module_code": "mod_52", "transcript": payload.transcript,
            "language": payload.language, "source": payload.source,
            "speech_recognition_invoked": False, "review_required": True,
            "persisted": False,
            "notice": "Transcript review only. Audio capture and speech recognition are performed by no server-side component here."}


class DigitalSafetyRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    topic: Literal["phishing", "account_takeover", "payment_scam", "malware", "harassment", "privacy", "other"]
    description: str = Field(min_length=5, max_length=2000)
    clicked_link_or_shared_otp: bool = False
    financial_loss_reported: bool = False

    @field_validator("description")
    @classmethod
    def clean_description(cls, value): return _clean(value, 2000)


@router.post("/api/v1/modules/mod_53/assess")
def assess_digital_safety(payload: DigitalSafetyRequest) -> dict:
    steps = {
        "phishing": ["Do not open further links or attachments.", "Reach the organisation using its independently verified official contact."],
        "account_takeover": ["From a trusted device, change the account password.", "Revoke unknown sessions and enable multifactor authentication."],
        "payment_scam": ["Contact your bank/payment provider immediately using its official channel.", "Preserve transaction references and report through official cybercrime channels."],
        "malware": ["Disconnect the affected device from sensitive accounts.", "Use a trusted security tool or qualified support; avoid unknown cleanup apps."],
        "harassment": ["Preserve evidence safely.", "Use platform blocking/reporting and seek trusted local support if threatened."],
        "privacy": ["Stop sharing additional personal information.", "Review app permissions and account sessions."],
        "other": ["Pause the interaction and do not share passwords, OTPs or payment credentials.", "Verify claims through an independently located official channel."]
    }[payload.topic]
    urgent = payload.clicked_link_or_shared_otp or payload.financial_loss_reported
    return {"module_code": "mod_53", "risk_signal": "urgent_account_or_financial_exposure" if urgent else "caution",
            "recommended_steps": steps, "description_provenance": "user_reported",
            "device_scanned": False, "account_secured": False, "report_submitted": False,
            "notice": "Rule-based guidance only; no device scan, account access or official report was performed."}


class TroubleshootingRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: Literal["wifi", "mobile_data", "calls", "battery", "storage", "app", "other"]
    symptom: str = Field(min_length=5, max_length=1000)
    steps_already_tried: list[str] = Field(default_factory=list, max_length=20)

    @field_validator("symptom")
    @classmethod
    def clean_symptom(cls, value): return _clean(value, 1000)


@router.post("/api/v1/modules/mod_54/guide")
def troubleshoot_device(payload: TroubleshootingRequest) -> dict:
    steps = {
        "wifi": ["Check router power and indicator lights.", "Toggle Wi-Fi off/on and reconnect to the intended network.", "Test another trusted device before changing router settings."],
        "mobile_data": ["Check airplane mode and mobile-data setting.", "Confirm signal and data allowance with your carrier's official app.", "Restart the device; do not change APN values unless the carrier instructs you."],
        "calls": ["Check signal, SIM status and call restrictions.", "Try a known safe number and note the exact error.", "Contact the carrier through its official support channel."],
        "battery": ["Review battery usage by app.", "Check for heat, swelling or physical damage; stop using a swollen battery.", "Use the manufacturer-approved charger."],
        "storage": ["Review storage categories and back up important files.", "Remove only files you recognise and no longer need.", "Avoid unknown cleaner apps."],
        "app": ["Update the app from its official store.", "Force close and reopen; record the error text.", "Reinstall only after confirming account access and backup."],
        "other": ["Record the exact symptom and when it began.", "Try a reversible restart if safe.", "Escalate to the device maker or carrier."]
    }[payload.category]
    return {"module_code": "mod_54", "category": payload.category,
            "recommended_steps": steps, "steps_already_tried": payload.steps_already_tried,
            "remote_control_used": False, "settings_changed": False,
            "notice": "Guided checks only. No device inspection, remote control or settings change occurred."}


class CropObservationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    crop: str = Field(min_length=2, max_length=100)
    growth_stage: str = Field(min_length=2, max_length=100)
    coarse_location: str = Field(min_length=2, max_length=120)
    observed_date: date
    symptoms: str = Field(min_length=10, max_length=2000)
    image_consent: bool = False

    @field_validator("crop", "growth_stage", "coarse_location", "symptoms")
    @classmethod
    def clean_crop(cls, value): return _clean(value, 2000)


@router.post("/api/v1/modules/mod_55/observe")
def record_crop_observation(payload: CropObservationRequest) -> dict:
    return {"module_code": "mod_55", "crop": payload.crop,
            "growth_stage": payload.growth_stage, "coarse_location": payload.coarse_location,
            "observed_date": payload.observed_date.isoformat(), "symptoms": payload.symptoms,
            "image_upload_consent_recorded": payload.image_consent,
            "candidate_diagnoses": [], "diagnostic_model_invoked": False,
            "treatment_recommendation": None, "expert_referral_required": True,
            "persisted": False,
            "notice": "Observation capture only. No diagnosis or pesticide advice is generated; consult a qualified local agricultural expert."}


class WeatherPreferenceRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    location_label: str = Field(min_length=2, max_length=120)
    forecast_horizon_days: int = Field(ge=1, le=10)
    rainfall_threshold_mm: float = Field(gt=0, le=500)
    severe_alerts_enabled: bool = True
    approximate_location_only: bool = True

    @field_validator("location_label")
    @classmethod
    def clean_location(cls, value): return _clean(value, 120)


@router.post("/api/v1/modules/mod_56/prepare-alert")
def prepare_weather_alert(payload: WeatherPreferenceRequest) -> dict:
    return {"module_code": "mod_56", "location_label": payload.location_label,
            "forecast_horizon_days": payload.forecast_horizon_days,
            "rainfall_threshold_mm": payload.rainfall_threshold_mm,
            "severe_alerts_enabled": payload.severe_alerts_enabled,
            "location_precision": "approximate" if payload.approximate_location_only else "user_label_only",
            "weather_source": None, "forecast": None, "data_status": "unavailable_no_provider",
            "notification_status": "not_scheduled", "official_warning_verified": False,
            "persisted": False,
            "notice": "Preference preview only. No live forecast, severe-weather warning or notification is available from this endpoint."}
