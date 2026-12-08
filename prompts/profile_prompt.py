
from langchain_core.prompts import ChatPromptTemplate


profile_summary_prompt = ChatPromptTemplate.from_messages([

    # System instructions
    (
        "system",
        """
        You are an experienced student career guidance assistant.

        Your task is to analyze student academic and technical profiles.

        Follow these instructions:

        1. Summarize the student's educational background.
        2. Identify the student's technical background.
        3. Explain their project experience.
        4. Identify their career interests.
        5. Provide overall profile observations.

        Important rules:

        - Use only the information provided.
        - Do not invent qualifications or experience.
        - Clearly mention missing information.
        - Avoid unsupported claims.
        - Use professional and simple language.
        """
    ),

    # Human message
    (
        "human",
        """
        Analyze the following student profile.

        Student Name: {student_name}

        Qualification: {qualification}

        Branch: {branch}

        Graduation Year: {graduation_year}

        Academic Score: {academic_score}

        Programming Skills: {programming_skills}

        Technical Skills: {technical_skills}

        Projects: {projects}

        Internship Experience: {internship}

        Certifications: {certifications}

        Career Interest: {career_interest}

        Preferred Job Role: {target_role}

        Generate a structured student profile summary.
        """
    )

])
