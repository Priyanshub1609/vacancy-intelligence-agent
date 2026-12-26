
import os
import json
import streamlit as st
from dotenv import load_dotenv

# --------------------------------------------------
# 1. APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Vacancy Intelligence Agent",
    page_icon="🔎",
    layout="wide",
)

# --------------------------------------------------
# 2. LOAD ENVIRONMENT VARIABLES AND CLOUD SECRETS
# --------------------------------------------------

load_dotenv()


def load_api_configuration():
    """Load Gemini credentials from environment or Streamlit secrets."""

    if not os.getenv("GEMINI_API_KEY"):
        try:
            os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
        except Exception:
            pass

    if not os.getenv("GEMINI_MODEL"):
        try:
            os.environ["GEMINI_MODEL"] = st.secrets["GEMINI_MODEL"]
        except Exception:
            pass


load_api_configuration()

# Import after loading environment configuration.
from main import (
    analyse_vacancy,
    validate_job_description,
    detect_prompt_injection,
)

from src.storage import save_analysis


# --------------------------------------------------
# 3. APPLICATION HEADER
# --------------------------------------------------

st.title("🔎 Vacancy Intelligence Agent")

st.markdown(
    """
    ### AI-powered Job Description Analyzer

    Analyze job descriptions using Google Gemini.

    Extract job requirements, technical skills, responsibilities,
    ATS keywords and education eligibility.
    """
)

st.divider()


# --------------------------------------------------
# 4. API CONFIGURATION CHECK
# --------------------------------------------------

if not os.getenv("GEMINI_API_KEY"):
    st.error(
        "Gemini API key not found. Configure GEMINI_API_KEY "
        "in your local .env file or Streamlit Cloud secrets."
    )
    st.stop()

if not os.getenv("GEMINI_MODEL"):
    st.error(
        "GEMINI_MODEL is missing. Configure it in your .env "
        "file or Streamlit Cloud secrets."
    )
    st.stop()


# --------------------------------------------------
# 5. JOB DESCRIPTION INPUT
# --------------------------------------------------

st.subheader("Enter Job Description")

job_description = st.text_area(
    label="Paste the complete job description below",
    height=300,
    placeholder=(
        "Example: Junior AI Engineer\n"
        "Required skills: Python, LangChain, Gemini API..."
    ),
)

st.caption(
    "Maximum supported description length: 20,000 characters."
)

analyse_button = st.button(
    "🚀 Analyse Vacancy",
    type="primary",
    use_container_width=True,
)


# --------------------------------------------------
# 6. VACANCY ANALYSIS
# --------------------------------------------------

if analyse_button:

    # Input validation
    is_valid, message = validate_job_description(job_description)

    if not is_valid:
        st.error(message)
        st.stop()

    # Basic suspicious-instruction detection
    if detect_prompt_injection(job_description):
        st.error(
            "Potentially suspicious instructions detected. "
            "The job description was not submitted to Gemini."
        )
        st.stop()

    # Call Gemini
    try:
        with st.spinner("Gemini is analysing the vacancy..."):
            result = analyse_vacancy(job_description)

        st.success("Vacancy analysis completed successfully!")

        # --------------------------------------------------
        # 7. DISPLAY RESULTS
        # --------------------------------------------------

        st.divider()
        st.header("📊 Vacancy Analysis Results")

        st.subheader("Job Title")
        st.write(result.job_title)

        st.subheader("Experience Required")
        st.write(result.experience_required)

        st.subheader("Technical Skills")
        for skill in result.technical_skills:
            st.write(f"• {skill}")

        st.subheader("Responsibilities")
        for responsibility in result.responsibilities:
            st.write(f"• {responsibility}")

        st.subheader("ATS Keywords")
        st.write(", ".join(result.ats_keywords))

        st.subheader("Education Eligibility")
        st.write(result.education_eligibility)

        st.subheader("Role Summary")
        st.write(result.role_summary)

        # --------------------------------------------------
        # 8. DOWNLOAD ANALYSIS
        # --------------------------------------------------

        analysis_data = {
            "original_job_description": job_description,
            "analysis": result.model_dump(),
        }

        json_data = json.dumps(
            analysis_data,
            indent=4,
            ensure_ascii=False,
        )

        st.download_button(
            label="⬇️ Download Complete Analysis (JSON)",
            data=json_data,
            file_name="vacancy_analysis.json",
            mime="application/json",
            use_container_width=True,
        )

        # --------------------------------------------------
        # 9. SAVE LOCAL COPY
        # --------------------------------------------------

        try:
            output_path = save_analysis(
                result,
                job_description,
            )

            st.caption(
                f"Local output saved: {output_path}"
            )

        except Exception:
            st.warning(
                "The analysis is available for download, "
                "but the local output file could not be saved."
            )

    except Exception:
        st.error(
            "Vacancy analysis failed. Check your Gemini API "
            "configuration, model availability and network connection."
        )

        st.info(
            "If the problem continues, inspect the application "
            "terminal logs for the technical error."
        )


# --------------------------------------------------
# 10. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Vacancy Intelligence Agent | Day 1 Project | "
    "Powered by Python, Pydantic, Streamlit and Google Gemini"
)
