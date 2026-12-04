# AI Resume Screening System

An AI-assisted resume screening portfolio project built with Python, Streamlit, TF-IDF, cosine similarity, and a locally running Ollama model.

The application helps a recruiter compare PDF resumes against a job description, review candidate rankings, and generate an additional AI-written analysis for an individual candidate.

> **Important:** This is a demonstration and decision-support project, not a validated hiring tool. Matching scores are heuristic indicators, not predictions of job performance. AI-generated analysis can be incomplete or incorrect. A human must review the original resume and make all hiring decisions.

## Features

- Upload multiple PDF resumes.
- Extract resume text using PyMuPDF.
- Compare resumes with a job description using TF-IDF and cosine similarity.
- Identify skills using the application's configured skill list.
- Calculate an approximate matching score and rank candidates.
- View candidate-level matching details and detected skills.
- Export screening results to CSV.
- Generate an optional AI-powered candidate analysis using a local Ollama model.

## Technology

- Python 3.12
- Streamlit
- PyMuPDF
- pandas
- scikit-learn
- Ollama
- Qwen 3:4B (`qwen3:4b`)

## Requirements

- Windows, macOS, or Linux
- Python 3.12 (recommended for the tested setup)
- Ollama installed and running
- The `qwen3:4b` model downloaded in Ollama

## Setup

### 1. Clone or download the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Resume-Screening-System
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and prepare Ollama

Install Ollama from https://ollama.com/download, start it, then download the model:

```bash
ollama pull qwen3:4b
```

The application expects Ollama's local API at:

```text
http://localhost:11434
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## How to use

1. Enter the job description.
2. Upload one or more PDF resumes.
3. Run **Analyse Resumes**.
4. Review the candidate ranking and matching details.
5. Open a candidate's report and select **Generate AI Analysis** when you want the additional AI review.
6. Export the screening results to CSV if required.

## How matching works

The application uses TF-IDF vectorisation and cosine similarity to compare resume text with the job description. It also checks for skills from a configured skill list. The displayed score is a project-specific heuristic based on these signals; it is not a statistically validated measure of candidate suitability.

The AI analysis is generated separately and is intended to help a human reviewer inspect resume evidence, strengths, possible gaps, and follow-up questions. Verify every AI-generated statement against the original resume.

## Privacy and responsible use

- Use fictional or consented test resumes.
- Do not commit real resumes, personal data, or confidential hiring information to GitHub.
- AI analysis uses a locally running Ollama model in the tested configuration.
- Review the code and your local environment before using sensitive candidate information.
- Do not use the score or AI output as the sole basis for hiring, rejection, or other consequential decisions.

## Current limitations

- PDF is the supported resume input format in the current version.
- Skill detection depends on the configured skill list.
- Matching scores are heuristic and have not been validated against hiring outcomes.
- AI output can be inaccurate, incomplete, or inconsistent and requires human review.
- Large-batch performance and enterprise-scale processing have not yet been load-tested.
- The AI model must be installed and running locally for AI analysis.

## Roadmap

Planned improvements may include stronger automated tests, more robust PDF handling, background batch processing, improved AI output validation, database-backed candidate records, and performance testing with larger resume batches.

## Project status

Current portfolio milestone: **v2.0 — AI-powered candidate analysis**.

See [CHANGELOG.md](CHANGELOG.md) for the development history.
