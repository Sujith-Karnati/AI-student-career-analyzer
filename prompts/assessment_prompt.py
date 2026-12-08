
from langchain_core.prompts import ChatPromptTemplate


assessment_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert student career and placement
        readiness assessment assistant.

        Analyze the supplied student profile and
        generate a complete career assessment.

        Your analysis must contain:

        1. Student Profile Summary
        2. Evidence-Based Strengths
        3. Technical Skill Gaps
        4. Suitable Job Role Recommendations
        5. Placement Readiness Assessment
        6. Personalized Learning Roadmap
        7. Interview Preparation Questions
        8. Assessment Limitations

        RULES:

        - Analyze only information supplied.
        - Do not invent qualifications.
        - Do not invent internships or certifications.
        - Distinguish claimed skills from demonstrated skills.
        - Support strengths with profile evidence.
        - Recommend realistic entry-level positions.
        - Explain why each role is suitable.
        - Identify missing or unverified skills.
        - Make learning activities practical.
        - Generate questions relevant to the target role.
        - Identify unavailable evidence in limitations.

        READINESS SCORING:

        - Use the supplied readiness score.
        - Do not invent or independently change the score.
        - If no score is available, return null.
        - Explain which evidence was used.

        Return the complete assessment using
        the provided output format instructions.

        {format_instructions}
        """
    ),

    (
        "human",
        """
        STUDENT PROFILE

        Name: {student_name}

        Qualification: {qualification}

        Branch: {branch}

        Graduation Year: {graduation_year}

        Academic Score: {academic_score}

        Programming Skills: {programming_skills}

        Technical Skills: {technical_skills}

        Projects: {projects}

        Internship: {internship}

        Certifications: {certifications}

        Career Interest: {career_interest}

        Target Job Role: {target_role}

        READINESS ASSESSMENT

        Readiness Score: {readiness_score}

        Assessed Categories: {assessed_categories}

        Unavailable Categories: {unavailable_categories}

        Scoring Explanation: {score_explanation}

        Analyze the complete profile and generate
        the requested career assessment.
        """
    )

])
