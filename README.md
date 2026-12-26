
# Vacancy Intelligence Agent

An AI-powered recruitment intelligence application built with Python,
Google Gemini API and Pydantic.

The application analyses job descriptions, extracts important recruitment
information, generates structured vacancy reports and saves the results
as JSON files.

## Features

- Gemini-powered job description analysis
- Automatic job title extraction
- Experience requirement identification
- Technical skills extraction
- Key responsibility identification
- ATS keyword extraction
- Education and eligibility analysis
- Structured output using Pydantic
- JSON-based vacancy storage
- Original job description preservation
- Input validation and length limits
- Basic prompt-injection phrase detection
- Automated tests using pytest

## Technology Stack

- Python 3.14
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- python-dotenv
- Pytest

## Project Structure

day01-vacancy-intelligence-agent/
|
|-- data/
|   |-- sample/
|
|-- docs/
|
|-- logs/
|
|-- outputs/
|
|-- src/
|   |-- schemas.py
|   |-- storage.py
|
|-- tests/
|   |-- test_schemas.py
|   |-- test_storage.py
|   |-- test_validation.py
|   |-- test_security.py
|   |-- test_reliability.py
|
|-- main.py
|-- check_config.py
|-- list_models.py
|-- .env.example
|-- .gitignore
|-- README.md

## Installation

### 1. Clone or open the project

Open the project directory in your terminal.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

For Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

### 4. Install dependencies

```bash
python -m pip install google-genai python-dotenv pydantic pytest streamlit
```

## Environment Configuration

Create a `.env` file in the project root.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get your Gemini API key from Google AI Studio:

https://aistudio.google.com/

Never publish or share your actual API key.

## Run the Application

```bash
python main.py
```

Paste a job description into the terminal.

Type `END` on a new line to submit it.

The application will analyse the vacancy and save the result
inside the outputs directory.

## Run Automated Tests

```bash
python -m pytest tests/ -v
```

## Output

The application generates JSON files containing:

- Original job description
- Job title
- Experience requirements
- Technical skills
- Responsibilities
- ATS keywords
- Education and eligibility
- Role summary

Generated vacancy files are stored in:

```text
outputs/
```

## Security

Current security measures:

- API key stored in environment variables
- Environment file excluded from Git
- Input length validation
- Basic suspicious-phrase detection
- Structured output validation using Pydantic
- Error handling for application failures

Security limitations:

The phrase-based prompt-injection detector is a basic heuristic.
It does not provide comprehensive protection against prompt injection.

Further security work is required before production deployment.

## Current Project Status

Status: Working local prototype

- Gemini integration: Implemented
- Vacancy analysis: Implemented
- Structured output: Implemented
- JSON storage: Implemented
- Input validation: Implemented
- Basic injection detection: Implemented
- Automated tests: 14 passed in the current test suite

## Future Improvements

- Claude API integration
- Resume and vacancy matching
- Skill-gap analysis
- Vacancy ranking
- Advanced prompt-injection defence
- Streamlit user interface
- Cloud deployment
- Multi-agent recruitment intelligence workflows

## Project Goal

Build an intelligent recruitment assistant that helps job seekers
understand vacancies, identify required skills and prepare
for relevant job opportunities.
