
import pytest
from pydantic import ValidationError

from src.schemas import VacancyAnalysis


def test_valid_vacancy_analysis():
    vacancy = VacancyAnalysis(
        job_title="Junior AI Engineer",
        experience_required="0-1 years",
        technical_skills=["Python", "Gemini API", "LangChain"],
        responsibilities=["Build AI applications"],
        ats_keywords=["Python", "Generative AI"],
        education_eligibility="Bachelor's degree",
        role_summary="Entry-level AI engineering role"
    )

    assert vacancy.job_title == "Junior AI Engineer"
    assert "Python" in vacancy.technical_skills


def test_missing_required_field_is_rejected():
    with pytest.raises(ValidationError):
        VacancyAnalysis(
            job_title="Junior AI Engineer",
            experience_required="0-1 years",
            technical_skills=["Python"],
            responsibilities=["Build AI applications"],
            ats_keywords=["Python"],
            education_eligibility="Bachelor's degree"
        )


def test_model_can_export_json():
    vacancy = VacancyAnalysis(
        job_title="AI Engineer",
        experience_required="0-1 years",
        technical_skills=["Python"],
        responsibilities=["Develop AI applications"],
        ats_keywords=["AI", "Python"],
        education_eligibility="Not specified",
        role_summary="Entry-level AI role"
    )

    data = vacancy.model_dump()

    assert isinstance(data, dict)
    assert data["job_title"] == "AI Engineer"
