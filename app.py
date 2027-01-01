import streamlit as st
from pypdf import PdfReader
import re

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ==============================
# COLOURFUL WEBSITE DESIGN
# ==============================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #f3e8ff, #e0f2fe, #fce7f3
    );
    color: #1e1b4b;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #4c1d95, #2563eb
    );
}

[data-testid="stSidebar"] * {
    color: white;
}

[data-testid="stSidebar"] input,
[data-testid="stSidebar"] textarea {
    background: white;
    color: #1e1b4b;
}

h1 {
    color: #6d28d9 !important;
}

h2, h3 {
    color: #4338ca !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #ddd6fe, #bfdbfe
    );
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #a78bfa;
    box-shadow: 0 5px 15px rgba(0,0,0,0.12);
}

/* Score Card Numbers */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #6d28d9 !important;
    -webkit-text-fill-color: #6d28d9 !important;
    opacity: 1 !important;
}

/* Score Card Labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #312e81 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}


[data-testid="stFileUploader"] {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 2px dashed #8b5cf6;
    color: #1e1b4b !important;
}

[data-testid="stFileUploader"] * {
    color: #1e1b4b !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #f3e8ff !important;
}

[data-testid="stFileUploader"] button {
    background: #7c3aed !important;
    color: white !important;
    border-radius: 10px;
}

[data-testid="stFileUploader"] button * {
    color: white !important;
}
.stDownloadButton button {
    background: linear-gradient(
        90deg, #7c3aed, #2563eb
    );
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
}

.stDownloadButton button:hover {
    background: linear-gradient(
        90deg, #2563eb, #7c3aed
    );
    color: white !important;
}


/* Uploaded PDF filename and size */



[data-testid="stFileUploaderFile"] {
    background-color: #BFDBFE !important;
    border: 1px solid #2563EB !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    opacity: 1 !important;
}


/* Fix uploaded PDF filename visibility */
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"],
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    background-color: #4c1d95 !important;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ==============================
# SIDEBAR
# ==============================

with st.sidebar:

    st.title("⚙️ Analysis Settings")

    job_role = st.selectbox(
        "Select Job Role",
        [
            "AI/ML Engineer",
            "Python Developer",
            "Web Developer",
            "Data Analyst"
        ]
    )

    job_description = st.text_area(
        "Paste Job Description (Optional)",
        height=200
    )

# ==============================
# MAIN DASHBOARD
# ==============================

st.title("📄 AI Resume Analyzer")

st.caption(
    "Version 4 | Smart AI Resume Analysis Dashboard"
)

st.divider()

# ==============================
# ROLE SKILLS
# ==============================

role_skills = {
    "AI/ML Engineer": [
        "Python", "Machine Learning", "AI", "SQL"
    ],
    "Python Developer": [
        "Python", "SQL", "Java"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript", "Python"
    ],
    "Data Analyst": [
        "Python", "SQL", "Excel"
    ]
}

# ==============================
# IMPROVEMENT TIPS
# ==============================

skill_tips = {
    "Python": "Practice Python and build a small project.",
    "SQL": "Learn SQL queries, joins and database basics.",
    "Machine Learning": "Learn ML algorithms and build a prediction model.",
    "AI": "Learn AI fundamentals and practical applications.",
    "HTML": "Build a webpage using HTML.",
    "CSS": "Practice styling and responsive layouts.",
    "JavaScript": "Build an interactive webpage.",
    "Excel": "Practice formulas, charts and pivot tables.",
    "Java": "Learn Java fundamentals and OOP."
}

# ==============================
# RESUME UPLOAD
# ==============================

st.subheader("📤 Upload Resume")

st.write("Upload a text-based PDF to analyze your skills.")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    st.info(f"📄 File Name: {uploaded_file.name}")
    st.caption(f"File Size: {uploaded_file.size / 1024:.2f} KB")

    # Extract PDF Text

    reader = PdfReader(uploaded_file)
    resume_text = ""

    for page in reader.pages:
        resume_text += (page.extract_text() or "") + "\n"

    if resume_text.strip():

        with st.expander("View Extracted Resume Text"):
            st.write(resume_text)

        # Job Description Matching

        if job_description.strip():

            skills = []

            for skill in role_skills[job_role]:

                pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

                if re.search(pattern, job_description, re.IGNORECASE):
                    skills.append(skill)

        else:
            skills = role_skills[job_role]

        total_skills = len(skills)

        if total_skills == 0:
            st.warning("No matching skills found in the job description.")
            st.stop()

        # Detect Skills

        detected_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, resume_text, re.IGNORECASE):
                detected_skills.append(skill)

        # Missing Skills

        missing_skills = []

        for skill in skills:

            if skill not in detected_skills:
                missing_skills.append(skill)

        # Calculate Score

        detected_counted = len(detected_skills)

        score = (detected_counted / total_skills) * 100

        score = round(score, 2)

        # ==============================
        # COLOURFUL DASHBOARD
        # ==============================

        st.divider()

        st.header("📊 Analysis Dashboard")

        st.write("Selected Role:", job_role)

        stat1, stat2, stat3, stat4 = st.columns(4)

        with stat1:
            st.metric("🎯 Match Score", f"{score}%")

        with stat2:
            st.metric("📚 Required Skills", total_skills)

        with stat3:
            st.metric("✅ Matched Skills", len(detected_skills))

        with stat4:
            st.metric("❌ Missing Skills", len(missing_skills))

        st.progress(int(score))

        if score >= 80:
            st.success("Excellent Match!")

        elif score >= 60:
            st.info("Good Match!")

        elif score >= 40:
            st.warning("Average Match")

        else:
            st.error("Needs Improvement")

        # ==============================
        # SKILL ANALYSIS
        # ==============================

        st.divider()

        st.subheader("🎯 Skill Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### 🟢 Matched Skills")

            if detected_skills:

                for skill in detected_skills:
                    st.success(skill)

            else:
                st.info("No matched skills.")

        with col2:

            st.markdown("### 🔴 Missing Skills")

            if missing_skills:

                for skill in missing_skills:
                    st.error(skill)

            else:
                st.success("No missing skills!")

        # ==============================
        # SKILL MATCH CHART
        # ==============================

        st.subheader("📈 Skill Match Chart")

        chart_data = {
            "Matched": len(detected_skills),
            "Missing": len(missing_skills)
        }

        st.bar_chart(chart_data)

        # ==============================
        # IMPROVEMENT SUGGESTIONS
        # ==============================

        st.divider()

        st.subheader("💡 Improvement Suggestions")

        if missing_skills:

            for skill in missing_skills:

                if skill in skill_tips:

                    st.info(
                        f"📚 {skill}: {skill_tips[skill]}"
                    )

        else:
            st.success("All required skills detected!")

        # ==============================
        # DOWNLOAD REPORT
        # ==============================

        report = f"""
AI Resume Analyzer - Report

Selected Role: {job_role}
Skill Score: {score}/100

Required Skills: {len(skills)}
Matched Skills: {len(detected_skills)}
Missing Skills: {len(missing_skills)}

Matched Skills:
{", ".join(detected_skills) or "None"}

Missing Skills:
{", ".join(missing_skills) or "None"}
"""

        report += "\nImprovement Suggestions:\n"

        for skill in missing_skills:

            if skill in skill_tips:

                report += f"{skill}: {skill_tips[skill]}\n"

        st.divider()

        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name="resume_report.txt",
            mime="text/plain"
        )

    else:
        st.warning("No readable text found in this PDF.")

else:
    st.info("Upload a resume to start the analysis.")