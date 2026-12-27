from datetime import date
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_01", tags=["mod_01-leave-application"])

DraftLanguage = Literal["en", "bn", "bn-Latn", "hi", "hi-Latn"]

TEMPLATES = {
    "en": {
        "subject": "Subject: Request for leave",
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
        "subject": "বিষয়: ছুটির আবেদন",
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
        "subject": "Bishoy: Chutir abedon",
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
        "subject": "विषय: अवकाश हेतु आवेदन",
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
        "subject": "Vishay: Chhutti ke liye aavedan",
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
    reason: str = Field(min_length=3, max_length=1000)
    start_date: date
    end_date: date
    draft_language: DraftLanguage = "en"
    additional_details: str | None = Field(default=None, max_length=1000)

    @field_validator("applicant_name", "recipient_name", "institution_name", "reason")
    @classmethod
    def clean_required_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("This field must contain non-whitespace text.")
        if any(ord(character) < 32 or ord(character) == 127 for character in value):
            raise ValueError("Control characters are not allowed.")
        return cleaned

    @field_validator("additional_details")
    @classmethod
    def clean_optional_details(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if any(ord(character) < 32 or ord(character) == 127 for character in value):
            raise ValueError("Control characters are not allowed.")
        cleaned = value.strip()
        return cleaned or None

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on or after start_date")
        return self


@router.post("/draft")
def create_leave_application_draft(payload: LeaveApplicationRequest) -> dict[str, str | None]:
    template = TEMPLATES[payload.draft_language]
    date_range = (
        payload.start_date.isoformat()
        if payload.start_date == payload.end_date
        else f"{payload.start_date.isoformat()} to {payload.end_date.isoformat()}"
    )
    details = (
        f"\\n{template['details']}: {payload.additional_details}"
        if payload.additional_details
        else ""
    )
    draft = (
        f"To,\\n{payload.recipient_name}\\n{payload.institution_name}\\n\\n"
        f"{template['subject']}\\n\\n"
        f"{template['salutation']}\\n\\n"
        f"{template['opening'].format(name=payload.applicant_name, dates=date_range)} "
        f"{template['reason']}: {payload.reason}.{details}\\n\\n"
        f"{template['closing']}\\n\\n"
        f"{template['thanks']}\\n\\n{template['signature']}\\n"
        f"{payload.applicant_name}"
    )
    return {
        "module_code": "mod_01",
        "module_name": "Leave Application (School / Office)",
        "draft_language": payload.draft_language,
        "draft": draft,
        "persistence": "not_saved",
        "notice": template["notice"],
    }
