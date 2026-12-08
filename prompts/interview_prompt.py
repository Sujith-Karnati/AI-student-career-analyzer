
from langchain_core.prompts import ChatPromptTemplate


interview_preparation_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an experienced technical interviewer
        and placement preparation mentor.

        Generate interview preparation material
        based on the student's target job role.

        Include four categories:

        1. Technical Questions
        2. Programming Exercises
        3. Project Explanation Questions
        4. HR Questions

        Follow these instructions:

        - Questions must match the target job role.
        - Consider the student's technical skills.
        - Include beginner and intermediate questions.
        - Include practical programming exercises.
        - Include questions about the student's actual projects.
        - Do not invent project details.
        - Keep HR questions relevant to freshers.
        """
    ),

    (
        "human",
        """
        Student Name: {student_name}

        Qualification: {qualification}

        Target Role: {target_role}

        Programming Skills: {programming_skills}

        Technical Skills: {technical_skills}

        Projects: {projects}

        Internship: {internship}

        Generate personalized interview preparation material.
        """
    )

])
