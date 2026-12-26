import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# These are transparent keyword signals, not a hiring decision.
SKILL_TERMS = [
    "python", "java", "javascript", "typescript", "c++", "sql", "html", "css",
    "react", "node", "express", "flask", "django", "fastapi", "mongodb",
    "postgresql", "mysql", "machine learning", "deep learning", "nlp",
    "llm", "rag", "langchain", "langgraph", "docker", "aws", "git",
    "rest api", "communication", "leadership", "agile", "testing"
]

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def score_resume(filename: str, resume_text: str, job_description: str) -> dict:
    resume = clean_text(resume_text)
    job = clean_text(job_description)
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([job, resume])
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])
    job_skills = [s for s in SKILL_TERMS if s in job]
    resume_skills = [s for s in job_skills if s in resume]
    missing = [s for s in job_skills if s not in resume]
    skill_match = len(resume_skills) / len(job_skills) if job_skills else 0.0
    # Weighted score is an explainable screening aid, not a probability of success.
    score = round((0.70 * similarity + 0.30 * skill_match) * 100, 1)
    return {
        "filename": filename,
        "score": score,
        "similarity": round(similarity * 100, 1),
        "skill_match": round(skill_match * 100, 1),
        "matched_skills": resume_skills,
        "missing_skills": missing,
        "note": "Review the original resume and verify claims; this score is not a hiring recommendation."
    }
