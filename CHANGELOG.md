# Changelog

All notable project changes are documented here.

## [2.0.0] - 2026-12-04

### Added
- Local AI-powered candidate analysis using Ollama and Qwen 3:4B.
- Candidate summary, relevant experience, strengths, gaps, resume evidence, and suggested recruiter questions.
- On-demand AI analysis from each candidate's dashboard report.

### Retained
- Multiple PDF resume uploads and text extraction.
- TF-IDF and cosine-similarity matching.
- Skill detection and approximate candidate ranking.
- Candidate-level details, dashboard visualisations, and CSV export.

### Notes
- Matching scores are heuristic and are not validated hiring predictions.
- AI output requires human verification.
- Large-batch and enterprise-scale performance have not been load-tested.

## [1.0.0] - Initial version

### Added
- Streamlit resume-screening dashboard.
- PDF text extraction.
- Job-description comparison using TF-IDF and cosine similarity.
- Basic skill matching and candidate ranking.
- Dashboard metrics, visualisation, and CSV export.
