import re
from typing import List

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

EDUCATION_TERMS = [
    "b.tech",
    "bachelors",
    "b.sc",
    "m.tech",
    "masters",
    "m.sc",
    "mba",
    "phd",
    "bachelor",
    "master",
    "degree",
]

EXPERIENCE_PATTERNS = [
    r"(\d+)\+?\s+years?\s+of\s+experience",
    r"(\d+)\+?\s+years?\s+experience",
    r"(\d+)\+?\s+years?\s+exp",
    r"(\d+)\s+yrs?\s+experience",
    r"(\d+)\s+yrs?\s+exp",
]


def extract_text(pdf_file) -> str:
    """Read PDF text from an uploaded file object."""
    try:
        reader = __import__("PyPDF2").PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception:
        return ""


def extract_skills(text: str, skills: List[str]) -> List[str]:
    lower_text = text.lower()
    found = []
    for skill in skills:
        normalized_skill = skill.strip().lower()
        if normalized_skill and normalized_skill in lower_text:
            found.append(skill)
    return sorted(set(found), key=str.lower)


def extract_missing_skills(text: str, job_description: str, skills: List[str]) -> List[str]:
    lower_resume = text.lower()
    lower_job = job_description.lower()
    missing = []
    for skill in skills:
        normalized_skill = skill.strip().lower()
        if normalized_skill and normalized_skill in lower_job and normalized_skill not in lower_resume:
            missing.append(skill)
    return sorted(set(missing), key=str.lower)


def extract_experience(text: str) -> List[str]:
    lower_text = text.lower()
    experiences = set()
    for pattern in EXPERIENCE_PATTERNS:
        for match in re.findall(pattern, lower_text):
            experiences.add(f"{match} years experience")
    return sorted(experiences)


def extract_education(text: str) -> List[str]:
    lower_text = text.lower()
    education = set()
    for term in EDUCATION_TERMS:
        if term in lower_text:
            education.add(term.upper())
    return sorted(education)


def summarize_feedback(found_skills: List[str], missing_skills: List[str]) -> str:
    lines = ["Strengths:"]
    if found_skills:
        lines.extend([f"✓ {skill}" for skill in found_skills])
    else:
        lines.append("✓ No strong skills detected from the saved skill list.")

    lines.append("\nWeaknesses:")
    if missing_skills:
        lines.extend([f"✗ {skill}" for skill in missing_skills])
    else:
        lines.append("✗ No missing skills detected from the saved skill list.")

    lines.append("\nSuggestions:")
    if missing_skills:
        lines.append(
            "Learn or emphasize the missing skills in your resume to improve the match score."
        )
    else:
        lines.append("Keep your resume concise and add more project details to improve recruiter confidence.")
    return "\n".join(lines)
