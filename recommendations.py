def get_recommendation(
    score,
    missing_skills
):

    suggestions = []

    if score < 60:
        suggestions.append(
            "Add more technical skills."
        )

        suggestions.append(
            "Include certifications."
        )

        suggestions.append(
            "Add strong projects."
        )

    if "sql" in missing_skills:
        suggestions.append(
            "Add SQL skills and a database project."
        )

    if "git" in missing_skills:
        suggestions.append(
            "Add Git and GitHub experience."
        )

    if "aws" in missing_skills:
        suggestions.append(
            "Learn AWS basics and deploy a project."
        )

    if "machine learning" in missing_skills:
        suggestions.append(
            "Add Machine Learning projects."
        )

    return suggestions