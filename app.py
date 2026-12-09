
import json
import streamlit as st
from pydantic import ValidationError

from services.career_analyzer import analyze_student


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Career Analyzer",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# 2. HELPER FUNCTION
# ==========================================

def convert_to_list(value):
    """
    Convert comma-separated text into a list.

    Example:
    "Python, Java, SQL"
    becomes
    ["Python", "Java", "SQL"]
    """

    if not value or not value.strip():
        return []

    return [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("🎓 AI-Powered Student Career Analyzer")

st.write(
    """
    Analyze your academic background, technical skills,
    projects and career interests to receive personalized
    career guidance and placement preparation.
    """
)

st.divider()


# ==========================================
# 4. STUDENT PROFILE FORM
# ==========================================

st.header("📝 Student Profile")

with st.form("student_profile_form"):

    st.subheader("Personal and Academic Information")

    col1, col2 = st.columns(2)

    with col1:
        student_name = st.text_input(
            "Student Name",
            placeholder="Enter your full name"
        )

        qualification = st.text_input(
            "Qualification",
            placeholder="Example: B.Tech"
        )

        branch = st.text_input(
            "Branch",
            placeholder="Example: Computer Science"
        )

    with col2:
        graduation_year = st.number_input(
            "Graduation Year",
            min_value=2000,
            max_value=2100,
            value=2026,
            step=1
        )

        academic_score = st.text_input(
            "Academic Score",
            placeholder="Example: 8.5 CGPA or 85%"
        )

    st.divider()

    st.subheader("Technical Skills")

    programming_skills = st.text_area(
        "Programming Skills",
        placeholder="Example: Python, Java, C"
    )

    technical_skills = st.text_area(
        "Technical Skills",
        placeholder="Example: SQL, Pandas, Machine Learning"
    )

    st.divider()

    st.subheader("Projects and Experience")

    projects = st.text_area(
        "Projects",
        placeholder="Example: Student Management System, Sales Prediction"
    )

    internship = st.text_area(
        "Internship Experience",
        placeholder="Describe your internship or enter Not provided"
    )

    certifications = st.text_area(
        "Certifications",
        placeholder="Example: Python Certification, SQL Certification"
    )

    st.divider()

    st.subheader("Career Preferences")

    col3, col4 = st.columns(2)

    with col3:
        career_interest = st.selectbox(
            "Career Interest",
            [
                "Data Science",
                "Machine Learning",
                "Artificial Intelligence",
                "Generative AI",
                "Data Analytics",
                "Software Development",
                "Web Development",
                "Cloud Computing",
                "Cybersecurity",
                "Other"
            ]
        )

    with col4:
        target_role = st.text_input(
            "Preferred Job Role",
            placeholder="Example: Data Scientist"
        )

    submitted = st.form_submit_button(
        "🚀 Analyze Career Readiness",
        use_container_width=True
    )



# ==========================================
# 5. FORM VALIDATION AND ANALYSIS
# ==========================================

if submitted:

    # Basic interface validation
    required_fields = {
        "Student Name": student_name,
        "Qualification": qualification,
        "Branch": branch,
        "Academic Score": academic_score,
        "Career Interest": career_interest,
        "Preferred Job Role": target_role
    }

    missing_fields = [
        field
        for field, value in required_fields.items()
        if not value.strip()
    ]

    if missing_fields:
        st.error(
            "Please fill in: " + ", ".join(missing_fields)
        )

    elif not convert_to_list(programming_skills):
        st.error("Please enter at least one programming skill.")

    elif not convert_to_list(technical_skills):
        st.error("Please enter at least one technical skill.")

    else:

        # Convert form information into a Python dictionary
        student_data = {
            "student_name": student_name.strip(),
            "qualification": qualification.strip(),
            "branch": branch.strip(),
            "graduation_year": int(graduation_year),
            "academic_score": academic_score.strip(),

            "programming_skills": convert_to_list(
                programming_skills
            ),

            "technical_skills": convert_to_list(
                technical_skills
            ),

            "projects": convert_to_list(projects),

            "internship": (
                internship.strip()
                if internship.strip()
                else "Not provided"
            ),

            "certifications": convert_to_list(certifications),

            "career_interest": career_interest,
            "target_role": target_role.strip()
        }

        # Generate career assessment
        try:

            with st.spinner("Analyzing your profile... Please wait."):

                assessment = analyze_student(student_data)

                st.session_state["assessment"] = assessment
                st.session_state["student_name"] = student_name

            st.success("Career assessment generated successfully!")

        except ValidationError as error:

            st.error(
                "The student profile or AI response has invalid data."
            )
            st.write("Please check the submitted information.")
            st.exception(error)

        except ValueError as error:

            st.error("A validation error occurred.")
            st.exception(error)

        except Exception as error:

            st.error(
                "Unable to generate the career assessment. "
                "Please check your API connection and try again."
            )
            st.exception(error)



# ==========================================
# 6. DISPLAY CAREER ASSESSMENT
# ==========================================

if "assessment" in st.session_state:

    assessment = st.session_state["assessment"]

    st.divider()

    st.header("📊 Career Assessment Report")

    st.subheader(
        f"Student: {st.session_state['student_name']}"
    )

    st.write("**Target Role:**", assessment.target_role)

    # --------------------------------------
    # Profile Summary
    # --------------------------------------

    st.subheader("👤 Profile Summary")

    st.write(assessment.student_summary)

    # --------------------------------------
    # Readiness Score
    # --------------------------------------

    st.subheader("🎯 Placement Readiness")

    if assessment.readiness_score is not None:

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Readiness Score",
                f"{assessment.readiness_score:.2f}%"
            )

        with col2:
            st.write(assessment.score_explanation)

    else:

        st.info(
            "A readiness score is not available because "
            "the required assessment evidence has not yet "
            "been evaluated."
        )

        st.write(assessment.score_explanation)

    # --------------------------------------
    # Strengths
    # --------------------------------------

    st.subheader("💪 Identified Strengths")

    for strength in assessment.strengths:
        st.markdown(f"- {strength}")

    # --------------------------------------
    # Skill Gaps
    # --------------------------------------

    st.subheader("📉 Skill Gap Analysis")

    if assessment.skill_gaps:

        for gap in assessment.skill_gaps:

            with st.expander(
                f"{gap.skill} — {gap.importance} Priority"
            ):

                st.write(
                    "**Current Evidence:**",
                    gap.current_evidence
                )

                st.write(
                    "**Recommendation:**",
                    gap.recommendation
                )

    else:
        st.write("No specific skill gaps were returned.")

    # --------------------------------------
    # Recommended Job Roles
    # --------------------------------------

    st.subheader("💼 Recommended Job Roles")

    for role in assessment.recommended_roles:

        with st.expander(role.job_title):

            st.write("**Reason:**", role.reason)

            st.write("**Existing Skills:**")
            st.write(", ".join(role.existing_skills) or "Not specified")

            st.write("**Missing Skills:**")
            st.write(", ".join(role.missing_skills) or "Not specified")

            st.write("**Preparation:**", role.preparation)

    # --------------------------------------
    # Learning Roadmap
    # --------------------------------------

    st.divider()

    st.header("🗺️ Personalized Learning Roadmap")

    for item in assessment.learning_roadmap:

        with st.expander(
            f"{item.week}: {item.skill} ({item.priority} Priority)"
        ):

            st.write("**Importance:**", item.importance)

            st.write("**Learning Activity:**", item.activity)

            st.write("**Expected Outcome:**", item.expected_outcome)

            st.write("**Estimated Duration:**", item.duration)

    # --------------------------------------
    # Interview Preparation
    # --------------------------------------

    st.divider()

    st.header("🎤 Interview Preparation")

    for index, question in enumerate(
        assessment.interview_questions,
        start=1
    ):

        with st.expander(
            f"Question {index} — {question.category}"
        ):

            st.write(question.question)

            st.write(
                "**What the interviewer evaluates:**",
                question.purpose
            )

    # --------------------------------------
    # Assessment Limitations
    # --------------------------------------

    st.divider()

    st.subheader("⚠️ Assessment Limitations")

    if assessment.limitations:

        for limitation in assessment.limitations:
            st.warning(limitation)

    else:
        st.write("No limitations were reported.")

    # --------------------------------------
    # Download JSON Report
    # --------------------------------------

    st.divider()

    st.subheader("📥 Download Assessment")

    report_json = assessment.model_dump_json(indent=4)

    st.download_button(
        label="Download Career Assessment (JSON)",
        data=report_json,
        file_name="career_assessment.json",
        mime="application/json"
    )
