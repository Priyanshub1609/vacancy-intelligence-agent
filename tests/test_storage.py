
from src.schemas import VacancyAnalysis
from src.storage import save_analysis, load_analysis


def test_vacancy_can_be_saved_and_loaded(tmp_path):

    vacancy = VacancyAnalysis(
        job_title="Junior AI Engineer",
        experience_required="0-1 years",
        technical_skills=["Python", "Gemini API"],
        responsibilities=["Build AI applications"],
        ats_keywords=["Python", "Generative AI"],
        education_eligibility="Bachelor's degree",
        role_summary="Entry-level AI engineering role"
    )

    original_description = (
        "Junior AI Engineer with Python, Gemini API "
        "and Generative AI experience."
    )

    saved_path = save_analysis(
        vacancy,
        original_description,
        tmp_path
    )

    assert saved_path.exists()
    assert saved_path.suffix == ".json"

    loaded_data = load_analysis(saved_path)

    assert loaded_data["original_job_description"] == original_description
    assert loaded_data["analysis"].job_title == vacancy.job_title
    assert loaded_data["analysis"].model_dump() == vacancy.model_dump()
