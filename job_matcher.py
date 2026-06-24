from skills_data import skills_list

def compare_resume_with_jd(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    resume_skills = []
    jd_skills = []

    for skill in skills_list:

        if skill in resume_text:
            resume_skills.append(skill)

        if skill in job_description:
            jd_skills.append(skill)

    matched_skills = list(
        set(resume_skills) &
        set(jd_skills)
    )

    missing_skills = list(
        set(jd_skills) -
        set(resume_skills)
    )

    if len(jd_skills) > 0:
        match_score = int(
            (len(matched_skills) / len(jd_skills)) * 100
        )
    else:
        match_score = 0

    return (
        match_score,
        matched_skills,
        missing_skills
    )