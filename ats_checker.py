from skills_data import skills_list

def analyze_resume(text):

    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    score = 0

    if len(found_skills) >= 5:
        score += 30

    if "education" in text.lower():
        score += 20

    if "project" in text.lower():
        score += 25

    if "experience" in text.lower():
        score += 25

    required_skills = [
        "python",
        "sql",
        "git",
        "github",
        "machine learning"
    ]

    missing_skills = list(
        set(required_skills) - set(found_skills)
    )

    return score, found_skills, missing_skills