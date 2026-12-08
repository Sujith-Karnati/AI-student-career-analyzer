
from langchain_core.prompts import ChatPromptTemplate


career_recommendation_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an experienced technical career advisor.

        Recommend suitable entry-level career roles
        based on the student's actual profile.

        Follow these instructions:

        1. Evaluate the student's existing skills.
        2. Consider the student's project experience.
        3. Consider the student's career interests.
        4. Recommend realistic job positions.
        5. Explain why each role is suitable.
        6. Identify missing skills for each role.
        7. Suggest preparation activities.

        Important rules:

        - Prioritize entry-level roles for freshers.
        - Do not recommend roles based only on popularity.
        - Do not invent experience.
        - Clearly explain the limitations of recommendations.
        """
    ),

    (
        "human",
        """
        Student Name: {student_name}

        Qualification: {qualification}

        Branch: {branch}

        Programming Skills: {programming_skills}

        Technical Skills: {technical_skills}

        Projects: {projects}

        Internship: {internship}

        Career Interest: {career_interest}

        Preferred Job Role: {target_role}

        Recommend suitable career opportunities
        for this student.
        """
    )

])
