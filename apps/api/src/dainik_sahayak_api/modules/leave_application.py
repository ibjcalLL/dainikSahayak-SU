from datetime import date
import unicodedata
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, ValidationInfo, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_01", tags=["mod_01-leave-application"])


BIDI_FORMAT_CONTROLS = frozenset(
    {
        0x061C,  # Arabic Letter Mark
        0x200E,  # Left-to-Right Mark
        0x200F,  # Right-to-Left Mark
        0x202A,  # Left-to-Right Embedding
        0x202B,  # Right-to-Left Embedding
        0x202C,  # Pop Directional Formatting
        0x202D,  # Left-to-Right Override
        0x202E,  # Right-to-Left Override
        0x2066,  # Left-to-Right Isolate
        0x2067,  # Right-to-Left Isolate
        0x2068,  # First Strong Isolate
        0x2069,  # Pop Directional Isolate
    }
)


def contains_unsafe_layout_control(value: str) -> bool:
    return any(
        unicodedata.category(character) in {"Cc", "Zl", "Zp"}
        or ord(character) in BIDI_FORMAT_CONTROLS
        for character in value
    )

DraftLanguage = Literal["en", "bn", "bn-Latn", "hi", "hi-Latn"]
LeaveContext = Literal["school", "office"]
LeaveReasonCategory = Literal["personal", "family", "health", "academic", "other"]

CONTEXT_LABELS = {
    "en": {"school": "School", "office": "Office"},
    "bn": {"school": "বিদ্যালয়", "office": "অফিস"},
    "bn-Latn": {"school": "Bidyaloy", "office": "Office"},
    "hi": {"school": "विद्यालय", "office": "कार्यालय"},
    "hi-Latn": {"school": "Vidyalaya", "office": "Karyalaya"},
}

REASON_LABELS = {
    "en": {"personal": "Personal reasons", "family": "Family reasons", "health": "Health-related reasons", "academic": "Academic reasons", "other": "Other reasons"},
    "bn": {"personal": "ব্যক্তিগত কারণ", "family": "পারিবারিক কারণ", "health": "স্বাস্থ্যজনিত কারণ", "academic": "শিক্ষাগত কারণ", "other": "অন্যান্য কারণ"},
    "bn-Latn": {"personal": "Byaktigoto karon", "family": "Paribarik karon", "health": "Shasthyojonito karon", "academic": "Shikkhagat karon", "other": "Onnanno karon"},
    "hi": {"personal": "व्यक्तिगत कारण", "family": "पारिवारिक कारण", "health": "स्वास्थ्य संबंधी कारण", "academic": "शैक्षणिक कारण", "other": "अन्य कारण"},
    "hi-Latn": {"personal": "Vyaktigat karan", "family": "Parivarik karan", "health": "Swasthya sambandhi karan", "academic": "Shaikshanik karan", "other": "Anya karan"},
}

TEMPLATES = {
    "en": {
        "subject": "Subject: {context} leave request",
        "salutation": "Respected Sir/Madam,",
        "opening": "I am {name}. I respectfully request leave for {dates}.",
        "reason": "Reason",
        "details": "Additional details",
        "closing": "Kindly consider my request and grant me leave for the period stated above.",
        "thanks": "Thank you.",
        "signature": "Yours faithfully,",
        "notice": "Editable draft only. Review all details before using it.",
    },
    "bn": {
        "subject": "বিষয়: {context}-এর ছুটির আবেদন",
        "salutation": "শ্রদ্ধেয় মহাশয়/মহাশয়া,",
        "opening": "আমি {name}। {dates} তারিখে ছুটির জন্য বিনীতভাবে আবেদন করছি।",
        "reason": "কারণ",
        "details": "অতিরিক্ত বিবরণ",
        "closing": "অনুগ্রহ করে আমার আবেদন বিবেচনা করে উল্লিখিত সময়ের জন্য ছুটি মঞ্জুর করবেন।",
        "thanks": "ধন্যবাদান্তে।",
        "signature": "বিনীত,",
        "notice": "এটি সম্পাদনাযোগ্য খসড়া মাত্র। ব্যবহারের আগে সব তথ্য যাচাই করুন।",
    },
    "bn-Latn": {
        "subject": "Bishoy: {context}-er chutir abedon",
        "salutation": "Shraddheyo Mohashoy/Mohashoya,",
        "opening": "Ami {name}. {dates} tarikh-e chutir jonno binito bhabe abedon korchi.",
        "reason": "Karon",
        "details": "Otirikto biboron",
        "closing": "Onugroho kore amar abedon bibechona kore ullekhito shomoyer jonno chhuti monjur korben.",
        "thanks": "Dhonnobadante.",
        "signature": "Binito,",
        "notice": "Eti shompadon-joggo khoshra matro. Byaboharer age shob tottho jachai korun.",
    },
    "hi": {
        "subject": "विषय: {context} हेतु अवकाश आवेदन",
        "salutation": "आदरणीय महोदय/महोदया,",
        "opening": "मैं {name} हूँ। मैं {dates} के लिए विनम्रतापूर्वक अवकाश का अनुरोध करता/करती हूँ।",
        "reason": "कारण",
        "details": "अतिरिक्त विवरण",
        "closing": "कृपया मेरे अनुरोध पर विचार करके बताई गई अवधि के लिए अवकाश प्रदान करें।",
        "thanks": "धन्यवाद।",
        "signature": "सादर,",
        "notice": "यह केवल संपादन योग्य मसौदा है। उपयोग से पहले सभी विवरण जाँच लें।",
    },
    "hi-Latn": {
        "subject": "Vishay: {context} ke liye chhutti ka aavedan",
        "salutation": "Aadarniya Mahoday/Mahodaya,",
        "opening": "Main {name} hoon. Main {dates} ke liye vinamrata se chhutti ka anurodh karta/karti hoon.",
        "reason": "Karan",
        "details": "Atirikt jaankari",
        "closing": "Kripya mere anurodh par vichar karke batai gayi avadhi ke liye chhutti pradan karein.",
        "thanks": "Dhanyavaad.",
        "signature": "Sadar,",
        "notice": "Yeh sirf edit kiya ja sakne wala draft hai. Istemaal se pehle sabhi vivaran jaanch lein.",
    },
}


class LeaveApplicationRequest(BaseModel):
    applicant_name: str = Field(min_length=1, max_length=120)
    recipient_name: str = Field(min_length=1, max_length=120)
    institution_name: str = Field(min_length=1, max_length=180)
    context: LeaveContext
    reason_category: LeaveReasonCategory
    reason: str | None = Field(default=None, max_length=1000)
    start_date: date
    end_date: date
    draft_language: DraftLanguage = "en"
    additional_details: str | None = Field(default=None, max_length=1000)

    @field_validator("applicant_name", "recipient_name", "institution_name")
    @classmethod
    def clean_required_text(cls, value: str) -> str:
        cleaned = unicodedata.normalize("NFC", value.strip())
        if not cleaned:
            raise ValueError("This field must contain non-whitespace text.")
        if contains_unsafe_layout_control(value):
            raise ValueError("Control characters are not allowed.")
        return cleaned

    @field_validator("reason", "additional_details")
    @classmethod
    def clean_optional_details(cls, value: str | None, info: ValidationInfo) -> str | None:
        if value is None:
            return None
        if contains_unsafe_layout_control(value):
            raise ValueError("Control characters are not allowed.")
        cleaned = unicodedata.normalize("NFC", value.strip())
        if info.field_name == "reason" and cleaned and len(cleaned) < 3:
            raise ValueError("Reason explanation must contain at least 3 characters.")
        return cleaned or None

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on or after start_date")
        return self


@router.post("/draft")
def create_leave_application_draft(payload: LeaveApplicationRequest) -> dict[str, str | int | None]:
    template = TEMPLATES[payload.draft_language]
    date_range = (
        payload.start_date.isoformat()
        if payload.start_date == payload.end_date
        else f"{payload.start_date.isoformat()} to {payload.end_date.isoformat()}"
    )
    details = (
        f"\n{template['details']}: {payload.additional_details}"
        if payload.additional_details
        else ""
    )
    draft = (
        f"To,\n{payload.recipient_name}\n{payload.institution_name}\n\n"
        f"{template['subject'].format(context=CONTEXT_LABELS[payload.draft_language][payload.context])}\n\n"
        f"{template['salutation']}\n\n"
        f"{template['opening'].format(name=payload.applicant_name, dates=date_range)} "
        f"{template['reason']}: {REASON_LABELS[payload.draft_language][payload.reason_category]}. "
        f"{(payload.reason + chr(46)) if payload.reason else ''}{details}\n\n"
        f"{template['closing']}\n\n"
        f"{template['thanks']}\n\n{template['signature']}\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_01",
        "module_name": "Leave Application (School / Office)",
        "draft_language": payload.draft_language,
        "context": payload.context,
        "reason_category": payload.reason_category,
        "inclusive_days": (payload.end_date - payload.start_date).days + 1,
        "date_counting": "inclusive",
        "draft": draft,
        "persistence": "not_saved",
        "notice": template["notice"],
    }
