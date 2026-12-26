
import json
from pathlib import Path
from datetime import datetime

from src.schemas import VacancyAnalysis


def save_analysis(
    result: VacancyAnalysis,
    job_description: str,
    output_dir: Path = Path("outputs")
) -> Path:

    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    file_path = output_dir / f"vacancy_{timestamp}.json"

    data = {
        "original_job_description": job_description,
        "analysis": result.model_dump()
    }

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return file_path


def load_analysis(file_path: Path) -> dict:
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("Invalid vacancy storage format.")

    if not isinstance(data.get("original_job_description"), str):
        raise ValueError("Original job description is missing or invalid.")

    if not isinstance(data.get("analysis"), dict):
        raise ValueError("Vacancy analysis is missing or invalid.")

    data["analysis"] = VacancyAnalysis.model_validate(data["analysis"])

    return data
