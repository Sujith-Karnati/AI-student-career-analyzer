
from services.career_analyzer import analyze_student


# ==========================================
# STEP 1: PREPARE STUDENT PROFILE
# ==========================================

student_data = {

    "student_name": "Rahul",

    "qualification": "B.Tech",

    "branch": "Computer Science",

    "graduation_year": 2026,

    "academic_score": "8.5 CGPA",

    "programming_skills": [
        "Python",
        "Java"
    ],

    "technical_skills": [
        "SQL",
        "Pandas",
        "Machine Learning",
        "Power BI"
    ],

    "projects": [
        "Sales Prediction",
        "Customer Segmentation"
    ],

    "internship": "No internship experience",

    "certifications": [
        "Python Certification"
    ],

    "career_interest": "Data Science",

    "target_role": "Data Scientist"
}


# ==========================================
# STEP 2: CALL CAREER ANALYZER
# ==========================================

try:

    assessment = analyze_student(student_data)


    # ======================================
    # STEP 3: DISPLAY STUDENT SUMMARY
    # ======================================

    print("\n========== CAREER ASSESSMENT ==========\n")

    print("STUDENT SUMMARY")

    print(assessment.student_summary)


    # ======================================
    # STEP 4: DISPLAY STRENGTHS
    # ======================================

    print("\nSTUDENT STRENGTHS")

    for strength in assessment.strengths:

        print("-", strength)


    # ======================================
    # STEP 5: DISPLAY SKILL GAPS
    # ======================================

    print("\nSKILL GAPS")

    for gap in assessment.skill_gaps:

        print("\nSkill:", gap.skill)

        print("Evidence:", gap.current_evidence)

        print("Importance:", gap.importance)

        print("Recommendation:", gap.recommendation)


    # ======================================
    # STEP 6: DISPLAY RECOMMENDED ROLES
    # ======================================

    print("\nRECOMMENDED CAREER ROLES")

    for role in assessment.recommended_roles:

        print("\nJob Title:", role.job_title)

        print("Reason:", role.reason)

        print("Existing Skills:", role.existing_skills)

        print("Missing Skills:", role.missing_skills)

        print("Preparation:", role.preparation)


    # ======================================
    # STEP 7: DISPLAY READINESS SCORE
    # ======================================

    print("\nREADINESS SCORE")

    print(assessment.readiness_score)

    print(assessment.score_explanation)


    # ======================================
    # STEP 8: DISPLAY LEARNING ROADMAP
    # ======================================

    print("\nLEARNING ROADMAP")

    for item in assessment.learning_roadmap:

        print("\nWeek:", item.week)

        print("Skill:", item.skill)

        print("Activity:", item.activity)

        print("Priority:", item.priority)

        print("Duration:", item.duration)


    # ======================================
    # STEP 9: DISPLAY INTERVIEW QUESTIONS
    # ======================================

    print("\nINTERVIEW QUESTIONS")

    for question in assessment.interview_questions:

        print("\nCategory:", question.category)

        print("Question:", question.question)

        print("Purpose:", question.purpose)


    # ======================================
    # STEP 10: DISPLAY LIMITATIONS
    # ======================================

    print("\nASSESSMENT LIMITATIONS")

    for limitation in assessment.limitations:

        print("-", limitation)


    # ======================================
    # STEP 11: SAVE STRUCTURED RESULT
    # ======================================

    with open(
        "career_assessment.json",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            assessment.model_dump_json(indent=4)
        )


    print("\nAssessment saved successfully!")


except Exception as error:

    print("\nCareer analysis failed.")

    print("Error:", error)
