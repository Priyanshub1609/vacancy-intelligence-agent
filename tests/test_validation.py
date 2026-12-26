
from main import validate_job_description


def test_empty_description_is_rejected():
    valid, message = validate_job_description("")

    assert valid is False
    assert message == "No job description provided."


def test_short_description_is_rejected():
    valid, message = validate_job_description("Python developer")

    assert valid is False
    assert message == "Job description is too short."


def test_valid_description_is_accepted():
    description = (
        "Junior AI Engineer with Python, LLM APIs, "
        "LangChain and automation experience."
    )

    valid, message = validate_job_description(description)

    assert valid is True
    assert message == "Input validation successful."


def test_oversized_description_is_rejected():
    description = "A" * 20001

    valid, message = validate_job_description(description)

    assert valid is False
    assert message == (
        "Job description exceeds the 20,000 character limit."
    )
