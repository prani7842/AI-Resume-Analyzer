
from job_matcher import compare_resume_with_jd
import streamlit as st
import plotly.graph_objects as go

from resume_parser import extract_text
from ats_checker import analyze_resume
from recommendations import get_recommendation

# ---------------------------
# PAGE CONFIG
# ---------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS
# ---------------------------

st.markdown("""
<style>

.stApp{
    background-color:#0f172a;
}

h1,h2,h3{
    color:white;
}

.skill-box{
    background:#14532d;
    color:white;
    padding:10px;
    border-radius:10px;
    margin:5px;
}

.missing-box{
    background:#7f1d1d;
    color:white;
    padding:10px;
    border-radius:10px;
    margin:5px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# HEADER
# ---------------------------

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a Job Description")

# ---------------------------
# INPUTS
# ---------------------------

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "📝 Paste Job Description",
    height=200
)

analyze_btn = st.button("🚀 Analyze Resume")

# ---------------------------
# ANALYSIS
# ---------------------------

if uploaded_file and analyze_btn:

    with st.spinner("Analyzing Resume..."):

        text = extract_text(uploaded_file)

        score, found_skills, missing_skills = analyze_resume(text)

        match_score = 0
        matched_skills = []
        jd_missing_skills = []

        if job_description.strip():

            match_score, matched_skills, jd_missing_skills = (
                compare_resume_with_jd(
                    text,
                    job_description
                )
            )

    # ---------------------------
    # ATS SCORE
    # ---------------------------

    st.markdown("## ⭐ ATS Score")

    st.metric(
        "Resume Score",
        f"{score}/100"
    )

    st.progress(score / 100)

    if score >= 80:
        st.success("🌟 Excellent Resume")
        st.balloons()

    elif score >= 60:
        st.warning("👍 Good Resume")

    else:
        st.error("⚠ Needs Improvement")

    # ---------------------------
    # JOB MATCH
    # ---------------------------

    if job_description.strip():

        st.markdown("## 🎯 Job Match Score")

        st.metric(
            "Job Match",
            f"{match_score}%"
        )

        st.progress(match_score / 100)

    # ---------------------------
    # SKILLS FOUND
    # ---------------------------

    st.markdown("## ✅ Skills Found")

    for skill in found_skills:

        st.markdown(
            f'<div class="skill-box">✔ {skill}</div>',
            unsafe_allow_html=True
        )

    # ---------------------------
    # MATCHING SKILLS
    # ---------------------------

    if matched_skills:

        st.markdown("## 🎯 Matching Skills")

        for skill in matched_skills:
            st.success(skill)

    # ---------------------------
    # MISSING SKILLS
    # ---------------------------

    st.markdown("## ❌ Missing Skills")

    for skill in missing_skills:

        st.markdown(
            f'<div class="missing-box">✘ {skill}</div>',
            unsafe_allow_html=True
        )

    if jd_missing_skills:

        st.markdown("## 🚫 Skills Missing For This Job")

        for skill in jd_missing_skills:
            st.error(skill)

    # ---------------------------
    # PIE CHART
    # ---------------------------

    st.markdown("## 📊 Skill Analysis")

    fig = go.Figure(
        data=[
            go.Pie(
                labels=[
                    "Found Skills",
                    "Missing Skills"
                ],
                values=[
                    len(found_skills),
                    len(missing_skills)
                ],
                hole=0.5
            )
        ]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ---------------------------
    # PROJECTS
    # ---------------------------

    projects = []

    if "sql" in jd_missing_skills:
        projects.append("Hospital Management System")

    if "machine learning" in jd_missing_skills:
        projects.append("AI Resume Analyzer")

    if "react" in jd_missing_skills:
        projects.append("E-Commerce Website")

    if "aws" in jd_missing_skills:
        projects.append("Cloud Deployment Project")

    st.markdown("## 🚀 Recommended Projects")

    for project in projects:
        st.info(project)

    # ---------------------------
    # CERTIFICATIONS
    # ---------------------------

    certifications = []

    if "sql" in jd_missing_skills:
        certifications.append("SQL Basics")

    if "git" in jd_missing_skills:
        certifications.append("Git & GitHub")

    if "aws" in jd_missing_skills:
        certifications.append("AWS Cloud Practitioner")

    if "machine learning" in jd_missing_skills:
        certifications.append("Machine Learning")

    st.markdown("## 📚 Recommended Certifications")

    for cert in certifications:
        st.info(cert)

    # ---------------------------
    # SUGGESTIONS
    # ---------------------------

    recommendations = get_recommendation(
        score,
        jd_missing_skills
    )

    st.markdown("## 💡 Suggestions")

    for suggestion in recommendations:
        st.warning(suggestion)

    # ---------------------------
    # RESUME GUIDE
    # ---------------------------

    st.markdown("## 📋 Resume Improvement Guide")

    st.info("""
✔ Add Professional Summary

✔ Add GitHub Profile

✔ Add LinkedIn Profile

✔ Add Relevant Projects

✔ Add Certifications

✔ Add Technical Skills

✔ Match Resume With Job Description

✔ Keep Resume ATS Friendly

✔ Use Action Verbs

✔ Keep Resume One Page
""")

    # ---------------------------
    # DOWNLOAD REPORT
    # ---------------------------

    report = f"""
AI RESUME ANALYSIS REPORT

ATS Score: {score}/100

Job Match Score: {match_score}%

Skills Found:
{', '.join(found_skills)}

Matching Skills:
{', '.join(matched_skills)}

Missing Skills:
{', '.join(jd_missing_skills)}

Recommended Projects:
{', '.join(projects)}

Recommended Certifications:
{', '.join(certifications)}

Suggestions:
{chr(10).join(recommendations)}
"""

    st.download_button(
        "📥 Download Report",
        report,
        file_name="resume_analysis.txt"
    )

