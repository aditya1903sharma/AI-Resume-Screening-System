import re
from io import BytesIO

import altair as alt
import pandas as pd
import pymupdf
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.ai_analyzer import analyze_resume


# -------------------- PAGE CONFIG --------------------

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)


# -------------------- SKILL DATABASE --------------------

SKILLS = [
    "python", "java", "javascript", "sql", "excel",
    "power bi", "tableau", "machine learning",
    "data analysis", "data science", "artificial intelligence",
    "project management", "communication", "leadership",
    "marketing", "sales", "finance", "accounting",
    "human resources", "recruitment", "business analysis",
    "statistics", "html", "css", "react", "node.js",
    "aws", "azure", "cloud computing", "cybersecurity",
    "deep learning", "natural language processing",
    "customer service", "digital marketing", "seo",
    "financial modeling", "management", "problem solving"
]


# -------------------- RESUME PARSER --------------------

def extract_resume_text(pdf_file):
    try:
        pdf_bytes = BytesIO(pdf_file.getvalue())

        with pymupdf.open(stream=pdf_bytes, filetype="pdf") as document:
            text = "\n".join(page.get_text() for page in document)

        return text.strip()

    except Exception:
        return ""


# -------------------- SKILL EXTRACTION --------------------

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found.append(skill)

    return found


# -------------------- MATCHING ENGINE --------------------

def calculate_match(resume_text, job_description):
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        vectors = vectorizer.fit_transform([
            job_description,
            resume_text
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

    except ValueError:
        similarity = 0.0

    job_skills = extract_skills(job_description)
    resume_skills = extract_skills(resume_text)

    if job_skills:
        matched = [s for s in job_skills if s in resume_skills]
        missing = [s for s in job_skills if s not in resume_skills]
        skill_coverage = len(matched) / len(job_skills)
    else:
        matched = []
        missing = []
        skill_coverage = 0.0

    # Transparent heuristic, not a validated hiring prediction.
    if job_skills:
        score = (similarity * 60) + (skill_coverage * 40)
    else:
        score = similarity * 100

    return {
        "score": round(score, 2),
        "similarity": round(similarity * 100, 2),
        "matched": matched,
        "missing": missing,
        "resume_skills": resume_skills,
        "job_skills": job_skills
    }


# -------------------- AI ANALYSIS DISPLAY --------------------

def display_ai_analysis(analysis):
    st.markdown("#### Candidate Summary")
    st.write(analysis["candidate_summary"])

    st.markdown("#### Relevant Experience")
    st.write(analysis["relevant_experience"])

    left, right = st.columns(2)

    with left:
        st.markdown("#### Strengths")
        if analysis["strengths"]:
            for item in analysis["strengths"]:
                st.write(f"• {item}")
        else:
            st.write("No strengths identified.")

    with right:
        st.markdown("#### Gaps to Review")
        if analysis["gaps"]:
            for item in analysis["gaps"]:
                st.write(f"• {item}")
        else:
            st.write("No gaps identified.")

    st.markdown("#### Resume Evidence")
    if analysis["evidence"]:
        for item in analysis["evidence"]:
            st.write(f"• {item}")
    else:
        st.write("No specific evidence returned.")

    st.markdown("#### Suggested Recruiter Questions")
    if analysis["questions"]:
        for item in analysis["questions"]:
            st.write(f"• {item}")
    else:
        st.write("No questions suggested.")


# -------------------- HEADER --------------------

st.title("📄 AI Resume Screening System")

st.caption(
    "Resume analysis, job matching and AI-powered candidate insights"
)

st.divider()


# -------------------- SIDEBAR --------------------

with st.sidebar:
    st.title("⚙️ Screening Settings")

    st.info(
        "Candidate matching uses text similarity and skill matching. "
        "Optional AI explanations are generated locally using Ollama."
    )

    st.markdown("### How it works")
    st.write("1. Upload PDF resumes")
    st.write("2. Enter job requirements")
    st.write("3. Analyse candidates")
    st.write("4. Review matching results")
    st.write("5. Generate optional AI analysis")

    st.divider()

    st.caption("AI Resume Screening System | Version 2.0")


# -------------------- INPUT SECTION --------------------

st.subheader("1. Job Requirements")

job_description = st.text_area(
    "Enter the job description",
    height=200,
    placeholder=(
        "Example: We are looking for a Data Analyst "
        "with Python, SQL, Excel and Power BI skills..."
    )
)

st.subheader("2. Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)

st.caption("You can upload multiple PDF resumes at once.")


# -------------------- ANALYSIS --------------------

if st.button("🔍 Analyse Resumes", type="primary", use_container_width=True):

    if not job_description.strip():
        st.error("Please enter a job description.")

    elif not uploaded_files:
        st.error("Please upload at least one PDF resume.")

    else:
        results = []

        progress = st.progress(0)
        status = st.empty()

        for index, pdf in enumerate(uploaded_files):
            status.write(f"Analysing: {pdf.name}")

            resume_text = extract_resume_text(pdf)

            if not resume_text:
                st.warning(
                    f"Could not extract readable text from {pdf.name}. "
                    "It may be scanned or password-protected."
                )
                progress.progress((index + 1) / len(uploaded_files))
                continue

            analysis = calculate_match(
                resume_text,
                job_description
            )

            results.append({
                "Candidate": pdf.name,
                "Match Score": analysis["score"],
                "Text Similarity": analysis["similarity"],
                "Matched Skills": analysis["matched"],
                "Missing Skills": analysis["missing"],
                "All Resume Skills": analysis["resume_skills"],
                "Resume Text": resume_text,
                "AI Analysis": None
            })

            progress.progress((index + 1) / len(uploaded_files))

        status.empty()
        progress.empty()

        if results:
            results.sort(
                key=lambda x: x["Match Score"],
                reverse=True
            )

            st.session_state["results"] = results
            st.session_state["job_description"] = job_description

            st.success(
                f"Successfully analysed {len(results)} resumes."
            )

        else:
            st.error("No readable resumes could be analysed.")


# -------------------- RESULTS DASHBOARD --------------------

if "results" in st.session_state:

    results = st.session_state["results"]

    st.divider()
    st.header("3. Screening Dashboard")

    total = len(results)

    average = sum(
        r["Match Score"] for r in results
    ) / total

    top_score = results[0]["Match Score"]

    col1, col2, col3 = st.columns(3)

    col1.metric("Resumes Analysed", total)
    col2.metric("Average Match Score", f"{average:.1f}%")
    col3.metric("Highest Match Score", f"{top_score:.1f}%")

    st.divider()

    # Candidate ranking

    st.subheader("Candidate Rankings")

    table_data = []

    for rank, candidate in enumerate(results, start=1):
        table_data.append({
            "Rank": rank,
            "Candidate": candidate["Candidate"],
            "Match Score": candidate["Match Score"],
            "Text Similarity": candidate["Text Similarity"],
            "Matched Skills": len(candidate["Matched Skills"]),
            "Missing Skills": len(candidate["Missing Skills"])
        })

    dataframe = pd.DataFrame(table_data)

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )

    # Score chart — preserve the same order as the ranked table.

    st.subheader("Candidate Match Comparison")

    chart_data = pd.DataFrame({
        "Candidate": [r["Candidate"] for r in results],
        "Match Score": [r["Match Score"] for r in results]
    })

    chart_order = chart_data["Candidate"].tolist()

    chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X(
            "Candidate:N",
            sort=chart_order,
            title=None,
            axis=alt.Axis(labelAngle=-90)
        ),
        y=alt.Y("Match Score:Q", title="Match Score"),
        tooltip=["Candidate:N", "Match Score:Q"]
    )

    st.altair_chart(chart, use_container_width=True)

    st.divider()

    # Individual candidate reports

    st.subheader("Individual Candidate Analysis")

    for rank, candidate in enumerate(results, start=1):

        with st.expander(
            f"#{rank} — {candidate['Candidate']} "
            f"({candidate['Match Score']}% match)"
        ):

            st.metric(
                "Overall Match Score",
                f"{candidate['Match Score']}%"
            )

            st.caption(
                "Heuristic score based on text similarity "
                "and detected skill coverage."
            )

            left, right = st.columns(2)

            with left:
                st.markdown("**✅ Matching Skills**")

                if candidate["Matched Skills"]:
                    for skill in candidate["Matched Skills"]:
                        st.write(f"• {skill}")
                else:
                    st.write("No matching skills detected.")

            with right:
                st.markdown("**⚠️ Missing Skills**")

                if candidate["Missing Skills"]:
                    for skill in candidate["Missing Skills"]:
                        st.write(f"• {skill}")
                else:
                    st.write("No missing listed skills.")

            st.markdown("**Other detected resume skills**")

            st.write(
                ", ".join(candidate["All Resume Skills"])
                or "No listed skills detected."
            )

            st.divider()
            st.markdown("### 🤖 AI-Powered Analysis")

            if candidate["AI Analysis"] is None:
                if st.button(
                    "Generate AI Analysis",
                    key=f"ai_analysis_{rank}",
                    use_container_width=True
                ):
                    try:
                        with st.spinner(
                            "Qwen is analysing this resume. This may take a little while..."
                        ):
                            candidate["AI Analysis"] = analyze_resume(
                                candidate["Resume Text"],
                                st.session_state["job_description"]
                            )

                        st.rerun()

                    except Exception as error:
                        st.error(f"AI analysis failed: {error}")
                        st.caption(
                            "Check that Ollama is running and the "
                            "qwen3:4b model is available."
                        )
            else:
                display_ai_analysis(candidate["AI Analysis"])

                if st.button(
                    "Regenerate AI Analysis",
                    key=f"regenerate_ai_{rank}"
                ):
                    try:
                        with st.spinner("Regenerating AI analysis..."):
                            candidate["AI Analysis"] = analyze_resume(
                                candidate["Resume Text"],
                                st.session_state["job_description"]
                            )

                        st.rerun()

                    except Exception as error:
                        st.error(f"AI analysis failed: {error}")


    st.divider()

    # CSV Export

    st.subheader("4. Export Screening Report")

    export_data = []

    for rank, candidate in enumerate(results, start=1):
        export_data.append({
            "Rank": rank,
            "Candidate": candidate["Candidate"],
            "Match Score": candidate["Match Score"],
            "Text Similarity": candidate["Text Similarity"],
            "Matched Skills": ", ".join(candidate["Matched Skills"]),
            "Missing Skills": ", ".join(candidate["Missing Skills"])
        })

    csv = pd.DataFrame(export_data).to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download Screening Report",
        data=csv,
        file_name="resume_screening_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "Screening scores are approximate indicators, not "
        "validated predictions of job performance. AI-generated "
        "analysis may also be incomplete or incorrect. Review the "
        "original resume and make decisions using human judgement."
    )
