import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "html",
    "css",
    "react",
    "angular",
    "node.js",
    "flask",
    "django",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "git",
    "github",
    "docker",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "excel",
    "power bi",
    "communication",
    "leadership",
    "problem solving",
    "teamwork"
]


def clean_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text):
    text = clean_text(text)

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_similarity(resume_text, job_description):
    resume_text = clean_text(resume_text)
    job_description = clean_text(job_description)

    if not resume_text or not job_description:
        return 0

    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

    return round(similarity * 100, 2)


def analyze_resume(resume_text, job_description):

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matching_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    match_score = calculate_similarity(
        resume_text,
        job_description
    )

    suggestions = []

    if missing_skills:
        suggestions.append(
            "Consider adding relevant skills such as: "
            + ", ".join(missing_skills)
        )

    if len(resume_text.split()) < 150:
        suggestions.append(
            "Your resume appears short. Consider adding "
            "projects, achievements and relevant experience."
        )

    if "project" not in resume_text.lower():
        suggestions.append(
            "Add a Projects section describing your technical work."
        )

    if "education" not in resume_text.lower():
        suggestions.append(
            "Consider adding a clear Education section."
        )

    if "experience" not in resume_text.lower():
        suggestions.append(
            "Consider adding relevant internship, training "
            "or work experience."
        )

    if not suggestions:
        suggestions.append(
            "Your resume contains relevant information. "
            "Continue tailoring it to the specific job."
        )

    return {
        "match_score": match_score,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }