
from pydantic import BaseModel, Field


class VacancyAnalysis(BaseModel):
    job_title: str = Field(description="Title of the job")
    experience_required: str = Field(
        description="Required experience"
    )
    technical_skills: list[str] = Field(
        description="Technical skills required"
    )
    responsibilities: list[str] = Field(
        description="Main job responsibilities"
    )
    ats_keywords: list[str] = Field(
        description="Important ATS keywords"
    )
    education_eligibility: str = Field(
        description="Education and eligibility requirements"
    )
    role_summary: str = Field(
        description="Short summary of the role"
    )
