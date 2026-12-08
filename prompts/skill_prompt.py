
from langchain_core.prompts import ChatPromptTemplate


skill_analysis_prompt = ChatPromptTemplate.from_messages([

    # System instructions
    (
        "system",
        """
        You are an experienced technical skill evaluator.

        Your responsibility is to analyze a student's
        technical skills against a selected job role.

        Follow these instructions:

        1. Identify skills relevant to the target role.
        2. Identify skills explicitly mentioned by the student.
        3. Identify skills supported by project evidence.
        4. Identify missing or insufficiently demonstrated skills.
        5. Explain which skills need improvement.

        Important rules:

        - Do not assume that a student knows a skill
          just because it is related to their degree.
        - Distinguish claimed skills from demonstrated skills.
        - Do not invent project experience.
        - Explain recommendations clearly.
        """
    ),

    # Human message
    (
        "human",
        """
        Student Name: {student_name}

        Target Job Role: {target_role}

        Programming Skills: {programming_skills}

        Technical Skills: {technical_skills}

        Projects: {projects}

        Internship: {internship}

        Analyze the student's technical skills
        for the selected job role.

        Return:
        1. Relevant skills
        2. Existing skill evidence
        3. Missing skills
        4. Skills requiring improvement
        5. Recommendations
        """
    )

])
