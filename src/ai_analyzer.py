
import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:4b"


def analyze_resume(resume_text, job_description):
    prompt = f"""
Analyse how this resume relates to the job description.

Evaluate only information explicitly supported by the resume.
Do not invent skills or experience.
Do not make hiring or rejection decisions.

JOB DESCRIPTION:
{job_description[:10000]}

RESUME:
{resume_text[:15000]}

Return JSON with these exact keys:
{{
    "candidate_summary": "A concise summary",
    "relevant_experience": "Relevant experience found",
    "strengths": ["strength 1", "strength 2"],
    "gaps": ["missing requirement 1"],
    "evidence": ["specific resume evidence"],
    "questions": ["questions for a recruiter"]
}}

Return valid JSON only.
"""

    payload = {
    "model": MODEL,
    "messages": [
        {"role": "user", "content": prompt}
    ],
    "stream": False,
    "format": "json",
    "think": False,
    "keep_alive": "30m",
    "options": {
        "temperature": 0.2,
        "num_predict": 350
    }
}
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))

        analysis = json.loads(result["message"]["content"])

        required_keys = {
            "candidate_summary",
            "relevant_experience",
            "strengths",
            "gaps",
            "evidence",
            "questions"
        }

        if not required_keys.issubset(analysis):
            raise ValueError("AI returned incomplete analysis.")

        return analysis

    except urllib.error.URLError as error:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running."
        ) from error

    except (KeyError, json.JSONDecodeError, ValueError) as error:
        raise RuntimeError(
            "The AI returned an invalid analysis. Please try again."
        ) from error
