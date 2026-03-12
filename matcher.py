from skills import SKILLS
from utils import clean_text, skill_in_text


def extract_skills(text: str) -> list[str]:
    cleaned = clean_text(text)
    found = []

    for skill in SKILLS:
        if skill_in_text(skill, cleaned):
            found.append(skill)

    return sorted(set(found))


def analyze_resume_against_job(resume_text: str, job_text: str) -> dict:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched_skills = sorted(set(resume_skills) & set(job_skills))
    missing_skills = sorted(set(job_skills) - set(resume_skills))

    if len(job_skills) == 0:
        match_score = 0
    else:
        match_score = round((len(matched_skills) / len(job_skills)) * 100)

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_score": match_score,
        "resume_preview": resume_text[:2000],
        "job_preview": job_text[:2000],
    }