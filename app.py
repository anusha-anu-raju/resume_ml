import re
import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from utils import (
    extract_text,
    extract_skills,
    extract_missing_skills,
    extract_experience,
    extract_education,
    summarize_feedback,
)

st.set_page_config(page_title="Resume Screening System", layout="wide")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

DEFAULT_SKILLS = [
    "python",
    "machine learning",
    "deep learning",
    "nlp",
    "sql",
    "tensorflow",
    "pytorch",
    "data analysis",
    "computer vision",
    "docker",
    "aws",
    "spark",
    "keras",
    "javascript",
    "api",
]

st.title("Resume Screening System using BERT")
st.markdown(
    "Upload one or more resume PDFs and paste the job description to get a similarity score, skill matches, and candidate ranking."
)

with st.sidebar:
    st.header("Settings")
    show_details = st.checkbox("Show candidate detail cards", value=True)
    use_default_skills = st.checkbox("Use default skill list", value=True)
    custom_skills = st.text_area(
        "Additional skills (comma separated)", value=""
    )

if use_default_skills:
    skill_list = DEFAULT_SKILLS.copy()
else:
    skill_list = []

if custom_skills.strip():
    skill_list.extend([s.strip().lower() for s in custom_skills.split(",") if s.strip()])

resume_files = st.file_uploader(
    "Upload Resume PDF(s)", type=["pdf"], accept_multiple_files=True
)

job_description = st.text_area(
    "Paste Job Description",
    height=200,
    placeholder="Describe the role, required skills, and responsibilities...",
)

if resume_files and job_description:
    jd_embedding = model.encode([job_description])
    candidates = []

    for resume_file in resume_files:
        resume_text = extract_text(resume_file)
        if not resume_text.strip():
            st.warning(f"Unable to extract text from {resume_file.name}. Skipping.")
            continue

        resume_embedding = model.encode([resume_text])
        score = cosine_similarity(resume_embedding, jd_embedding)[0][0]
        matched_skills = extract_skills(resume_text, skill_list)
        missing_skills = extract_missing_skills(resume_text, job_description, skill_list)
        experiences = extract_experience(resume_text)
        education = extract_education(resume_text)
        feedback = summarize_feedback(matched_skills, missing_skills)

        candidates.append(
            {
                "Name": resume_file.name,
                "Match Score": round(score * 100, 2),
                "Found Skills": ", ".join(matched_skills) or "None",
                "Missing Skills": ", ".join(missing_skills) or "None",
                "Experience": ", ".join(experiences) or "Not found",
                "Education": ", ".join(education) or "Not found",
                "Feedback": feedback,
            }
        )

    if not candidates:
        st.error("No extractable resumes were uploaded.")
    else:
        df = pd.DataFrame(candidates)
        df = df.sort_values(by="Match Score", ascending=False)

        st.subheader("Candidate Ranking")
        st.dataframe(df[["Name", "Match Score", "Found Skills", "Missing Skills"]])

        top = df.iloc[0]
        st.markdown("---")
        st.subheader("Top Candidate")
        st.write(f"**{top['Name']}** — Match Score: **{top['Match Score']}%**")
        st.write(f"**Experience:** {top['Experience']}")
        st.write(f"**Education:** {top['Education']}")
        st.write(f"**Skills Found:** {top['Found Skills']}")
        st.write(f"**Missing Skills:** {top['Missing Skills']}")

        if show_details:
            for index, row in df.iterrows():
                with st.expander(f"Details for {row['Name']} ({row['Match Score']}%)"):
                    st.markdown(f"**Experience:** {row['Experience']}")
                    st.markdown(f"**Education:** {row['Education']}")
                    st.markdown(f"**Skills Found:** {row['Found Skills']}")
                    st.markdown(f"**Missing Skills:** {row['Missing Skills']}")
                    st.markdown("**Feedback:**")
                    for line in row["Feedback"].split("\n"):
                        st.write(line)

elif resume_files and not job_description:
    st.info("Enter a job description to calculate resume similarity and matching details.")
elif not resume_files and job_description:
    st.info("Upload at least one resume PDF to start screening.")
else:
    st.info("Upload resumes and paste a job description to begin.")
