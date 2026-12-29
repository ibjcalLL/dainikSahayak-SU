import unicodedata

from fastapi import APIRouter
from pydantic import BaseModel, Field, field_validator

router = APIRouter(prefix="/api/v1/modules/mod_06", tags=["mod_06-resume-builder"])


def _clean_resume_text(value: str) -> str:
    cleaned = unicodedata.normalize("NFC", value).strip()
    if any(
        unicodedata.category(character) == "Cs"
        or (unicodedata.category(character) == "Cc" and character not in "\\n\\r\\t")
        or (unicodedata.category(character) == "Cf" and character not in {"\\u200c", "\\u200d"})
        for character in cleaned
    ):
        raise ValueError("Resume text contains unsupported control or invisible formatting characters")
    return cleaned


class ResumeDraftRequest(BaseModel):
    full_name: str = Field(min_length=1, max_length=120)
    contact_details: str = Field(min_length=1, max_length=240)
    professional_summary: str = Field(min_length=10, max_length=1200)
    skills: str = Field(min_length=2, max_length=1200)
    education: str = Field(min_length=2, max_length=1600)
    experience: str | None = Field(default=None, max_length=2400)

    @field_validator("full_name", "contact_details", "professional_summary", "skills", "education")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        cleaned = _clean_resume_text(value)
        if not cleaned:
            raise ValueError("This field must contain non-whitespace text")
        return cleaned

    @field_validator("experience")
    @classmethod
    def strip_optional_experience(cls, value: str | None) -> str | None:
        return _clean_resume_text(value) if value is not None else None


@router.post("/draft")
def create_resume_draft(payload: ResumeDraftRequest) -> dict[str, str]:
    sections = [
        payload.full_name,
        payload.contact_details,
        "",
        "PROFESSIONAL SUMMARY",
        payload.professional_summary,
        "",
        "KEY SKILLS",
        payload.skills,
        "",
        "EDUCATION",
        payload.education,
    ]
    if payload.experience:
        sections.extend(["", "WORK EXPERIENCE", payload.experience])
    return {
        "module_code": "mod_06",
        "module_name": "Job Biodata / Resume Builder",
        "language": "en",
        "editable_resume": "\n".join(sections),
        "persistence": "not_saved",
        "notice": (
            "Editable English text draft only. Review accuracy and remove unnecessary "
            "personal information before sharing. Details are not saved by this endpoint; "
            "no PDF file is generated and no job application is submitted."
        ),
    }
